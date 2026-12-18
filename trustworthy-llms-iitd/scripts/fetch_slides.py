"""Download lecture slides into each lecture's slides/ folder, from the course's public GitHub repo.

Usage (from the repo root):
    python scripts/fetch_slides.py                     # every lecture
    python scripts/fetch_slides.py --only 21,22,23     # just these
    python scripts/fetch_slides.py --annotated         # also the annotated versions
Files you already have are skipped.
"""
import argparse, json, urllib.request
from pathlib import Path
from urllib.parse import quote

REPO = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/lcs2-iitd/ELL8299-2601/main/"
SITE = "https://lcs2-iitd.github.io/ELL8299-2601/"
LECS = json.loads((REPO / "lectures.json").read_text(encoding="utf-8"))


def download(path, dest):
    for base in (RAW, SITE):
        try:
            req = urllib.request.Request(base + quote(path), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=120) as r:
                dest.write_bytes(r.read())
            return True
        except Exception as e:
            err = e
    print(f"  failed {path}: {err}")
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma-separated lecture numbers, e.g. 21,22,23")
    ap.add_argument("--annotated", action="store_true", help="also download the annotated slides")
    args = ap.parse_args()
    wanted = {int(x) for x in args.only.split(",")} if args.only else None
    for lec in LECS:
        if wanted and lec["num"] not in wanted:
            continue
        out = REPO / "lectures" / lec["folder"] / "slides"
        out.mkdir(parents=True, exist_ok=True)
        for path in filter(None, [lec["slides"]] + ([lec["scribe"]] if args.annotated else [])):
            dest = out / Path(path).name
            if dest.exists():
                print(f"Lec {lec['num']:02d}  have {dest.name}")
            elif download(path, dest):
                print(f"Lec {lec['num']:02d}  got  {dest.name}")


if __name__ == "__main__":
    main()
