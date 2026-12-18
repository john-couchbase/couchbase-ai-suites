#!/usr/bin/env python3
"""Offline planning for one search. No network, secrets or deployment access."""
import argparse
import json


def parse(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--need", choices=["similar", "key", "terms", "hybrid", "sparse"],
                        help="Use hybrid for vectors plus full-text in one request.")
    parser.add_argument("--filter", choices=["none", "broad", "selective", "first", "unsure"],
                        help="Scalar fields only. First means filter before similarity.")
    parser.add_argument("--geo", action="store_true", help="Require geospatial search with vectors.")
    parser.add_argument("--documents", type=int, help="Number of documents (not chunks per document).")
    parser.add_argument("--eligible", type=int, help="Number left by mandatory filters, before ranking.")
    parser.add_argument("--target", choices=["capella", "server"], help="Leave unset if unknown.")
    parser.add_argument("--access", choices=["offline", "console", "sdk"], default="offline")
    parser.add_argument("--embeddings", choices=["supplied", "local", "capella", "provider"],
                        help="Supplied means both stored vectors and query vectors are available.")
    args = parser.parse_args(argv)
    if args.documents is not None and args.documents <= 0:
        parser.error("Use a positive document count.")
    if args.eligible is not None:
        if args.documents is None or not 0 <= args.eligible <= args.documents:
            parser.error("Provide both counts with eligible between zero and the total.")
        if args.filter == "none" and args.eligible != args.documents and not args.geo and args.need != "hybrid":
            parser.error("Identify which constraint excluded records.")
    if args.need in ("key", "terms") and (args.geo or args.embeddings):
        parser.error("Clarify whether this is exact lookup or includes vector retrieval.")
    return args


def advise(a):
    result = {"status": "offline plan", "candidate": None, "next": None, "checks": []}
    docs = "https://docs.couchbase.com/"
    result["guides"] = [docs + prefix + "/vector-index/use-vector-indexes.html"
                        for target, prefix in [("capella", "cloud"), ("server", "server/current")]
                        if a.target in (target, None)]
    if a.eligible is not None:
        result["remaining"] = f"{a.eligible:,} of {a.documents:,} ({100*(a.eligible/a.documents):.6g}% remaining)"
    if not a.need:
        result["next"] = "What would someone type, and what should come back?"
        return result
    if a.eligible == 0:
        result["next"] = "No records qualify. Check data and required constraints before ranking."
        return result
    if a.need == "sparse":
        result["next"] = "Verify learned sparse indexing and scoring for the exact service and build."
        return result
    if a.need in ("key", "terms"):
        result["alternative"] = ("Fetch the exact document key." if a.need == "key"
                                 else "Check scalar equality for identifiers or text search for words.")
        result["next"] = "Test an expected match and a missing value."
        return result

    if a.geo or a.need == "hybrid":
        if a.documents and a.documents > 100_000_000:
            result["next"] = ("Check Search capacity against the documented approximate range and "
                              "expected growth before committing to a combined query.")
            return result
        result["candidate"] = "Search Vector Index"
        result["reason"] = "The query needs vector similarity and full-text or geospatial search together."
        result["checks"].append("Check projected document count and support for any mandatory prefilters.")
        if a.need == "hybrid":
            result["checks"].append("Separate a required phrase from a ranking boost.")
    elif a.filter == "selective" and a.eligible == a.documents and a.documents:
        result["next"] = "All documents qualify in this example. Must the fields be checked first?"
        return result
    elif a.filter in ("first", "selective"):
        result["candidate"] = "Composite Vector Index"
        result["reason"] = ("Field restrictions must run before similarity." if a.filter == "first"
                            else "Field predicates leave a small subset to search.")
    elif a.filter in ("none", "broad"):
        result["candidate"] = "Hyperscale Vector Index"
        result["reason"] = "Similarity is primary and field restrictions do not narrow the search much."
    else:
        result["next"] = ("Which field restrictions must run before similarity?" if a.eligible is not None
                          else "Must fields filter first, and roughly how many records would qualify?")
        return result

    checks = result["checks"]
    if result["candidate"] == "Search Vector Index":
        checks.append("For mandatory restrictions use a supported knn filter and constrain every other branch.")
    checks.append("Verify deployment, version, service and documented support before creating an index.")
    if a.access == "offline":
        checks.append("Rehearse locally with synthetic examples. No credentials required.")
    elif not a.target:
        result["next"] = "Are you using Capella or self-managed Server?"
        return result
    elif a.access == "console":
        checks.append("Use the signed-in console with scoped index and query permissions.")
    else:
        checks.append("Verify network access, backend TLS and scoped database credentials with a read.")
    if a.access == "offline":
        result["next"] = "Use synthetic vectors to test an expected match and a forbidden result locally."
    elif not a.embeddings:
        result["next"] = "What creates your document and query vectors today?"
    elif a.embeddings == "supplied":
        checks.append("Verify matching model, dimensions and metric for both supplied vectors.")
    elif a.embeddings == "local":
        checks.append("Confirm the local encoder is available for documents and queries.")
    else:
        checks.append("Verify a region-matched Model Service key for the chosen model." if a.embeddings == "capella"
                      else "Use the selected provider's secure backend credentials.")
    result["next"] = result["next"] or checks[0]
    return result


if __name__ == "__main__":
    print(json.dumps(advise(parse()), indent=2))
