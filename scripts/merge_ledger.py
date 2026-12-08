#!/usr/bin/env python3
"""Deterministic merge of persona phase files into an effort's ledger.

Usage:
  merge_ledger.py <ledger.json> <round_dir> --phase N --purpose "..." \
      --personas id1 id2 ... [--files f1.json f2.json ...]

Implements skills/evidence-ledger "Writing to the file": each persona writes
records with temp IDs prefixed by its persona id (financial-E-1, or
rebuttal-financial-E-1 in the rebuttal phase). This script merges them into
ledger.json in persona order, renumbers IDs sequentially per record type, and
rewrites every cross-reference to a temp ID anywhere in the merged records.

- Append-only: existing ledger records are never modified, except that a
  persona's `contest` entries append to an existing finding's contested_by,
  a persona's `handoff_answers` set an existing H- record's status, and a
  stakeholder's view/view_revised and competence update its roster entry.
- Idempotent: merged files are recorded in <round_dir>/merge-log.json and
  skipped on re-run.
- A phases entry is appended with summary "PENDING" for the chair to fill.
- Cross-phase references: every temp ID ever assigned in the round is kept in
  <round_dir>/merge-log.json ("idmap"), so a stakeholder in phase 4 citing an
  analyst's temp ID from phase 2 (regulatory-policy-E-15) is remapped too.
- A "P/" prefix a seat writes on a carried ID (P/E-012) is stripped.
- Seat shorthand: inside a seat's own records, a bare unpadded reference
  (E-7, F-12) means that seat's temp ID (financial-E-7), so it is remapped
  through the ID map. Final ledger IDs are always three digits (E-007) and are
  never touched. Unpadded references are never padded: E-7 is not E-007.
- The ledger keeps its existing JSON indentation, so diffs stay readable.

Repair an already-merged ledger (merged before 1.5.0):
  merge_ledger.py <ledger.json> <round_dir> --repair
rebuilds the temp-ID map from the persona files in <round_dir> by matching
each record's text to the merged record, then rewrites leftover temp IDs,
P/ prefixes and unpadded references in place. It prints what it changed and
what it could not match; nothing else in the ledger is touched.
"""
import argparse
import json
import re
import sys
from pathlib import Path

TYPE_KEYS = {  # record-type prefix -> ledger array
    "E": "evidence", "F": "findings", "C": "conflicts", "G": "gaps",
    "H": "handoffs", "Q": "open_questions",
}
ARRAYS = ["evidence", "findings", "conflicts", "rulings", "judgment_calls",
          "handoffs", "gaps", "open_questions"]
TEMP_ID = re.compile(r"\b((?:rebuttal-)?[a-z][a-z0-9-]*?)-([EFCGHQ])-(\d+)\b")
CARRIED = re.compile(r"\bP/([A-Z])-(\d+)\b")
SHORT = re.compile(r"(?<![\w/-])([EFCGHQ])-(\d{1,2})\b(?!-)")
TEXT_KEYS = ("claim", "statement", "summary", "text", "title", "question",
             "description", "finding", "note", "detail", "what")


def load(path, default):
    p = Path(path)
    if p.exists():
        return json.loads(p.read_text())
    return default


def next_num(ledger, prefix):
    key = TYPE_KEYS[prefix]
    mx = 0
    for rec in ledger.get(key, []):
        m = re.match(rf"^(?:P/)?{prefix}-(\d+)$", str(rec.get("id", "")))
        if m:
            mx = max(mx, int(m.group(1)))
    return mx + 1


def ledger_ids(ledger):
    ids = set()
    for key in ARRAYS:
        for rec in ledger.get(key, []):
            ids.add(str(rec.get("id", "")))
    return ids


def canon(m):
    return f"{m.group(1)}-{m.group(2)}-{int(m.group(3))}"


def fix_string(s, idmap, pid=None):
    s = TEMP_ID.sub(lambda m: idmap.get(m.group(0)) or idmap.get(canon(m))
                    or m.group(0), s)
    s = CARRIED.sub(lambda m: f"{m.group(1)}-{m.group(2)}", s)
    if pid:
        def short(m):
            return idmap.get(f"{pid}-{m.group(1)}-{int(m.group(2))}", m.group(0))
        s = SHORT.sub(short, s)
    return s


def rewrite(obj, idmap, pid=None):
    """Recursively replace temp IDs, P/ prefixes and (with pid) the seat's
    own shorthand IDs in every string field."""
    if isinstance(obj, str):
        return fix_string(obj, idmap, pid)
    if isinstance(obj, list):
        return [rewrite(x, idmap, pid) for x in obj]
    if isinstance(obj, dict):
        return {k: rewrite(v, idmap, pid) for k, v in obj.items()}
    return obj


def rec_pid(rec):
    who = rec.get("persona") or rec.get("recorded_by") if isinstance(rec, dict) else None
    return str(who).removeprefix("rebuttal-") if who else None


def dump(path, data, original=None):
    """Write JSON keeping the file's existing indentation and escaping."""
    indent, ascii_ok = 2, True
    if original:
        m = re.search(r"\n( +)\"", original)
        indent = len(m.group(1)) if m else 2
        ascii_ok = "\\u" in original or not re.search(r"[^\x00-\x7f]", original)
    Path(path).write_text(json.dumps(data, indent=indent, ensure_ascii=ascii_ok) + "\n")


def text_key(rec):
    for k in TEXT_KEYS:
        v = rec.get(k)
        if isinstance(v, str) and v.strip():
            norm = TEMP_ID.sub("#", v)
            norm = re.sub(r"\b[A-Z]-\d+\b", "#", norm)
            return k, re.sub(r"\s+", " ", norm).strip()[:200]
    return None


def repair(ledger_path, round_dir):
    ledger = load(ledger_path, None)
    if ledger is None:
        print(f"error: {ledger_path} does not exist", file=sys.stderr)
        return 2
    mlog = load(round_dir / "merge-log.json", {})
    idmap = dict(mlog.get("idmap", {}))
    index = {}
    for array in TYPE_KEYS.values():
        for rec in ledger.get(array, []):
            tk = text_key(rec)
            who = rec.get("persona") or rec.get("recorded_by")
            if tk:
                index.setdefault((array, who, tk), []).append(rec["id"])
    by_persona = {}
    for array in TYPE_KEYS.values():
        for rec in ledger.get(array, []):
            who = rec.get("persona") or rec.get("recorded_by")
            by_persona.setdefault((array, who), []).append(rec["id"])
    unmatched = 0
    for f in sorted(round_dir.glob("*.json")):
        if f.name in ("merge-log.json", "ledger.json", "cost.json"):
            continue
        try:
            data = json.loads(f.read_text())
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if not isinstance(data, dict):
            continue
        pid = data.get("persona_id") or f.stem.removeprefix("rebuttal-")
        for array in TYPE_KEYS.values():
            recs = data.get(array, []) or []
            merged = by_persona.get((array, pid), [])
            # Positional fallback: same count in file and ledger for this
            # seat and record type (a single merge of that seat's file).
            positional = len(merged) == len(recs) and not f.name.startswith("rebuttal-")
            for i, rec in enumerate(recs):
                tmp = str(rec.get("id", ""))
                mt = TEMP_ID.fullmatch(tmp)
                if not mt or tmp in idmap:
                    continue
                tk = text_key(rec)
                hits = index.get((array, pid, tk)) if tk else None
                if hits and len(hits) == 1:
                    final = hits[0]
                elif positional:
                    final = merged[i]
                else:
                    unmatched += 1
                    continue
                idmap[tmp] = final
                idmap[canon(mt)] = final
    # A record carried from an earlier round was written in that round, so its
    # temp IDs and shorthand resolve through that round's map. Repair rounds
    # oldest first so each round's map is saved before the next one needs it.
    origin = {}
    for d in sorted(round_dir.parent.iterdir()):
        if d.is_dir() and d.resolve() != round_dir.resolve():
            m = load(d / "merge-log.json", {}).get("idmap", {})
            for v in set(m.values()):
                origin.setdefault(v, m)
    for v in set(idmap.values()):
        origin[v] = idmap
    original = ledger_path.read_text()
    before = json.dumps(ledger)
    for key in ARRAYS:
        fixed = []
        for r in ledger.get(key, []):
            rid = str(r.get("id", "")) if isinstance(r, dict) else ""
            m = idmap if key in ("findings", "rulings") else origin.get(rid, idmap)
            fixed.append(rewrite(r, m, rec_pid(r)))
        ledger[key] = fixed
    if "assessment" in ledger:
        ledger["assessment"] = rewrite(ledger["assessment"], idmap)
    after = json.dumps(ledger)
    leftover = sorted(set(m.group(0) for m in TEMP_ID.finditer(after)))
    if after != before:
        dump(ledger_path, ledger, original)
    mlog["idmap"] = idmap
    (round_dir / "merge-log.json").write_text(json.dumps(mlog, indent=2) + "\n")
    print(f"repair: {len(idmap)} temp IDs mapped; {unmatched} persona "
          f"records could not be matched; leftover temp references: "
          f"{len(leftover)}" + (f" ({', '.join(leftover[:10])})" if leftover else ""))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ledger")
    ap.add_argument("round_dir")
    ap.add_argument("--repair", action="store_true",
                    help="fix leftover temp IDs in an already-merged ledger")
    ap.add_argument("--phase", type=int)
    ap.add_argument("--purpose")
    ap.add_argument("--personas", nargs="+",
                    help="persona ids in dispatch order")
    ap.add_argument("--files", nargs="*", default=None,
                    help="explicit files; default <persona>.json (or "
                         "rebuttal-<persona>.json when they exist and "
                         "<persona>.json was already merged)")
    args = ap.parse_args()

    ledger_path = Path(args.ledger)
    round_dir = Path(args.round_dir)
    if args.repair:
        return repair(ledger_path, round_dir)
    if args.phase is None or not args.purpose or not args.personas:
        ap.error("--phase, --purpose and --personas are required unless --repair")
    ledger = load(ledger_path, None)
    if ledger is None:
        print(f"error: {ledger_path} does not exist", file=sys.stderr)
        return 2
    ledger_text = ledger_path.read_text()
    for key in ARRAYS:
        ledger.setdefault(key, [])
    ledger.setdefault("roster", [])
    ledger.setdefault("phases", [])

    log_path = round_dir / "merge-log.json"
    mlog = load(log_path, {"merged_files": []})
    mlog.setdefault("merged_files", [])

    # Resolve the file list.
    files = []
    if args.files:
        files = [round_dir / f for f in args.files]
    else:
        for pid in args.personas:
            reb = round_dir / f"rebuttal-{pid}.json"
            plain = round_dir / f"{pid}.json"
            if reb.exists() and reb.name not in mlog["merged_files"]:
                files.append(reb)
            elif plain.exists() and plain.name not in mlog["merged_files"]:
                files.append(plain)
            else:
                print(f"note: no unmerged file for persona '{pid}' "
                      f"(abstention or already merged)")

    counters = {p: next_num(ledger, p) for p in TYPE_KEYS}
    idmap = dict(mlog.get("idmap", {}))  # temp IDs from earlier phases
    staged = []          # (array_key, record) in persona order
    roster_updates = []  # (persona_id, fields)
    contests = []        # (target_finding_id, {persona, note})
    handoff_answers = [] # (target_handoff_id, status)
    abstained = []
    merged_now = []

    for f in files:
        if not f.exists():
            abstained.append(f.stem)
            continue
        try:
            data = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            print(f"error: {f.name} is not valid JSON ({e}); treating as "
                  f"abstention", file=sys.stderr)
            abstained.append(f.stem)
            continue
        pid = data.get("persona_id") or f.stem.removeprefix("rebuttal-")

        # First pass: assign final IDs for this persona's new records.
        for key_prefix, array in TYPE_KEYS.items():
            for rec in data.get(array, []):
                tmp = str(rec.get("id", ""))
                final = f"{key_prefix}-{counters[key_prefix]:03d}"
                counters[key_prefix] += 1
                if tmp:
                    idmap[tmp] = final
                    mt = TEMP_ID.fullmatch(tmp)
                    if mt:
                        idmap[canon(mt)] = final
                rec["id"] = final
                rec.setdefault("recorded_by" if array == "evidence"
                               else "persona", pid)
                staged.append((array, rec))

        rf = {"competence": data.get("competence"),
              "view": data.get("view_revised") or data.get("view")}
        rf = {k: v for k, v in rf.items() if v}
        if rf:
            roster_updates.append((pid, rf))
        for c in data.get("contests", []):
            contests.append((c.get("finding_id"),
                             {"persona": pid, "note": c.get("note", "")}))
        for h in data.get("handoff_answers", []):
            handoff_answers.append((h.get("handoff_id"),
                                    h.get("status", "answered")))
        merged_now.append(f.name)

    # Second pass: rewrite temp-ID references everywhere in staged records.
    for array, rec in staged:
        ledger[array].append(rewrite(rec, idmap, rec_pid(rec)))

    for pid, fields in roster_updates:
        for entry in ledger["roster"]:
            if entry.get("persona_id") == pid:
                entry.update(fields)
                break
    for fid, note in contests:
        fid = fix_string(str(fid), idmap, note["persona"])
        for fnd in ledger["findings"]:
            if fnd.get("id") == fid:
                fnd.setdefault("contested_by", []).append(note)
                break
        else:
            print(f"warning: contest targets unknown finding {fid}",
                  file=sys.stderr)
    for hid, status in handoff_answers:
        hid = fix_string(str(hid), idmap)
        for h in ledger["handoffs"]:
            if h.get("id") == hid:
                h["status"] = status
                break

    ledger["phases"].append({
        "n": args.phase, "purpose": args.purpose,
        "personas": args.personas, "abstained": abstained,
        "summary": "PENDING — chair fills this so it reads like minutes",
        "notable": [],
    })

    dump(ledger_path, ledger, ledger_text)
    mlog["merged_files"].extend(merged_now)
    mlog["idmap"] = idmap
    log_path.write_text(json.dumps(mlog, indent=2) + "\n")
    n_new = len(staged)
    leftover = sorted(set(m.group(0) for m in
                          TEMP_ID.finditer(json.dumps([r for _, r in staged]))))
    leftover = [t for t in leftover if t not in idmap]
    print(f"merged {len(merged_now)} file(s), {n_new} record(s); "
          f"abstained: {abstained or 'none'}")
    if leftover:
        print(f"warning: {len(leftover)} temp reference(s) point at records "
              f"not yet merged (they resolve when that seat merges, or "
              f"run --repair): {', '.join(leftover[:10])}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
