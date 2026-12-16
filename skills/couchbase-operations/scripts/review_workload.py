"""Offline review of sanitized workload profiles. No cloud access or provisioning."""
import argparse
import json
import math
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "workload.json"
FIELDS = tuple(json.loads(TEMPLATE.read_text(encoding="utf-8")))
COUNTS = {"records", "vectors", "dimensions", "bits_per_component", "users",
          "requests", "concurrency", "top_k", "nodes", "sessions_per_user", "facts_per_user"}
RATES = {"avg_record_bytes", "qps", "p95_ms"}
BASE = ("operation", "timed_steps", "qps", "concurrency", "p95_ms",
        "quality_goal", "traffic_mix", "nodes", "service_layout")
MEMORY = ("users", "sessions_per_user", "facts_per_user", "memory_mode", "session_scope",
          "retention_policy", "correction_policy", "query_set_id")
VECTOR = ("vectors", "dimensions", "metric", "top_k", "filters", "index_type")


def validate(profile):
    if not isinstance(profile, dict) or set(profile).difference(FIELDS):
        raise ValueError("Use a JSON object with fields from workload.json")
    for key, value in profile.items():
        if value is None:
            continue
        if key in COUNTS:
            valid = type(value) is int and value > 0
        elif key in RATES:
            valid = type(value) in (int, float) and 0 < value < math.inf
        elif key == "memory_mode":
            valid = value in ("native", "assisted")
        elif key == "recall_at_k":
            valid = type(value) in (int, float) and 0 <= value <= 1
        else:
            valid = isinstance(value, str) and value.strip()
        if not valid:
            raise ValueError(f"Invalid {key}. Check the worksheet or use null for unknown.")


def comparison_notes(target, baseline, changed):
    """Look for blockers. Matching worksheet fields alone cannot prove a fair run."""
    if not all(p.get("operation") and p.get("timed_steps") for p in (target, baseline)):
        return ["Define the operation and timed steps on both sides before comparing results."]
    if changed.intersection(("operation", "timed_steps")):
        return ["Different operations or timing boundaries. Report separate tests."]
    notes = []
    controls = {"traffic_mix", "concurrency", "quality_goal", "warmup_policy"}
    if target["operation"] in ("vector_search", "hybrid_search"):
        controls.update(("corpus_id", "query_set_id", "embeddings_id", "vectors",
                         "dimensions", "metric", "top_k", "filters"))
    if target["operation"] == "agent_memory":
        controls.update(MEMORY)
        if "memory_mode" in changed:
            notes.append("Report native and assisted memory separately.")
        notes.append("Verify both memory cycles before comparing speed or cost.")
    if target["operation"] == "vector_search":
        if any(p.get("recall_at_k") is None for p in (target, baseline)):
            notes.append("Measure recall at the same K on both sides before comparing speed.")
        elif "recall_at_k" in changed:
            notes.append("Recall differs. Withhold a speed ranking unless it meets the agreed tolerance.")
    missing = sorted(k for k in controls if any(p.get(k) is None for p in (target, baseline)))
    if missing:
        notes.append("Unconfirmed controls: " + ", ".join(missing))
    if changed & controls:
        notes.append("Reconcile different controls: " + ", ".join(sorted(changed & controls)))
    return notes


def review(target, baseline=None):
    validate(target)
    notes = []
    required = list(BASE)
    operation = target.get("operation")
    if not operation:
        notes.append("What should each system do for one request, and what will you measure?")
    elif not target.get("timed_steps"):
        notes.append("Which steps are included in the measurement?")
    if operation in ("vector_search", "hybrid_search"):
        required.extend(VECTOR)
    elif operation == "agent_memory":
        required.extend(MEMORY)
        notes.append("Measure memory writes, recalls, corrections, deletion and isolation separately from retrieval.")
    elif operation in ("key_value", "sql", "text_search"):
        required.extend(("records", "avg_record_bytes"))
    elif operation:
        notes.append("Custom operation. Define task-specific correctness and controls before testing.")
    if not any(target.get(key) for key in ("records", "vectors", "users")):
        notes.append("Clarify stored data scale separately from request volume.")
    if target.get("nodes") == 1:
        notes.append("Single-node scope only. Distributed performance needs a separate run.")
    dims = [target.get(k) for k in ("vectors", "dimensions", "bits_per_component")]
    payload = None
    if all(dims):
        count, width, bits = dims
        payload = count * ((width * bits + 7) // 8)
        notes.append("Raw packed values only. Treat RAM, disk, indexes and replicas separately.")
    elif target.get("vectors"):
        notes.append("Dense payload unknown. Confirm dimensions and stored precision if applicable.")
    changed, missing_baseline = [], []
    if baseline is None:
        notes.append("No measured baseline supplied.")
    else:
        validate(baseline)
        missing_baseline = [k for k in FIELDS if baseline.get(k) is None
                            and (k in required or target.get(k) is not None or k == "evidence")]
        changed = [k for k in FIELDS if k != "evidence" and target.get(k) is not None
                   and baseline.get(k) is not None and target[k] != baseline[k]]
        if "evidence" in missing_baseline:
            notes.append("Missing run evidence. Treat baseline inputs as reported assumptions.")
        notes.extend(comparison_notes(target, baseline, set(changed)))
        if any(k in changed and target[k] > baseline[k]
               for k in ("records", "vectors", "users", "sessions_per_user", "facts_per_user", "requests", "qps", "concurrency")):
            notes.append("Target exceeds the supplied baseline on at least one count or rate. Test that change.")
    return {"capacity": "unverified", "raw_vector_bytes": payload,
            "missing_target": [k for k in required if target.get(k) is None],
            "missing_baseline": missing_baseline, "differences": changed, "notes": notes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    try:
        target = json.loads(args.target.read_text(encoding="utf-8"))
        baseline = None
        if args.baseline:
            baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
            if baseline is None:
                parser.error("The baseline must be a JSON object.")
        print(json.dumps(review(target, baseline), indent=2))
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))
