"""Score a small, frozen retrieval sample locally. Never send a query or change a cluster."""
import argparse
import json
from pathlib import Path


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key. Use one result per query.")
    return obj


def check_ids(ids):
    if (not isinstance(ids, list) or any(not isinstance(i, str) or not i.strip() for i in ids)
            or len(set(ids)) != len(ids)):
        raise ValueError("Use a list of distinct, nonempty string IDs.")


def check(plan, sample):
    if not isinstance(plan, dict) or not isinstance(sample, dict):
        raise ValueError("Supply a frozen plan and one sample as JSON objects.")
    metric, k, floor = (plan.get(f) for f in ("metric", "k", "minimum"))
    if metric not in ("hit_at_k", "recall_at_k") or type(k) is not int or k <= 0:
        raise ValueError("Choose hit_at_k or recall_at_k and a positive integer k.")
    if type(floor) not in (int, float) or not 0 < floor <= 1:
        raise ValueError("Set the agreed minimum quality as a fraction above 0 through 1.")
    if not isinstance(plan.get("sample_id"), str) or not plan["sample_id"].strip() or (
            sample.get("sample_id") != plan["sample_id"]):
        raise ValueError("Use the same frozen sample ID for the plan and results.")
    if not isinstance(sample.get("settings_id"), str) or not sample["settings_id"].strip():
        raise ValueError("Record the tested configuration alias in settings_id.")
    expected, results = plan.get("expected"), sample.get("results")
    if not isinstance(expected, dict) or not expected or not isinstance(results, dict):
        raise ValueError("Supply expected IDs by query and a results object.")
    if results.keys() - expected.keys():
        raise ValueError("Results include queries outside the frozen sample.")

    count = len(expected)
    missing = errors = points = 0
    for query, truth in expected.items():
        check_ids(truth)
        if not query.strip() or not truth or (metric == "recall_at_k" and len(truth) != k):
            raise ValueError("Each query needs known answers. Recall requires exactly k true neighbors.")
        if query not in results:
            missing += 1
            continue
        found = results[query]
        if found is None:
            errors += 1
            continue
        check_ids(found)
        hits = len(set(found[:k]).intersection(truth))
        points += hits if metric == "recall_at_k" else int(hits > 0)
    quality = points / (count * k if metric == "recall_at_k" else count)
    passed = not (missing or errors) and quality >= floor
    return {"queries": count, "missing": missing, "errors": errors, "metric": metric,
            "k": k, "quality": quality, "minimum": floor,
            "sample_check": "pass" if passed else "hold", "capacity": "unverified"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("sample", type=Path)
    args = parser.parse_args()
    try:
        report = check(*(json.loads(f.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
                         for f in (args.plan, args.sample)))
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["sample_check"] == "pass" else 1)
