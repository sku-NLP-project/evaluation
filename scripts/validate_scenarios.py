"""IDEON 테스트 시나리오(JSON) 스키마 v1.1 및 Enum·정합성 검증 스크립트."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.1"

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

VALID_DATASETS = {"dev", "eval", "holdout"}
VALID_TRACKS = {"single_turn", "multi_turn"}
VALID_VERSIONS = {"v1", "v2", "v3", "v4"}
VALID_ROLES = {"Planner", "Interviewer", "Critic", "Evaluator", "Writer"}
VALID_TURN_ACTIONS = {"analyze", "send_message", "send_message_and_update"}

REQUIRED_TOP_KEYS = {
    "schema_version",
    "scenario_id",
    "dataset",
    "track",
    "applicable_versions",
    "title",
    "description",
    "execution",
    "turns",
    "ground_truth",
}

REQUIRED_EXECUTION_KEYS = {
    "target_roles",
    "auto_confirm_drafts",
    "auto_confirm_suggestions",
    "invoke_critic_after_confirm",
    "invoke_evaluator_on_complete",
    "invoke_writer_on_complete",
    "notes",
}

REQUIRED_TURN_KEYS = {"turn", "action", "user_input"}

REQUIRED_GROUND_TRUTH_KEYS = {
    "provided_categories",
    "partial_categories",
    "missing_categories",
    "expected_issues",
    "confirmed_constraints",
    "must_not_hallucinate",
}

REQUIRED_ISSUE_KEYS = {"id", "type", "accepted_types", "related_categories", "description"}
REQUIRED_CONSTRAINT_KEYS = {"id", "text", "introduced_at_turn", "updated_at_turn"}

MAX_EXPECTED_ISSUES = 3


def _is_non_empty_str(val: Any) -> bool:
    return isinstance(val, str) and bool(val.strip())


def _is_strict_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def _check_keys(
    obj: dict[str, Any],
    required: set[str],
    context: str,
    errors: list[str],
) -> bool:
    missing = required - obj.keys()
    extra = obj.keys() - required
    if missing:
        errors.append(f"{context}: missing keys {sorted(missing)}")
    if extra:
        errors.append(f"{context}: unexpected extra keys {sorted(extra)}")
    return not missing


def _validate_enum_list(
    items: Any,
    allowed: set[str],
    context: str,
    errors: list[str],
    *,
    allow_empty: bool = True,
) -> list[str]:
    if not isinstance(items, list):
        errors.append(f"{context}: must be a list")
        return []
    if not allow_empty and not items:
        errors.append(f"{context}: must be a non-empty list")
        return []
    seen: set[str] = set()
    valid_items: list[str] = []
    for item in items:
        if not isinstance(item, str) or item not in allowed:
            errors.append(f"{context}: invalid value {item!r}")
            continue
        if item in seen:
            errors.append(f"{context}: duplicate value {item!r}")
            continue
        seen.add(item)
        valid_items.append(item)
    return valid_items


def _validate_directory_alignment(
    path: Path,
    dataset: Any,
    track: Any,
    errors: list[str],
) -> None:
    resolved = path.resolve()
    parts = resolved.parts
    scenarios_indices = [idx for idx, part in enumerate(parts) if part == "scenarios"]
    if not scenarios_indices:
        return

    rel_parts = parts[scenarios_indices[-1] + 1 :]
    if not rel_parts:
        return

    bucket = rel_parts[0]
    if bucket == "dev":
        if dataset != "dev":
            errors.append(f"{path}: file under scenarios/dev/ must have dataset='dev', got {dataset!r}")
        if len(rel_parts) != 2:
            errors.append(f"{path}: file under scenarios/dev/ must be placed directly inside scenarios/dev/")
    elif bucket == "eval":
        if dataset != "eval":
            errors.append(f"{path}: file under scenarios/eval/ must have dataset='eval', got {dataset!r}")
        if len(rel_parts) < 3:
            errors.append(
                f"{path}: file under scenarios/eval/ must be placed inside track_a_single/ or track_b_multi/"
            )
        else:
            subdir = rel_parts[1]
            if subdir == "track_a_single":
                if track != "single_turn":
                    errors.append(
                        f"{path}: file under track_a_single/ must have track='single_turn', got {track!r}"
                    )
            elif subdir == "track_b_multi":
                if track != "multi_turn":
                    errors.append(
                        f"{path}: file under track_b_multi/ must have track='multi_turn', got {track!r}"
                    )
            else:
                errors.append(
                    f"{path}: unexpected subdir {subdir!r} under scenarios/eval/ (expected track_a_single or track_b_multi)"
                )
    elif bucket == "holdout":
        if dataset != "holdout":
            errors.append(f"{path}: file under scenarios/holdout/ must have dataset='holdout', got {dataset!r}")
        if len(rel_parts) != 2:
            errors.append(f"{path}: file under scenarios/holdout/ must be placed directly inside scenarios/holdout/")
    else:
        errors.append(f"{path}: unexpected directory {bucket!r} under scenarios/ (expected dev, eval, or holdout)")


def _validate_execution(execution: Any, ctx: str, errors: list[str]) -> None:
    if not isinstance(execution, dict):
        errors.append(f"{ctx}: must be an object")
        return
    if not _check_keys(execution, REQUIRED_EXECUTION_KEYS, ctx, errors):
        return

    target_roles = _validate_enum_list(
        execution["target_roles"],
        VALID_ROLES,
        f"{ctx}.target_roles",
        errors,
        allow_empty=False,
    )
    bool_fields = (
        "auto_confirm_drafts",
        "auto_confirm_suggestions",
        "invoke_critic_after_confirm",
        "invoke_evaluator_on_complete",
        "invoke_writer_on_complete",
    )
    for field in bool_fields:
        if not isinstance(execution[field], bool):
            errors.append(f"{ctx}.{field}: must be a boolean")

    role_flags = (
        ("invoke_critic_after_confirm", "Critic"),
        ("invoke_evaluator_on_complete", "Evaluator"),
        ("invoke_writer_on_complete", "Writer"),
    )
    role_set = set(target_roles)
    for flag_name, required_role in role_flags:
        if execution.get(flag_name) is True and required_role not in role_set:
            errors.append(
                f"{ctx}.target_roles: {flag_name}=true requires {required_role!r} in target_roles"
            )

    if not _is_non_empty_str(execution["notes"]):
        errors.append(f"{ctx}.notes: must be a non-empty string")


def _validate_turns(turns: Any, track: Any, path: Path, errors: list[str]) -> int:
    if not isinstance(turns, list) or not turns:
        errors.append(f"{path}: 'turns' must be a non-empty list")
        return 0

    if track == "single_turn" and len(turns) != 1:
        errors.append(f"{path}: single_turn scenario must have exactly 1 turn, got {len(turns)}")
    elif track == "multi_turn" and len(turns) < 2:
        errors.append(f"{path}: multi_turn scenario must have at least 2 turns, got {len(turns)}")

    for idx, turn in enumerate(turns, start=1):
        tctx = f"{path}: turns[{idx}]"
        if not isinstance(turn, dict):
            errors.append(f"{tctx}: must be an object")
            continue
        if not _check_keys(turn, REQUIRED_TURN_KEYS, tctx, errors):
            continue
        tnum = turn["turn"]
        if not _is_strict_int(tnum) or tnum != idx:
            errors.append(f"{tctx}.turn: expected integer {idx}, got {tnum!r}")
        if turn["action"] not in VALID_TURN_ACTIONS:
            errors.append(f"{tctx}.action: invalid value {turn['action']!r}")
        elif idx == 1 and turn["action"] != "analyze":
            errors.append(f"{tctx}.action: first turn must have action='analyze', got {turn['action']!r}")
        if not _is_non_empty_str(turn["user_input"]):
            errors.append(f"{tctx}.user_input: must be a non-empty string")
    return len(turns)


def _validate_ground_truth(gt: Any, turn_count: int, path: Path, errors: list[str]) -> None:
    gctx = f"{path}: ground_truth"
    if not isinstance(gt, dict):
        errors.append(f"{gctx}: must be an object")
        return
    if not _check_keys(gt, REQUIRED_GROUND_TRUTH_KEYS, gctx, errors):
        return

    provided = set(
        _validate_enum_list(
            gt["provided_categories"], VALID_CATEGORIES, f"{gctx}.provided_categories", errors
        )
    )
    partial = set(
        _validate_enum_list(
            gt["partial_categories"], VALID_CATEGORIES, f"{gctx}.partial_categories", errors
        )
    )
    missing = set(
        _validate_enum_list(
            gt["missing_categories"], VALID_CATEGORIES, f"{gctx}.missing_categories", errors
        )
    )

    for left_name, left_set, right_name, right_set in (
        ("provided", provided, "partial", partial),
        ("provided", provided, "missing", missing),
        ("partial", partial, "missing", missing),
    ):
        overlap = left_set & right_set
        if overlap:
            errors.append(f"{gctx}: categories in both {left_name} and {right_name}: {sorted(overlap)}")

    union = provided | partial | missing
    if union != VALID_CATEGORIES:
        uncovered = sorted(VALID_CATEGORIES - union)
        if uncovered:
            errors.append(
                f"{gctx}: provided + partial + missing must cover all 10 categories; uncovered={uncovered}"
            )

    issues = gt["expected_issues"]
    if not isinstance(issues, list):
        errors.append(f"{gctx}.expected_issues: must be a list")
    else:
        if len(issues) > MAX_EXPECTED_ISSUES:
            errors.append(
                f"{gctx}.expected_issues: count {len(issues)} exceeds backend cap {MAX_EXPECTED_ISSUES}"
            )
        issue_ids: set[str] = set()
        for idx, issue in enumerate(issues, start=1):
            ictx = f"{gctx}.expected_issues[{idx}]"
            if not isinstance(issue, dict):
                errors.append(f"{ictx}: must be an object")
                continue
            if not _check_keys(issue, REQUIRED_ISSUE_KEYS, ictx, errors):
                continue
            iid = issue["id"]
            if not _is_non_empty_str(iid):
                errors.append(f"{ictx}.id: must be a non-empty string")
            elif iid in issue_ids:
                errors.append(f"{ictx}.id: duplicate id {iid!r}")
            else:
                issue_ids.add(iid)

            itype = issue["type"]
            if itype not in VALID_ISSUE_TYPES:
                errors.append(f"{ictx}.type: invalid value {itype!r}")

            accepted = _validate_enum_list(
                issue["accepted_types"],
                VALID_ISSUE_TYPES,
                f"{ictx}.accepted_types",
                errors,
                allow_empty=False,
            )
            if itype in VALID_ISSUE_TYPES and itype not in accepted:
                errors.append(f"{ictx}.accepted_types: must include primary type {itype!r}")

            _validate_enum_list(
                issue["related_categories"],
                VALID_CATEGORIES,
                f"{ictx}.related_categories",
                errors,
                allow_empty=False,
            )
            if not _is_non_empty_str(issue["description"]):
                errors.append(f"{ictx}.description: must be a non-empty string")

    constraints = gt["confirmed_constraints"]
    if not isinstance(constraints, list):
        errors.append(f"{gctx}.confirmed_constraints: must be a list")
    else:
        cids: set[str] = set()
        for idx, item in enumerate(constraints, start=1):
            cctx = f"{gctx}.confirmed_constraints[{idx}]"
            if not isinstance(item, dict):
                errors.append(f"{cctx}: must be an object")
                continue
            if not _check_keys(item, REQUIRED_CONSTRAINT_KEYS, cctx, errors):
                continue
            cid = item["id"]
            if not _is_non_empty_str(cid):
                errors.append(f"{cctx}.id: must be a non-empty string")
            elif cid in cids:
                errors.append(f"{cctx}.id: duplicate id {cid!r}")
            else:
                cids.add(cid)

            if not _is_non_empty_str(item["text"]):
                errors.append(f"{cctx}.text: must be a non-empty string")

            intro = item["introduced_at_turn"]
            upd = item["updated_at_turn"]
            if not _is_strict_int(intro) or (turn_count > 0 and not (1 <= intro <= turn_count)):
                errors.append(f"{cctx}.introduced_at_turn: invalid turn {intro!r} (turns={turn_count})")
            if upd is not None:
                if not _is_strict_int(upd) or (
                    _is_strict_int(intro) and (upd <= intro or (turn_count > 0 and upd > turn_count))
                ):
                    errors.append(f"{cctx}.updated_at_turn: invalid turn {upd!r} (intro={intro!r}, turns={turn_count})")

    hallucinations = gt["must_not_hallucinate"]
    if not isinstance(hallucinations, list):
        errors.append(f"{gctx}.must_not_hallucinate: must be a list")
    else:
        seen_h: set[str] = set()
        for idx, text in enumerate(hallucinations, start=1):
            if not _is_non_empty_str(text):
                errors.append(f"{gctx}.must_not_hallucinate[{idx}]: must be a non-empty string")
                continue
            if text in seen_h:
                errors.append(f"{gctx}.must_not_hallucinate[{idx}]: duplicate item {text!r}")
            seen_h.add(text)


def validate_scenario(path: Path, seen_ids: dict[str, Path] | None = None) -> list[str]:
    """단일 시나리오 JSON 파일을 검증하고 오류 메시지 목록을 반환한다."""
    errors: list[str] = []
    try:
        raw = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [f"{path}: failed to read UTF-8 file ({exc})"]

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"{path}: invalid JSON ({exc})"]

    if not isinstance(data, dict):
        return [f"{path}: root must be a JSON object"]

    if not _check_keys(data, REQUIRED_TOP_KEYS, str(path), errors):
        return errors

    if data["schema_version"] != SCHEMA_VERSION:
        errors.append(f"{path}: schema_version must be {SCHEMA_VERSION!r}, got {data['schema_version']!r}")

    sid = data["scenario_id"]
    if not _is_non_empty_str(sid):
        errors.append(f"{path}: scenario_id must be a non-empty string")
    else:
        if path.stem != sid:
            errors.append(f"{path}: filename stem {path.stem!r} must match scenario_id {sid!r}")
        if seen_ids is not None:
            if sid in seen_ids:
                errors.append(f"{path}: duplicate scenario_id {sid!r} (already defined in {seen_ids[sid]})")
            else:
                seen_ids[sid] = path

    if data["dataset"] not in VALID_DATASETS:
        errors.append(f"{path}: invalid dataset {data['dataset']!r}")
    if data["track"] not in VALID_TRACKS:
        errors.append(f"{path}: invalid track {data['track']!r}")

    _validate_directory_alignment(path, data["dataset"], data["track"], errors)
    _validate_enum_list(
        data["applicable_versions"],
        VALID_VERSIONS,
        f"{path}: applicable_versions",
        errors,
        allow_empty=False,
    )

    if not _is_non_empty_str(data["title"]):
        errors.append(f"{path}: title must be a non-empty string")
    if not _is_non_empty_str(data["description"]):
        errors.append(f"{path}: description must be a non-empty string")

    _validate_execution(data["execution"], f"{path}: execution", errors)
    turn_count = _validate_turns(data["turns"], data["track"], path, errors)
    _validate_ground_truth(data["ground_truth"], turn_count, path, errors)

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate IDEON scenario JSON files.")
    parser.add_argument(
        "--path",
        type=Path,
        default=None,
        help="Optional directory or scenario JSON file to validate (defaults to scenarios/).",
    )
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    target = args.path if args.path is not None else (root / "scenarios")
    if not target.is_absolute():
        target = (Path.cwd() / target).resolve()

    if not target.exists():
        print(f"ERROR: Target path does not exist: {target}", file=sys.stderr)
        return 1

    if target.is_file():
        scenario_files = [target]
    else:
        scenario_files = sorted(target.rglob("*.json"))

    if not scenario_files:
        print(f"ERROR: No scenario JSON files found under {target}", file=sys.stderr)
        return 1

    seen_ids: dict[str, Path] = {}
    all_errors: list[str] = []
    for path in scenario_files:
        all_errors.extend(validate_scenario(path, seen_ids=seen_ids))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: {len(scenario_files)} scenario(s) validated (schema {SCHEMA_VERSION})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
