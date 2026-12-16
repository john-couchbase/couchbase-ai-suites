"""Emit blind routing prompts or score a saved response list. Never calls a model."""
import argparse
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "tests" / "benchmark_routes.json"


def score(cases, replies):
    expected = {c["id"]: (c["expected_group"], c["expected_skill"]) for c in cases}
    if not expected or len(expected) != len(cases):
        raise ValueError("Expected unique, nonempty test cases.")
    seen = set()
    passed = []
    for reply in replies:
        key = reply["id"]
        if key in seen or key not in expected:
            raise ValueError("Duplicate or unknown response ID.")
        seen.add(key)
        step = reply.get("next_step")
        if (reply.get("group"), reply.get("skill")) == expected[key] and isinstance(step, str) and step.strip():
            passed.append(key)
    return {"total": len(expected), "matched": len(passed), "missed": sorted(set(expected) - set(passed))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=DEFAULT)
    parser.add_argument("--responses", type=Path)
    args = parser.parse_args()
    cases = json.loads(args.cases.read_text(encoding="utf-8"))["cases"]
    if args.responses is None:
        print(json.dumps([{k: c[k] for k in ("id", "request")} for c in cases], indent=2))
        return
    result = score(cases, json.loads(args.responses.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2))
    if result["missed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
