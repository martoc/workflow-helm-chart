"""Validate the workflow and composite action files before a version is tagged.

Called by `make validate`, which the tagging workflow runs first, so a commit whose
workflows do not parse gets no tag and never reaches the callers on the floating tag.
"""

import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent / ".github"


def problems(path: pathlib.Path) -> list[str]:
    """Return what is wrong with one file, or an empty list."""
    try:
        document = yaml.safe_load(path.read_text())
    except yaml.YAMLError as error:
        return [f"does not parse: {error}"]
    if not isinstance(document, dict):
        return ["is not a mapping"]
    found = []
    if path.parent.name == "workflows":
        # PyYAML reads the bare key `on` as the boolean True.
        if "on" not in document and True not in document:
            found.append("has no `on` trigger")
        if not document.get("jobs"):
            found.append("has no jobs")
    elif path.name in ("action.yml", "action.yaml") and "runs" not in document:
        found.append("has no `runs` section")
    return found


def main() -> int:
    files = sorted(p for p in ROOT.rglob("*") if p.suffix in (".yml", ".yaml"))
    if not files:
        print(f"no workflow files under {ROOT}", file=sys.stderr)
        return 1
    failed = 0
    for path in files:
        for problem in problems(path):
            failed += 1
            print(f"{path.relative_to(ROOT.parent)}: {problem}", file=sys.stderr)
    print(f"checked {len(files)} files, {failed} problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
