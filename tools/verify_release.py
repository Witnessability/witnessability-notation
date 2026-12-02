"""Verify the files of a Witnessability Notation 0.10 public snapshot offline."""

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_files(record):
    for name, expected in record["files"].items():
        path = ROOT / name
        if Path(name).is_absolute() or ".." in Path(name).parts or path.is_symlink():
            raise ValueError(f"Unexpected manifest path: {name}")
        if path.stat().st_size != expected["bytes"] or digest(path) != expected["sha256"]:
            raise ValueError(f"File differs from release manifest: {name}")
    print(f'{len(record["files"])} files match the {record["notation_version"]} manifest.')


def verify_schema():
    try:
        from jsonschema import Draft202012Validator
    except ImportError as exc:
        raise SystemExit("--schema requires the Python package jsonschema >= 4.18.") from exc

    schema = json.loads((ROOT / "schemas/source.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    examples = ROOT / "examples"
    good = json.loads((examples / "submission-received.json").read_text(encoding="utf-8"))
    bad = json.loads((examples / "empty-band.invalid.json").read_text(encoding="utf-8"))
    validator.validate(good)
    errors = list(validator.iter_errors(bad))
    if len(errors) != 1 or list(errors[0].absolute_path) != ["bands", 1, "boundaries"] or errors[0].validator != "minItems":
        raise ValueError("Expected one minItems error for the empty band's boundaries")
    print("JSON Schema accepted the submission example and rejected the empty band at /bands/1/boundaries.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", action="store_true", help="check the two example sources against the versioned schema")
    args = parser.parse_args()
    record = json.loads((ROOT / "RELEASE.json").read_text(encoding="utf-8"))
    verify_files(record)
    if args.schema:
        verify_schema()


if __name__ == "__main__":
    main()
