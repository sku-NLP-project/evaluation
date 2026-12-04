"""IDEON 테스트 시나리오(JSON) 스키마 및 Enum 유효성 검증 스크립트."""

from __future__ import annotations

import json
import sys
from pathlib import Path

VALID_CATEGORIES = {
    "SERVICE_OVERVIEW",
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS",
}

VALID_ISSUE_TYPES = {
    "CONTRADICTION",
    "MISSING",
    "UNCLEAR",
    "MISALIGNED",
    "RISK",
}

VALID_DATASETS = {"dev", "eval"}
VALID_TRACKS = {"single_turn", "multi_turn"}

REQUIRED_TOP_KEYS = {
    "scenario_id",
    "dataset",
    "track",
    "title",
    "description",
    "turns",
    "ground_truth",
}

REQUIRED_GROUND_TRUTH_KEYS = {
    "provided_categories",
    "missing_categories",
    "expected_issues",
    "confirmed_constraints",
    "must_not_hallucinate",
}


def validate_scenario(path: Path) -> list[str]:
    """단일 시나리오 JSON 파일을 검증하고 오류 메시지 목록을 반환한다."""
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{path}: invalid JSON ({exc})"]

    if not isinstance(data, dict):
        return [f"{path}: root must be a JSON object"]

    missing_top = REQUIRED_TOP_KEYS - data.keys()
    if missing_top:
        errors.append(f"{path}: missing top-level keys {sorted(missing_top)}")
        return errors

    if data["dataset"] not in VALID_DATASETS:
        errors.append(f"{path}: invalid dataset {data['dataset']!r}")
    if data["track"] not in VALID_TRACKS:
        errors.append(f"{path}: invalid track {data['track']!r}")

    turns = data["turns"]
    if not isinstance(turns, list) or not turns:
        errors.append(f"{path}: 'turns' must be a non-empty list")
    else:
        for idx, turn in enumerate(turns, start=1):
            if not isinstance(turn, dict):
                errors.append(f"{path}: turn[{idx}] must be an object")
                continue
            if turn.get("turn") != idx:
                errors.append(f"{path}: turn[{idx}].turn expected {idx}, got {turn.get('turn')!r}")
            if not isinstance(turn.get("user_input"), str) or not turn["user_input"].strip():
                errors.append(f"{path}: turn[{idx}].user_input must be a non-empty string")

    gt = data["ground_truth"]
    if not isinstance(gt, dict):
        errors.append(f"{path}: 'ground_truth' must be an object")
        return errors

    missing_gt = REQUIRED_GROUND_TRUTH_KEYS - gt.keys()
    if missing_gt:
        errors.append(f"{path}: missing ground_truth keys {sorted(missing_gt)}")
        return errors

    provided = gt["provided_categories"]
    missing = gt["missing_categories"]
    for field_name, items in (("provided_categories", provided), ("missing_categories", missing)):
        if not isinstance(items, list):
            errors.append(f"{path}: ground_truth.{field_name} must be a list")
            continue
        invalid = [item for item in items if item not in VALID_CATEGORIES]
        if invalid:
            errors.append(f"{path}: invalid categories in {field_name}: {invalid}")

    if isinstance(provided, list) and isinstance(missing, list):
        overlap = set(provided) & set(missing)
        if overlap:
            errors.append(f"{path}: categories in both provided and missing: {sorted(overlap)}")

    issues = gt["expected_issues"]
    if not isinstance(issues, list):
        errors.append(f"{path}: ground_truth.expected_issues must be a list")
    else:
        for idx, issue in enumerate(issues, start=1):
            if not isinstance(issue, dict):
                errors.append(f"{path}: expected_issues[{idx}] must be an object")
                continue
            if issue.get("type") not in VALID_ISSUE_TYPES:
                errors.append(f"{path}: expected_issues[{idx}].type invalid: {issue.get('type')!r}")
            related = issue.get("related_categories", [])
            if not isinstance(related, list) or any(cat not in VALID_CATEGORIES for cat in related):
                errors.append(f"{path}: expected_issues[{idx}].related_categories invalid: {related!r}")
            if not isinstance(issue.get("description"), str) or not issue["description"].strip():
                errors.append(f"{path}: expected_issues[{idx}].description must be a non-empty string")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    scenario_files = sorted((root / "scenarios").rglob("*.json"))
    if not scenario_files:
        print("ERROR: No scenario JSON files found under scenarios/", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for path in scenario_files:
        all_errors.extend(validate_scenario(path))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: {len(scenario_files)} scenario(s) validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
