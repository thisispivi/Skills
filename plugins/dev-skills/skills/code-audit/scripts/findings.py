"""Group sanitized observations. No remote calls, artifact uploads or auto-confirmation."""
import argparse
import json
from pathlib import Path
import re
import sys

FIELDS = set("id cause_key category source specialist location severity confidence verification evidence "
             "impact root_cause dependencies effort acceptance regression_tests standards limitations "
             "preconditions controls".split())
LISTS = set("dependencies acceptance regression_tests standards limitations".split())
VALUES = dict(severity="critical high medium low info", confidence="high medium low",
              verification="confirmed suspected rejected unverified", effort="xs s m l xl")


def validate(row):
    if not isinstance(row, dict):
        raise ValueError("expected an object")
    missing = sorted(FIELDS - set(row))
    if missing:
        raise ValueError("missing fields: " + ", ".join(missing))
    if set(row) != FIELDS:
        raise ValueError("%d unknown field(s)" % len(set(row) - FIELDS))
    for field in FIELDS:
        values = row[field] if field in LISTS else [row[field]]
        if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
            raise ValueError("%s must be %s" % (field, "a list of non-empty strings" if field in LISTS else "a non-empty string"))
    for field, choices in VALUES.items():
        if row[field] not in choices.split():
            raise ValueError("%s must be one of: %s" % (field, choices))
    if not re.fullmatch(r"(CA|UX|SA|PT|RA|LA|FI|PL|PC)-[a-zA-Z0-9]+-[a-z0-9-]+", row["id"]):
        raise ValueError("invalid id")
    if not re.fullmatch(r"[a-z0-9][a-z0-9./_-]*", row["cause_key"]):
        raise ValueError("invalid stable cause")
    if row["verification"] == "confirmed" and (not row["acceptance"] or not row["regression_tests"]):
        raise ValueError("missing acceptance or regression test")


def merge(reports):
    groups, aliases, limits = {}, {}, []
    repo = reports[0]["repository"]
    revision = reports[0]["tree"]
    head = reports[0]["revision"]
    if not repo or not revision:
        raise ValueError("missing repository or tree")
    for number, report in enumerate(reports, 1):
        if (report["repository"], report["tree"], report["revision"]) != (repo, revision, head):
            raise ValueError("different repositories or snapshots")
        if report["complete"] is not True:
            limits.append("partial or interrupted input")
        if not isinstance(report["findings"], list) or not isinstance(report["limitations"], list):
            raise ValueError("expected lists")
        limits.extend(report["limitations"])
        for index, row in enumerate(report["findings"], 1):
            try:
                validate(row)
            except ValueError as err:
                raise ValueError("report %d, finding %d: %s" % (number, index, err)) from None
            key = row["cause_key"]
            if aliases.setdefault(row["id"], key) != key:
                raise ValueError("conflicting stable ID")
            group = groups.setdefault(key, dict(id=row["id"], observations=[]))
            if row not in group["observations"]:
                group["observations"].append(row)
    for group in groups.values():
        rows = group["observations"]
        verdicts = {(r["verification"], r["severity"]) for r in rows}
        group["verification"] = rows[0]["verification"] if len(verdicts) == 1 else "disputed"
    return dict(repository=repo, tree=revision, revision=head, groups=groups, limitations=sorted(set(limits)),
                complete=all(r["complete"] is True for r in reports))


def coverage(requirements, reviews):
    """Match version-qualified ASVS IDs to a separately supplied applicable universe."""
    if not isinstance(requirements, list) or not requirements or len(set(requirements)) != len(requirements):
        raise ValueError("expected distinct requirement IDs")
    if not isinstance(reviews, dict) or set(reviews) - set(requirements):
        raise ValueError("unknown review IDs")
    result = {}
    for key in requirements:
        if not re.fullmatch(r"v\d+\.\d+\.\d+-\d+\.\d+\.\d+", key):
            raise ValueError("expected versioned ASVS IDs")
        record = reviews.get(key, {"status": "unverified", "reason": "missing review"})
        if record["status"] not in ("met", "gap", "unverified", "na") or not record["reason"].strip():
            raise ValueError("missing status or evidence")
        if record["status"] == "gap" and not record.get("finding"):
            raise ValueError("missing linked finding")
        result[key] = record
    return result


def summarize_sarif(log):
    """Only numeric counts can cross the raw SARIF boundary."""
    if log["version"] != "2.1.0" or not isinstance(log["runs"], list) or not log["runs"]:
        raise ValueError("unsupported or empty SARIF")
    counts = []
    for run in log["runs"]:
        results = run.get("results")
        invocations = run.get("invocations", [])
        if not isinstance(results, list) or not all(isinstance(r, dict) for r in results):
            raise ValueError("missing results")
        counts.append(dict(candidates=len(results), execution="unknown" if not invocations else
                           "success" if all(i.get("executionSuccessful") is True for i in invocations) else "incomplete"))
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("merge", "coverage", "sarif"))
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        data = [json.loads(p.read_text("utf-8-sig")) for p in args.files]
        if args.mode == "merge":
            result = merge(data)
        elif args.mode == "coverage":
            result = coverage(*data)
        else:
            result = summarize_sarif(*data)
        print(json.dumps(result, indent=2))
    except KeyError as err:
        sys.exit("Invalid or partial input: missing key %s. Coverage unverified." % err)
    except ValueError as err:
        sys.exit("Invalid or partial input: %s. Coverage unverified." % err)
    except (TypeError, OSError, AttributeError):
        sys.exit("Invalid or partial input. Check the file paths, schema and snapshot. Coverage unverified.")


if __name__ == "__main__":
    main()
