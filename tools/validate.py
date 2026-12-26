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
SCHEMAS = os.path.join(HERE, "..", "schema")
LATEST = "0.6"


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


def validator_for(record):
    """Check each record against the version of the format it says it uses."""
    version = str(record.get("ea:schemaVersion", LATEST))
    path = os.path.join(SCHEMAS, f"foodway-record-{version}.schema.json")
    if not os.path.exists(path):
        path = os.path.join(SCHEMAS, f"foodway-record-{LATEST}.schema.json")
    return jsonschema.Draft202012Validator(json.load(open(path, encoding="utf-8")))


def person_errors(record):
    """Check that lineage links point to people listed in this record (0.6 on)."""
    if str(record.get("ea:schemaVersion", LATEST)) in ("0.1", "0.2", "0.3", "0.4", "0.5"):
        return []
    errors = []
    people = record.get("ea:people", [])
    ids = set()
    if isinstance(people, list):
        for person in people:
            if isinstance(person, dict) and isinstance(person.get("ea:id"), str):
                pid = person["ea:id"]
                if pid in ids:
                    errors.append(f"person id listed more than once in ea:people: {pid}")
                ids.add(pid)

    def walk(obj, path):
        if isinstance(obj, dict):
            for key, value in obj.items():
                here = f"{path}/{key}" if path else key
                if key == "ea:personRef" and isinstance(value, str) and value not in ids:
                    errors.append(f"{here} - person id used but not listed in ea:people: {value}")
                walk(value, here)
        elif isinstance(obj, list):
            for i, value in enumerate(obj):
                walk(value, f"{path}/{i}")

    walk(record, "")

    steps = record.get("ea:steps", [])
    positions = set()
    if isinstance(steps, list):
        for i, step in enumerate(steps):
            if isinstance(step, dict):
                pos = step.get("ea:position", i + 1)
                if isinstance(pos, int):
                    positions.add(pos)
    voices = record.get("ea:voices", [])
    if isinstance(voices, list):
        for i, voice in enumerate(voices):
            if isinstance(voice, dict) and "ea:stepPosition" in voice:
                pos = voice["ea:stepPosition"]
                if isinstance(pos, int) and pos not in positions:
                    errors.append(f"ea:voices/{i}/ea:stepPosition - no step has position {pos}")
    return errors


def main(paths):
    failed = False
    for path in paths:
        record = json.load(open(path, encoding="utf-8"))
        errors = list(validator_for(record).iter_errors(record))
        listed = {s["ea:id"] for s in record.get("ea:sources", [])}
        missing = source_ids_used(record, set()) - listed
        extra = person_errors(record)
        if errors or missing or extra:
            failed = True
            print(f"FAIL  {path}")
            for e in errors:
                print("   ", "/".join(str(p) for p in e.path) or "(top)", "-", e.message[:200])
            for e in extra:
                print("   ", e)
            for m in sorted(missing):
                print("    source id used but not listed in ea:sources:", m)
        else:
            print(f"OK    {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    files = sys.argv[1:] or glob.glob(os.path.join(HERE, "..", "examples", "*.jsonld"))
    sys.exit(main(files))
