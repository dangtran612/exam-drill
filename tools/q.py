"""Compact reader for data/*.json so agents never open the large files.

  python tools/q.py                 -> one line per exam (file, count, tips, title)
  python tools/q.py <file> <n>      -> question n: stem, answers, tip (truncated)
"""
import json, pathlib, sys

D = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(f):
    f = f if f.endswith(".json") else f + ".json"
    return json.loads((D / f).read_text("utf-8"))


if len(sys.argv) == 1:
    for f in json.loads((D / "manifest.json").read_text("utf-8")):
        d = load(f)
        qs = d["questions"]
        print(f"{f} | {len(qs)}q | tips {sum(1 for q in qs if q.get('tip'))} | {d['metadata']['title']}")
else:
    d = load(sys.argv[1])
    q = next(x for x in d["questions"] if x["question_number"] == int(sys.argv[2]))
    print(q["question_type"], "|", q["stem"][:400])
    print("ANS:", q["correct_answers"] or q["statements"] or q["dropdowns"])
    print("TIP:", q.get("tip"))
