#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patent_crop_next import build
SPEC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patent_figures_1218b.json")
if __name__ == "__main__":
    want = set(sys.argv[1:])
    for s in json.load(open(SPEC, encoding="utf-8")):
        if want and s["story"] not in want:
            continue
        build(s)
