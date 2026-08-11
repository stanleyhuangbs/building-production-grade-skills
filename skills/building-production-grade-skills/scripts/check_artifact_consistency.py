#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def check_consistency(canonical_path: Path, manifest_path: Path) -> list[str]:
    canonical_path = Path(canonical_path)
    manifest_path = Path(manifest_path)
    canonical = json.loads(canonical_path.read_text(encoding="utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    root = manifest_path.parent
    errors: list[str] = []

    for output in manifest.get("required_outputs", []):
        if not (root / output).is_file():
            errors.append(f"missing required output: {output}")

    shared = canonical.get("shared", {})
    for shared_id in manifest.get("shared_ids", []):
        if shared_id not in shared:
            errors.append(f"unresolved shared id: {shared_id}")

    canonical_meta = canonical.get("metadata", {})
    manifest_meta = manifest.get("metadata", {})
    for key, value in canonical_meta.items():
        if key in manifest_meta and manifest_meta[key] != value:
            errors.append(f"metadata drift: {key}")

    if not manifest.get("provenance"):
        errors.append("missing provenance metadata")
    return errors


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: check_artifact_consistency.py CANONICAL_JSON MANIFEST_JSON", file=sys.stderr)
        return 2
    errors = check_consistency(Path(sys.argv[1]), Path(sys.argv[2]))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: required outputs, shared IDs, metadata, and provenance are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
