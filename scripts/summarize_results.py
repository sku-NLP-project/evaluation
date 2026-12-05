"""IDEON 모델 비교 / 실험 결과 Pandas 집계 및 Markdown 리포트 생성기."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _fmt_mean_sd(series: pd.Series, precision: int = 2) -> str:
    clean = pd.to_numeric(series, errors="coerce").dropna()
    if clean.empty:
        return "N/A"
    mean = clean.mean()
    std = clean.std(ddof=1) if len(clean) > 1 else 0.0
    return f"{mean:.{precision}f} ± {std:.{precision}f}"


def _safe_div(num: float, den: float) -> float | None:
    if den <= 0:
        return None
    return num / den


def _compute_prf(tp: pd.Series, fp: pd.Series, gt: pd.Series) -> dict[str, str]:
    """Macro(분모 0 제외, tp=0은 0.0으로 포함) 및 Micro(전체 합산, FP 포함) P/R/F1을 계산한다."""
    df = pd.DataFrame({"tp": tp, "fp": fp, "gt": gt}).apply(pd.to_numeric, errors="coerce")
    valid_rows = df.dropna(subset=["tp", "fp", "gt"])
    if valid_rows.empty:
        return {
            "macro_recall": "N/A",
            "macro_precision": "N/A",
            "macro_f1": "N/A",
            "micro_recall": "N/A",
            "micro_precision": "N/A",
            "micro_f1": "N/A",
        }

    recalls: list[float] = []
    precisions: list[float] = []
    f1s: list[float] = []
    for _, row in valid_rows.iterrows():
        t = float(row["tp"])
        f = float(row["fp"])
        g = float(row["gt"])
        r = _safe_div(t, g)
        p = _safe_div(t, t + f)
        if r is not None:
            recalls.append(r)
        if p is not None:
            precisions.append(p)
        if g > 0:
            if r is not None and p is not None and (p + r) > 0:
                f1s.append(2 * p * r / (p + r))
            else:
                f1s.append(0.0)

    tot_tp = float(valid_rows["tp"].sum())
    tot_fp = float(valid_rows["fp"].sum())
    tot_gt = float(valid_rows["gt"].sum())

    m_r = _safe_div(tot_tp, tot_gt)
    m_p = _safe_div(tot_tp, tot_tp + tot_fp)
    if tot_gt > 0:
        if m_r is not None and m_p is not None and (m_p + m_r) > 0:
            m_f1: float | None = 2 * m_p * m_r / (m_p + m_r)
        else:
            m_f1 = 0.0
    else:
        m_f1 = None

    def pct(val: float | None) -> str:
        return f"{val * 100:.1f}%" if val is not None else "N/A"

    macro_r = sum(recalls) / len(recalls) if recalls else None
    macro_p = sum(precisions) / len(precisions) if precisions else None
    macro_f1 = sum(f1s) / len(f1s) if f1s else None

    return {
        "macro_recall": pct(macro_r),
        "macro_precision": pct(macro_p),
        "macro_f1": pct(macro_f1),
        "micro_recall": pct(m_r),
        "micro_precision": pct(m_p),
        "micro_f1": pct(m_f1),
    }


def _validate_scoring_rows(scoring_df: pd.DataFrame) -> None:
    """채점 시트 수치의 범위 및 논리 무결성을 검증한다."""
    non_negative_cols = [
        "missing_tp",
        "missing_fp",
        "issue_tp",
        "issue_fp",
        "context_kept",
        "question_score_avg",
        "hallucination_count",
        "total_spec_items",
        "completeness_score",
    ]
    for col in non_negative_cols:
        if col in scoring_df.columns:
            vals = pd.to_numeric(scoring_df[col], errors="coerce").dropna()
            if (vals < 0).any():
                raise ValueError(f"Negative score found in column {col!r}")

    checks = [
        ("missing_tp", "ground_truth_missing_count"),
        ("issue_tp", "ground_truth_issue_count"),
        ("context_kept", "ground_truth_constraint_count"),
        ("hallucination_count", "total_spec_items"),
    ]
    for num_col, cap_col in checks:
        if num_col in scoring_df.columns and cap_col in scoring_df.columns:
            pair = scoring_df[[num_col, cap_col]].apply(pd.to_numeric, errors="coerce").dropna()
            bad = pair[pair[num_col] > pair[cap_col]]
            if not bad.empty:
                raise ValueError(f"{num_col} exceeds {cap_col} in {len(bad)} row(s)")


def _resolve_model_ids(scoring_df: pd.DataFrame, blind_meta: dict[str, Any]) -> pd.Series:
    """item_to_meta 또는 blind_to_model로 model_id를 복호화하고 매핑 누락 시 오류를 발생시킨다."""
    item_to_meta = blind_meta.get("item_to_meta")
    if isinstance(item_to_meta, dict) and item_to_meta:
        mapping = {k: v["model_id"] for k, v in item_to_meta.items()}
    else:
        mapping = blind_meta.get("blind_to_model", {})

    resolved = scoring_df["blind_label"].map(mapping)
    if resolved.isna().any():
        missing_labels = sorted(scoring_df.loc[resolved.isna(), "blind_label"].astype(str).unique())
        raise ValueError(f"Unmapped blind_label(s) in blind_key.json: {missing_labels}")
    return resolved


def _summarize_scored_metrics(scoring_df: pd.DataFrame) -> tuple[list[dict[str, Any]], dict[str, dict[str, int]]]:
    """복호화된 채점 시트에서 모델별 6대 지표와 오류 태그 빈도를 산출한다."""
    _validate_scoring_rows(scoring_df)
    rows: list[dict[str, Any]] = []
    tag_counts: dict[str, dict[str, int]] = {}

    for model_id, group in scoring_df.groupby("model_id", sort=True):
        miss = _compute_prf(group["missing_tp"], group["missing_fp"], group["ground_truth_missing_count"])
        issue = _compute_prf(group["issue_tp"], group["issue_fp"], group["ground_truth_issue_count"])

        ctx_pair = group[["context_kept", "ground_truth_constraint_count"]].apply(
            pd.to_numeric, errors="coerce"
        ).dropna()
        ctx_micro = (
            f"{(ctx_pair['context_kept'].sum() / ctx_pair['ground_truth_constraint_count'].sum()) * 100:.1f}%"
            if not ctx_pair.empty and ctx_pair["ground_truth_constraint_count"].sum() > 0
            else "N/A"
        )

        track_b = group[group["track"] == "multi_turn"]
        tb_pair = track_b[["context_kept", "ground_truth_constraint_count"]].apply(
            pd.to_numeric, errors="coerce"
        ).dropna()
        ctx_track_b = (
            f"{(tb_pair['context_kept'].sum() / tb_pair['ground_truth_constraint_count'].sum()) * 100:.1f}%"
            if not tb_pair.empty and tb_pair["ground_truth_constraint_count"].sum() > 0
            else "N/A"
        )

        q_scores = pd.to_numeric(group["question_score_avg"], errors="coerce").dropna()

        hall_pair = group[["hallucination_count", "total_spec_items"]].apply(
            pd.to_numeric, errors="coerce"
        ).dropna()
        hall_tot = float(hall_pair["hallucination_count"].sum())
        spec_tot = float(hall_pair["total_spec_items"].sum())
        hall_rate = f"{(hall_tot / spec_tot) * 100:.1f}% ({int(hall_tot)}/{int(spec_tot)})" if spec_tot > 0 else "N/A"

        comp_scores = pd.to_numeric(track_b["completeness_score"], errors="coerce").dropna()
        comp_str = f"{_fmt_mean_sd(comp_scores)} (n={len(comp_scores)})" if not comp_scores.empty else "N/A"

        rows.append(
            {
                "model_id": model_id,
                "누락 탐지 Micro (P/R/F1) [Macro F1]": (
                    f"{miss['micro_precision']} / {miss['micro_recall']} / {miss['micro_f1']} [{miss['macro_f1']}]"
                ),
                "모순·리스크 Micro (P/R/F1) [Macro F1]": (
                    f"{issue['micro_precision']} / {issue['micro_recall']} / {issue['micro_f1']} [{issue['macro_f1']}]"
                ),
                "문맥 유지율 (전체 / Track B)": f"{ctx_micro} / {ctx_track_b}",
                "질문 적절성 (3점)": _fmt_mean_sd(q_scores),
                "정보 왜곡률 (낮을수록 우수)": hall_rate,
                "기획 완성도 (Track B, 10점)": comp_str,
            }
        )

        counts: dict[str, int] = {}
        for raw_tags in group["error_tags"].dropna().astype(str):
            for tag in [t.strip() for t in raw_tags.split(",") if t.strip()]:
                counts[tag] = counts.get(tag, 0) + 1
        tag_counts[str(model_id)] = counts

    return rows, tag_counts


def summarize_run(run_dir: Path, scoring_sheet: Path | None = None) -> Path:
    """실행 결과 디렉터리를 집계하여 report.md를 생성한다."""
    summary_path = run_dir / "summary.csv"
    if not summary_path.exists():
        raise FileNotFoundError(f"summary.csv not found in {run_dir}")

    summary_df = pd.read_csv(summary_path, encoding="utf-8-sig")

    raw_logs_path = run_dir / "raw_logs.jsonl"
    raw_df = pd.DataFrame()
    if raw_logs_path.exists():
        raw_lines = [json.loads(line) for line in raw_logs_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if raw_lines:
            raw_df = pd.DataFrame(raw_lines)

    auto_rows: list[dict[str, Any]] = []
    for model_id, grp in summary_df.groupby("model_id", sort=True):
        total_calls = int(grp["call_count"].sum())
        if not raw_df.empty:
            m_raw = raw_df[raw_df["model_id"] == model_id]
            schema_pass_pct = (m_raw["schema_valid"].mean() * 100) if not m_raw.empty else 0.0
            call_lat_mean = m_raw["latency_ms"].mean() / 1000.0 if not m_raw.empty else 0.0
            call_lat_p95 = m_raw["latency_ms"].quantile(0.95) / 1000.0 if not m_raw.empty else 0.0
            lat_summary = f"{call_lat_mean:.2f}초 / {call_lat_p95:.2f}초"
        else:
            weighted_pass = (grp["schema_pass_rate"] * grp["call_count"]).sum()
            schema_pass_pct = (weighted_pass / total_calls * 100) if total_calls else 0.0
            lat_summary = "N/A"

        auto_rows.append(
            {
                "model_id": model_id,
                "runs (calls)": f"{len(grp)} ({total_calls})",
                "스키마 통과율": f"{schema_pass_pct:.1f}%",
                "호출당 응답시간 (평균 / p95)": lat_summary,
                "시나리오 누적 ms (Mean ± SD)": _fmt_mean_sd(grp["total_latency_ms"], 1),
                "총 비용 (USD)": f"${grp['total_cost_usd'].sum():.4f}",
                "오류 건수": int(grp["error_count"].sum()),
            }
        )

    scenario_rows: list[dict[str, Any]] = []
    for (scenario_id, model_id), sgrp in summary_df.groupby(["scenario_id", "model_id"], sort=True):
        scenario_rows.append(
            {
                "scenario_id": scenario_id,
                "model_id": model_id,
                "호출/회": int(sgrp["call_count"].iloc[0]),
                "누적 ms (Mean ± SD)": _fmt_mean_sd(sgrp["total_latency_ms"], 1),
                "입력 토큰 (Mean)": f"{sgrp['total_prompt_tokens'].mean():.0f}",
                "출력 토큰 (Mean)": f"{sgrp['total_completion_tokens'].mean():.0f}",
                "추론 토큰 (Mean)": f"{sgrp['total_reasoning_tokens'].mean():.0f}",
                "합산 비용 (USD)": f"${sgrp['total_cost_usd'].sum():.4f}",
            }
        )

    auto_df = pd.DataFrame(auto_rows)
    scenario_df = pd.DataFrame(scenario_rows)
    lines = [
        f"# 📊 모델 비교 실험 집계 리포트 (`{run_dir.name}`)",
        "",
        "## 1. 자동 측정 지표 (시스템 · 비용 · 스키마)",
        "",
        _df_to_markdown(auto_df),
        "",
        "### 1-1. 시나리오별 세부 비교",
        "",
        _df_to_markdown(scenario_df),
        "",
    ]

    sheet_path = scoring_sheet or (run_dir / "blind_scoring_sheet.csv")
    blind_key_path = run_dir / "blind_key.json"
    if sheet_path.exists() and blind_key_path.exists():
        blind_meta = json.loads(blind_key_path.read_text(encoding="utf-8"))
        scoring_df = pd.read_csv(sheet_path, encoding="utf-8-sig")
        scoring_df["model_id"] = _resolve_model_ids(scoring_df, blind_meta)

        score_cols = [
            "missing_tp",
            "missing_fp",
            "issue_tp",
            "issue_fp",
            "context_kept",
            "question_score_avg",
            "hallucination_count",
            "completeness_score",
        ]
        has_scores = any(
            pd.to_numeric(scoring_df[c], errors="coerce").notna().any()
            for c in score_cols
            if c in scoring_df
        )
        if has_scores:
            scored_rows, tag_counts = _summarize_scored_metrics(scoring_df)
            scored_df = pd.DataFrame(scored_rows)
            lines.extend(
                [
                    "## 2. 블라인드 채점 6대 핵심 지표",
                    "",
                    _df_to_markdown(scored_df),
                    "",
                    "## 3. 오류 유형 태그 빈도",
                    "",
                ]
            )
            for model_id, counts in tag_counts.items():
                lines.append(f"- **{model_id}**: {counts if counts else '없음'}")
            lines.append("")
        else:
            lines.extend(
                [
                    "## 2. 블라인드 채점 6대 핵심 지표",
                    "",
                    f"- `{sheet_path.name}` 에 아직 수동 채점 값이 입력되지 않았습니다. 채점 입력 후 `summarize_results.py`를 다시 실행하면 6대 지표 비교표가 자동 생성됩니다.",
                    "",
                ]
            )

    report_path = run_dir / "report.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


def _df_to_markdown(df: pd.DataFrame) -> str:
    """tabulate 패키지 없이도 깔끔한 GitHub Markdown 표를 생성한다."""
    if df.empty:
        return "_데이터 없음_"
    headers = [str(col) for col in df.columns]
    rows = [[str(val) for val in row] for row in df.itertuples(index=False, name=None)]
    header_line = "| " + " | ".join(headers) + " |"
    sep_line = "| " + " | ".join("---" for _ in headers) + " |"
    body_lines = ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join([header_line, sep_line, *body_lines])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize IDEON model comparison results.")
    parser.add_argument("--run-dir", type=Path, required=True, help="Directory containing summary.csv")
    parser.add_argument("--scoring-sheet", type=Path, default=None, help="Optional scored CSV path.")
    args = parser.parse_args(argv)

    run_dir = args.run_dir if args.run_dir.is_absolute() else (PROJECT_ROOT / args.run_dir).resolve()
    scoring_sheet = None
    if args.scoring_sheet is not None:
        scoring_sheet = (
            args.scoring_sheet if args.scoring_sheet.is_absolute() else (PROJECT_ROOT / args.scoring_sheet).resolve()
        )

    report_path = summarize_run(run_dir, scoring_sheet=scoring_sheet)
    print(f"OK: Report written to {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
