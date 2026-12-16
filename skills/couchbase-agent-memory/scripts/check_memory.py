"""Check sanitized receipts for the seven-step memory sample. No network calls."""
import argparse
import json
from pathlib import Path

PLAN = json.loads((Path(__file__).resolve().parents[1] / "assets/memory-sample.json").read_text())


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate entry in receipt.")
    return obj


def check(receipt):
    if not isinstance(receipt, dict) or receipt.get("sample_id") != PLAN["sample_id"]:
        raise ValueError("Supply a receipt for the frozen memory sample.")
    if any(not isinstance(receipt.get(k), str) or not receipt[k].strip()
           for k in ("system_id", "settings_id")):
        raise ValueError("Provide distinct system and configuration aliases.")
    if receipt.get("source") not in ("offline", "live") or receipt.get("mode") not in ("native", "assisted"):
        raise ValueError("Identify offline/live evidence and native/assisted mode.")
    observed = receipt.get("results")
    if not isinstance(observed, dict) or observed.keys() - PLAN["expected"].keys():
        raise ValueError("Use the step IDs from memory-sample.json.")
    checks = {}
    for step, expected in PLAN["expected"].items():
        value = observed.get(step)
        if value is None:
            status = "unverified"
        elif expected is True:
            if type(value) is not bool:
                raise ValueError("Record verified mutations as true, failed as false or unknown as null.")
            status = "pass" if value else "failed"
        elif not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
            raise ValueError("Use a list of observed values for a successful recall or null on failure.")
        elif step in ("isolated", "forgotten") and value:
            status = "leak"
        elif step == "updated" and set(value).intersection(PLAN["expected"]["recall"]):
            status = "stale"
        else:
            status = "pass" if set(value) == set(expected) else "mismatch"
        checks[step] = status
    return {"source": receipt["source"], "mode": receipt["mode"], "checks": checks,
            "sample_check": "pass" if set(checks.values()) == {"pass"} else "hold",
            "capacity": "unverified"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        report = check(json.loads(args.receipt.read_text(encoding="utf-8"), object_pairs_hook=unique_keys))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["sample_check"] == "pass" else 1)
