"""Validate Foodway Record files.

Usage:
    pip install jsonschema
    python tools/validate.py examples/*.jsonld
"""
import glob
import json
import os
import sys

import jsonschema

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "..", "schema", "foodway-record-0.2.schema.json")


def source_ids_used(obj, found):
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key == "ea:source":
                found.update([value] if isinstance(value, str) else value)
            source_ids_used(value, found)
    elif isinstance(obj, list):
        for value in obj:
            source_ids_used(value, found)
    return found


def main(paths):
    validator = jsonschema.Draft202012Validator(json.load(open(SCHEMA, encoding="utf-8")))
    failed = False
    for path in paths:
        record = json.load(open(path, encoding="utf-8"))
        errors = list(validator.iter_errors(record))
        listed = {s["ea:id"] for s in record.get("ea:sources", [])}
        missing = source_ids_used(record, set()) - listed
        if errors or missing:
            failed = True
            print(f"FAIL  {path}")
            for e in errors:
                print("   ", "/".join(str(p) for p in e.path) or "(top)", "-", e.message[:200])
            for m in sorted(missing):
                print("    source id used but not listed in ea:sources:", m)
        else:
            print(f"OK    {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    files = sys.argv[1:] or glob.glob(os.path.join(HERE, "..", "examples", "*.jsonld"))
    sys.exit(main(files))
