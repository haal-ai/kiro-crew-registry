"""Render a registry for a release channel from a neutral or private catalog."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(catalog: list[dict], channel: str) -> list[dict]:
    if channel not in {"latest", "next"}:
        raise ValueError("channel must be latest or next")
    return [{"name": app["name"], "repo": app["repo"],
             "gitUrl": app["repo"], "branch": channel} for app in catalog]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=ROOT / "catalog.json")
    parser.add_argument("--channel", choices=("latest", "next"), required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "app-registry.json")
    args = parser.parse_args()
    catalog = json.loads(args.catalog.read_text())
    result = render(catalog, args.channel)
    from check_portability import check_registry
    import tempfile
    with tempfile.TemporaryDirectory() as temporary:
        candidate = Path(temporary) / "app-registry.json"
        candidate.write_text(json.dumps(result))
        problems = check_registry(candidate, args.channel)
    if problems:
        parser.error("; ".join(problems))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
