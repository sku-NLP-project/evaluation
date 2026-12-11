#!/usr/bin/env python3
"""Unblind and summarize IDEON eval benchmark results (Track A V1~V4, Track B V3 vs V4).

Reads `blind_scoring_sheet.csv`, `blind_key.json`, `summary.csv`, `raw_logs.jsonl`,
validates scoring constraints, computes Track A & Track B core/auxiliary metrics,
writes `report.md` inside `--run-dir`, and generates 4 Matplotlib charts in `--charts-dir`.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ERROR_TAGS_ORDER = [
    "MISSING_FAIL",
    "CONTRADICTION_FAIL",
    "CONTEXT_DROP",
    "HALLUCINATION",
    "DUPLICATE_Q",
    "SCHEMA_FAIL",
]
TRACK_A_VERSIONS = ["v1", "v2", "v3", "v4"]
TRACK_B_VERSIONS = ["v3", "v4"]


def _configure_matplotlib() -> None:
    """Configure Korean font and clean grid/axes defaults for Windows/Linux."""
    from matplotlib import font_manager

    available = {f.name for f in font_manager.fontManager.ttflist}
    for fam in ("Malgun Gothic", "AppleGothic", "NanumGothic", "DejaVu Sans"):
        if fam in available:
            plt.rcParams["font.family"] = fam
            break
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["figure.dpi"] = 160


def _safe_div(num: float, den: float) -> float | None:
    if den == 0 or pd.isna(den) or pd.isna(num):
        return None
    return float(num) / float(den)


def _fmt_pct(val: float | None, decimals: int = 1) -> str:
    if val is None or pd.isna(val):
        return "-"
    return f"{val * 100:.{decimals}f}%"


def _fmt_num(val: float | None, decimals: int = 3) -> str:
    if val is None or pd.isna(val):
        return "-"
    return f"{val:.{decimals}f}"


def _fmt_mean_sd(series: pd.Series, precision: int = 2, pct: bool = False) -> str:
    s = pd.to_numeric(series, errors="coerce").dropna()
    if len(s) == 0:
        return "-"
    mean = float(s.mean())
    sd = float(s.std(ddof=1)) if len(s) > 1 else 0.0
    if pct:
        return f"{mean * 100:.1f}% ± {sd * 100:.1f}%"
    return f"{mean:.{precision}f} ± {sd:.{precision}f}"


def _compute_prf(df: pd.DataFrame, tp_col: str, fp_col: str, gt_col: str) -> dict[str, Any]:
    """Compute Micro and Macro Precision/Recall/F1 matching metrics_rubric.md.

    Rows with NaN in tp/fp/gt are excluded (e.g., eval_a_01 where critic is skipped).
    Rows with gt == 0 (e.g., normal scenarios eval_a_05, eval_b_03) ARE included in
    Micro FP/Precision/F1 denominators, while Macro Recall/F1 averages over gt > 0 rows
    and Macro Precision averages over rows with (tp + fp > 0 or gt > 0).
    """
    sub = df[[tp_col, fp_col, gt_col]].copy()
    for col in (tp_col, fp_col, gt_col):
        sub[col] = pd.to_numeric(sub[col], errors="coerce")
    sub = sub.dropna()
    if sub.empty:
        return {
            "n_rows": 0,
            "tp_sum": 0,
            "fp_sum": 0,
            "gt_sum": 0,
            "micro_p": None,
            "micro_r": None,
            "micro_f1": None,
            "macro_p": None,
            "macro_r": None,
            "macro_f1": None,
        }

    tp_sum = float(sub[tp_col].sum())
    fp_sum = float(sub[fp_col].sum())
    gt_sum = float(sub[gt_col].sum())

    micro_p = _safe_div(tp_sum, tp_sum + fp_sum)
    micro_r = _safe_div(tp_sum, gt_sum)
    if micro_p is not None and micro_r is not None and (micro_p + micro_r) > 0:
        micro_f1 = 2 * micro_p * micro_r / (micro_p + micro_r)
    else:
        micro_f1 = 0.0 if (gt_sum > 0 or fp_sum > 0) else None

    p_list: list[float] = []
    r_list: list[float] = []
    f1_list: list[float] = []
    for _, row in sub.iterrows():
        tp = float(row[tp_col])
        fp = float(row[fp_col])
        gt = float(row[gt_col])
        if gt == 0 and (tp + fp) == 0:
            p_list.append(1.0)
            continue
        p = tp / (tp + fp) if (tp + fp) > 0 else (1.0 if gt == 0 else 0.0)
        p_list.append(p)
        if gt > 0:
            r = tp / gt
            r_list.append(r)
            f1_list.append((2 * p * r / (p + r)) if (p + r) > 0 else 0.0)

    return {
        "n_rows": int(len(sub)),
        "tp_sum": int(round(tp_sum)),
        "fp_sum": int(round(fp_sum)),
        "gt_sum": int(round(gt_sum)),
        "micro_p": micro_p,
        "micro_r": micro_r,
        "micro_f1": micro_f1,
        "macro_p": float(np.mean(p_list)) if p_list else None,
        "macro_r": float(np.mean(r_list)) if r_list else None,
        "macro_f1": float(np.mean(f1_list)) if f1_list else None,
    }


def _parse_tags(raw: Any) -> list[str]:
    if raw is None or (isinstance(raw, float) and math.isnan(raw)):
        return []
    text = str(raw).strip()
    if not text or text.lower() in {"none", "nan", "-"}:
        return []
    tokens = [tok.strip().upper() for tok in re.split(r"[;,|\s]+", text) if tok.strip()]
    return tokens


def validate_scoring_sheet(df: pd.DataFrame, blind_to_version: dict[str, str]) -> list[str]:
    """Validate blind scoring sheet completeness and numeric bounds."""
    errors: list[str] = []
    if len(df) != len(blind_to_version):
        errors.append(f"Row count mismatch: CSV={len(df)}, blind_key={len(blind_to_version)}")

    missing_labels = set(blind_to_version.keys()) - set(df["blind_label"].astype(str))
    if missing_labels:
        errors.append(f"Missing blind_labels in CSV: {sorted(missing_labels)[:5]}")

    gt_miss = pd.to_numeric(df["gt_missing_count"], errors="coerce")
    miss_tp = pd.to_numeric(df["missing_tp"], errors="coerce")
    bad_miss = df[(gt_miss > 0) & miss_tp.isna()]["blind_label"].tolist()
    if bad_miss:
        errors.append(f"Null values in missing_tp where gt_missing_count > 0: {bad_miss[:5]}")

    required_non_null = [
        "missing_fp",
        "context_kept",
        "question_score_avg",
        "hallucination_count",
        "total_spec_items",
    ]
    for col in required_non_null:
        null_rows = df[df[col].isna()]["blind_label"].tolist()
        if null_rows:
            errors.append(f"Null values in {col}: {null_rows[:5]}")

    numeric_nonneg = [
        "missing_tp",
        "missing_fp",
        "issue_tp",
        "issue_fp",
        "contradiction_tp",
        "contradiction_fp",
        "risk_tp",
        "risk_fp",
        "context_kept",
        "duplicate_q_count",
        "valid_q_turns",
        "hallucination_count",
        "total_spec_items",
        "input_fidelity_score",
        "partial_accuracy_score",
        "completeness_score",
    ]
    for col in numeric_nonneg:
        vals = pd.to_numeric(df[col], errors="coerce")
        bad = df[vals < 0]["blind_label"].tolist()
        if bad:
            errors.append(f"Negative values in {col}: {bad[:5]}")

    # Upper-bound assertions
    bound_pairs = [
        ("missing_tp", "gt_missing_count"),
        ("issue_tp", "gt_issue_count"),
        ("contradiction_tp", "gt_contradiction_count"),
        ("risk_tp", "gt_risk_count"),
        ("context_kept", "gt_constraint_count"),
        ("hallucination_count", "total_spec_items"),
    ]
    for pred_col, gt_col in bound_pairs:
        pred = pd.to_numeric(df[pred_col], errors="coerce")
        gt = pd.to_numeric(df[gt_col], errors="coerce")
        mask = pred.notna() & gt.notna() & (pred > gt)
        if mask.any():
            bad = df.loc[mask, ["blind_label", pred_col, gt_col]].to_dict("records")
            errors.append(f"{pred_col} > {gt_col}: {bad[:3]}")

    # Question score range [0, 3]
    q_vals = pd.to_numeric(df["question_score_avg"], errors="coerce")
    if ((q_vals < 0) | (q_vals > 3)).any():
        errors.append("question_score_avg out of [0, 3]")

    # Track B completeness range [0, 10]
    tb = df[df["track"] == "multi_turn"]
    comp = pd.to_numeric(tb["completeness_score"], errors="coerce")
    if comp.isna().any():
        errors.append("Track B has null completeness_score")
    if ((comp < 0) | (comp > 10)).any():
        errors.append("completeness_score out of [0, 10]")

    return errors


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def _extract_output_counts(rec: dict[str, Any]) -> tuple[int, int]:
    """Return (n_issues, n_missing) emitted in a raw_log record's parsed JSON response."""
    raw = rec.get("raw_response") or ""
    try:
        data = json.loads(raw)
        issues = data.get("issues")
        missing = data.get("missing_categories")
        n_issues = len(issues) if isinstance(issues, list) else 0
        n_missing = len(missing) if isinstance(missing, list) else 0
        return n_issues, n_missing
    except Exception:
        return 0, 0


def _compute_version_metrics(
    df_track: pd.DataFrame,
    logs_track: list[dict[str, Any]],
    versions: list[str],
    track_name: str,
) -> dict[str, dict[str, Any]]:
    """Aggregate all scoring + log metrics per version for a track."""
    results: dict[str, dict[str, Any]] = {}
    for ver in versions:
        sub = df_track[df_track["prompt_version"] == ver].copy()
        v_logs = [r for r in logs_track if r.get("prompt_version") == ver]

        missing_prf = _compute_prf(sub, "missing_tp", "missing_fp", "gt_missing_count")
        issue_prf = _compute_prf(sub, "issue_tp", "issue_fp", "gt_issue_count")
        contra_prf = _compute_prf(sub, "contradiction_tp", "contradiction_fp", "gt_contradiction_count")
        risk_prf = _compute_prf(sub, "risk_tp", "risk_fp", "gt_risk_count")

        # Context retention
        ctx_rows = sub[pd.to_numeric(sub["gt_constraint_count"], errors="coerce") > 0].copy()
        ctx_kept_sum = float(pd.to_numeric(ctx_rows["context_kept"], errors="coerce").sum())
        ctx_gt_sum = float(pd.to_numeric(ctx_rows["gt_constraint_count"], errors="coerce").sum())
        ctx_micro = _safe_div(ctx_kept_sum, ctx_gt_sum)
        ctx_ratios = (
            pd.to_numeric(ctx_rows["context_kept"], errors="coerce")
            / pd.to_numeric(ctx_rows["gt_constraint_count"], errors="coerce")
        )

        # Hallucination rate
        hal_sum = float(pd.to_numeric(sub["hallucination_count"], errors="coerce").sum())
        spec_sum = float(pd.to_numeric(sub["total_spec_items"], errors="coerce").sum())
        hal_rate = _safe_div(hal_sum, spec_sum)

        # Duplicate question rate
        dup_sum = float(pd.to_numeric(sub["duplicate_q_count"], errors="coerce").fillna(0).sum())
        valid_q_sum = float(pd.to_numeric(sub["valid_q_turns"], errors="coerce").fillna(0).sum())
        dup_rate = _safe_div(dup_sum, valid_q_sum)

        # Normal scenario false positive issues
        normal_scen = "eval_a_05_well_structured_clean" if track_name == "single_turn" else "eval_b_03_full_10_sections"
        normal_sub = sub[sub["scenario_id"] == normal_scen]
        normal_issue_fp = int(pd.to_numeric(normal_sub["issue_fp"], errors="coerce").fillna(0).sum())

        # Log stats
        latencies = [float(r.get("latency_ms", 0) or 0) for r in v_logs]
        p_tokens = sum(int(r.get("prompt_tokens", 0) or 0) for r in v_logs)
        c_tokens = sum(int(r.get("completion_tokens", 0) or 0) for r in v_logs)
        r_tokens = sum(int(r.get("reasoning_tokens", 0) or 0) for r in v_logs)
        cost_usd = sum(float(r.get("estimated_cost_usd", 0.0) or 0.0) for r in v_logs)
        schema_pass = sum(1 for r in v_logs if r.get("schema_valid")) / len(v_logs) if v_logs else 0.0
        rule_viol_calls = sum(1 for r in v_logs if (r.get("rule_errors") or []))
        rule_viol_items = sum(len(r.get("rule_errors") or []) for r in v_logs)
        err_calls = sum(1 for r in v_logs if r.get("error_type"))

        # Error tags
        tag_counts = {tag: 0 for tag in ERROR_TAGS_ORDER}
        for raw_tags in sub["error_tags"]:
            for tag in _parse_tags(raw_tags):
                if tag in tag_counts:
                    tag_counts[tag] += 1

        results[ver] = {
            "n_runs": int(len(sub)),
            "n_calls": int(len(v_logs)),
            "missing": missing_prf,
            "issue": issue_prf,
            "contradiction": contra_prf,
            "risk": risk_prf,
            "ctx_micro": ctx_micro,
            "ctx_kept_sum": int(round(ctx_kept_sum)),
            "ctx_gt_sum": int(round(ctx_gt_sum)),
            "ctx_mean_sd": _fmt_mean_sd(ctx_ratios, pct=True),
            "q_score_mean": float(pd.to_numeric(sub["question_score_avg"], errors="coerce").mean()),
            "q_score_mean_sd": _fmt_mean_sd(sub["question_score_avg"], precision=2),
            "dup_rate": dup_rate,
            "dup_sum": int(round(dup_sum)),
            "valid_q_sum": int(round(valid_q_sum)),
            "hal_rate": hal_rate,
            "hal_sum": int(round(hal_sum)),
            "spec_sum": int(round(spec_sum)),
            "input_fidelity_mean": float(pd.to_numeric(sub["input_fidelity_score"], errors="coerce").mean()),
            "input_fidelity_mean_sd": _fmt_mean_sd(sub["input_fidelity_score"], precision=2),
            "partial_acc_mean": float(pd.to_numeric(sub["partial_accuracy_score"], errors="coerce").mean()),
            "partial_acc_mean_sd": _fmt_mean_sd(sub["partial_accuracy_score"], precision=2),
            "completeness_mean": float(pd.to_numeric(sub["completeness_score"], errors="coerce").mean()),
            "completeness_mean_sd": _fmt_mean_sd(sub["completeness_score"], precision=2),
            "normal_issue_fp": normal_issue_fp,
            "schema_pass_rate": schema_pass,
            "rule_viol_calls": rule_viol_calls,
            "rule_viol_items": rule_viol_items,
            "err_calls": err_calls,
            "call_lat_mean_ms": float(np.mean(latencies)) if latencies else 0.0,
            "call_lat_p95_ms": float(np.percentile(latencies, 95)) if latencies else 0.0,
            "run_lat_mean_sd_ms": _fmt_mean_sd(sub["total_latency_ms"], precision=0),
            "prompt_tokens": p_tokens,
            "completion_tokens": c_tokens,
            "reasoning_tokens": r_tokens,
            "cost_usd": cost_usd,
            "tag_counts": tag_counts,
        }
    return results


def _make_charts(
    charts_dir: Path,
    track_a_metrics: dict[str, dict[str, Any]],
    track_b_metrics: dict[str, dict[str, Any]],
    all_df: pd.DataFrame,
) -> list[Path]:
    """Generate 4 publication-ready Matplotlib charts and return their file paths."""
    _configure_matplotlib()
    charts_dir.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    # Chart 1: Track A V1~V4 Core Quality Metrics
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    vers_a = TRACK_A_VERSIONS
    labels_a = [v.upper() for v in vers_a]
    x = np.arange(len(vers_a))
    width = 0.19

    missing_f1 = [(track_a_metrics[v]["missing"]["micro_f1"] or 0.0) * 100 for v in vers_a]
    issue_f1 = [(track_a_metrics[v]["issue"]["micro_f1"] or 0.0) * 100 for v in vers_a]
    contra_f1 = [(track_a_metrics[v]["contradiction"]["micro_f1"] or 0.0) * 100 for v in vers_a]
    risk_f1 = [(track_a_metrics[v]["risk"]["micro_f1"] or 0.0) * 100 for v in vers_a]

    series = [
        ("누락 항목 F1 (Micro)", missing_f1, "#2563EB"),
        ("이슈 탐지 F1 (Micro)", issue_f1, "#0D9488"),
        ("모순 탐지 F1 (Micro)", contra_f1, "#D97706"),
        ("리스크 탐지 F1 (Micro)", risk_f1, "#7C3AED"),
    ]
    for idx, (label, vals, color) in enumerate(series):
        offset = (idx - 1.5) * width
        bars = ax.bar(x + offset, vals, width, label=label, color=color, alpha=0.92)
        for bar, val in zip(bars, vals):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                val + 1.2,
                f"{val:.1f}%",
                ha="center",
                va="bottom",
                fontsize=7.5,
            )

    ax.set_xticks(x)
    ax.set_xticklabels(labels_a, fontsize=10, fontweight="bold")
    ax.set_ylim(0, 114)
    ax.set_ylabel("점수 (%)", fontsize=10)
    ax.set_title("Track A (단일 턴) 버전별 핵심 탐지 성능 비교 (V1 ~ V4)", fontsize=12, fontweight="bold", pad=32)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=4, frameon=True, fontsize=8.5)
    fig.tight_layout()
    p1 = charts_dir / "track_a_v1_v4_metrics.png"
    fig.savefig(p1)
    plt.close(fig)
    generated.append(p1)

    # Chart 2: Track B V3 vs V4 Comparison
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    metric_names = [
        "맥락 유지율\n(Context Retention)",
        "이슈 탐지 F1\n(T6 Micro)",
        "질문 적절성\n(만점 3.0 대비 %)",
        "기획서 완성도\n(만점 10 대비 %)",
        "비환각률\n(1 - Hallucination)",
        "질문 비중복률\n(1 - Dup Q)",
    ]
    x_b = np.arange(len(metric_names))
    w_b = 0.34

    def _tb_vals(v: str) -> list[float]:
        m = track_b_metrics[v]
        return [
            (m["ctx_micro"] or 0.0) * 100,
            (m["issue"]["micro_f1"] or 0.0) * 100,
            (m["q_score_mean"] / 3.0) * 100,
            (m["completeness_mean"] / 10.0) * 100,
            (1.0 - (m["hal_rate"] or 0.0)) * 100,
            (1.0 - (m["dup_rate"] or 0.0)) * 100,
        ]

    v3_vals = _tb_vals("v3")
    v4_vals = _tb_vals("v4")
    b3 = ax.bar(x_b - w_b / 2, v3_vals, w_b, label="V3 (Single + Checklist + Guardrails)", color="#64748B")
    b4 = ax.bar(x_b + w_b / 2, v4_vals, w_b, label="V4 (5-Role Multi-Agent Pipeline)", color="#2563EB")
    for bars in (b3, b4):
        for bar in bars:
            val = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                val + 1.2,
                f"{val:.1f}%",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    ax.set_xticks(x_b)
    ax.set_xticklabels(metric_names, fontsize=9)
    ax.set_ylim(0, 114)
    ax.set_ylabel("백분율 (%)", fontsize=10)
    ax.set_title("Track B (멀티 턴) V3 vs V4 정량 비교", fontsize=12, fontweight="bold", pad=32)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, fontsize=9)
    fig.tight_layout()
    p2 = charts_dir / "track_b_v3_v4_metrics.png"
    fig.savefig(p2)
    plt.close(fig)
    generated.append(p2)

    # Chart 3: Error Tag Distribution across V1~V4 (All 78 runs)
    fig, ax = plt.subplots(figsize=(9.5, 5.0))
    vers_all = ["v1", "v2", "v3", "v4"]
    tag_colors = {
        "MISSING_FAIL": "#EF4444",
        "CONTRADICTION_FAIL": "#F59E0B",
        "CONTEXT_DROP": "#3B82F6",
        "HALLUCINATION": "#8B5CF6",
        "DUPLICATE_Q": "#10B981",
        "SCHEMA_FAIL": "#6B7280",
    }
    tag_matrix = {tag: [] for tag in ERROR_TAGS_ORDER}
    for ver in vers_all:
        sub_v = all_df[all_df["prompt_version"] == ver]
        counts = {t: 0 for t in ERROR_TAGS_ORDER}
        for raw in sub_v["error_tags"]:
            for t in _parse_tags(raw):
                if t in counts:
                    counts[t] += 1
        for t in ERROR_TAGS_ORDER:
            tag_matrix[t].append(counts[t])

    x_e = np.arange(len(vers_all))
    w_e = 0.13
    for idx, tag in enumerate(ERROR_TAGS_ORDER):
        offset = (idx - (len(ERROR_TAGS_ORDER) - 1) / 2) * w_e
        vals = tag_matrix[tag]
        bars = ax.bar(x_e + offset, vals, w_e, label=tag, color=tag_colors[tag])
        for bar, val in zip(bars, vals):
            if val > 0:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    val + 0.15,
                    str(val),
                    ha="center",
                    va="bottom",
                    fontsize=7.5,
                )

    x_labels = []
    for ver in vers_all:
        n_runs = int((all_df["prompt_version"] == ver).sum())
        x_labels.append(f"{ver.upper()}\n(n={n_runs} runs)")
    ax.set_xticks(x_e)
    ax.set_xticklabels(x_labels, fontsize=9.5, fontweight="bold")
    max_tag = max((max(v) for v in tag_matrix.values()), default=1)
    ax.set_ylim(0, max(max_tag + 2.5, 5))
    ax.set_ylabel("오류 발생 건수 (Runs)", fontsize=10)
    ax.set_title("버전별 오류 태그 발생 분포 (Track A + Track B 전체)", fontsize=12, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper right", ncol=2, frameon=True, fontsize=8.5)
    fig.tight_layout()
    p3 = charts_dir / "error_tags_by_version.png"
    fig.savefig(p3)
    plt.close(fig)
    generated.append(p3)

    # Chart 4: Latency & Cost by Version (Track A & Track B separated)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.8))
    groups = [
        ("A: V1", track_a_metrics["v1"]),
        ("A: V2", track_a_metrics["v2"]),
        ("A: V3", track_a_metrics["v3"]),
        ("A: V4", track_a_metrics["v4"]),
        ("B: V3", track_b_metrics["v3"]),
        ("B: V4", track_b_metrics["v4"]),
    ]
    g_labels = [g[0] for g in groups]
    mean_lats = [g[1]["call_lat_mean_ms"] / 1000.0 for g in groups]
    p95_lats = [g[1]["call_lat_p95_ms"] / 1000.0 for g in groups]
    xg = np.arange(len(groups))
    wg = 0.35
    b_m = ax1.bar(xg - wg / 2, mean_lats, wg, label="Call Mean (s)", color="#0EA5E9")
    b_p = ax1.bar(xg + wg / 2, p95_lats, wg, label="Call p95 (s)", color="#1D4ED8")
    for bars in (b_m, b_p):
        for bar in bars:
            val = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.15, f"{val:.1f}s", ha="center", va="bottom", fontsize=7.5)
    ax1.set_xticks(xg)
    ax1.set_xticklabels(g_labels, fontsize=9)
    ax1.set_ylabel("호출당 지연 시간 (초)", fontsize=9.5)
    ax1.set_title("트랙·버전별 호출 지연 (Mean vs p95)", fontsize=11, fontweight="bold")
    ax1.set_ylim(0, max(p95_lats) * 1.2 + 1)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(fontsize=8.5)

    costs_cents = [g[1]["cost_usd"] * 100.0 for g in groups]
    per_run_cents = [(g[1]["cost_usd"] / max(g[1]["n_runs"], 1)) * 100.0 for g in groups]
    bc = ax2.bar(xg - wg / 2, costs_cents, wg, label="총 비용 (¢, USD×100)", color="#10B981")
    br = ax2.bar(xg + wg / 2, per_run_cents, wg, label="Run당 비용 (¢)", color="#047857")
    for bars in (bc, br):
        for bar in bars:
            val = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.08, f"{val:.2f}¢", ha="center", va="bottom", fontsize=7.5)
    ax2.set_xticks(xg)
    ax2.set_xticklabels(g_labels, fontsize=9)
    ax2.set_ylabel("비용 (US Cents, 1¢ = 0.01 USD)", fontsize=9.5)
    ax2.set_title("트랙·버전별 LLM API 비용 (총합 & Run당)", fontsize=11, fontweight="bold")
    ax2.set_ylim(0, max(costs_cents) * 1.25 + 0.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(fontsize=8.5)

    fig.tight_layout()
    p4 = charts_dir / "latency_cost_by_version.png"
    fig.savefig(p4)
    plt.close(fig)
    generated.append(p4)

    return generated


def _build_markdown_report(
    run_dir: Path,
    run_config: dict[str, Any],
    blind_key: dict[str, Any],
    df: pd.DataFrame,
    raw_logs: list[dict[str, Any]],
    track_a_metrics: dict[str, dict[str, Any]],
    track_b_metrics: dict[str, dict[str, Any]],
    charts: list[Path],
) -> str:
    lines: list[str] = []
    lines.append(f"# IDEON Eval Benchmark Unblinded Report (`{run_dir.name}`)")
    lines.append("")
    lines.append("## 1. Run Overview")
    lines.append(f"- Model: `{blind_key.get('model_id')}` (reasoning_effort=`{blind_key.get('reasoning_effort')}`)")
    lines.append(f"- Prompt source: `{run_config.get('prompts_dir', 'N/A')}`")
    lines.append(f"- Scenarios source: `{run_config.get('scenarios_dir', 'N/A')}`")
    lines.append(f"- Total runs: `{len(df)}` / Total LLM calls: `{len(raw_logs)}`")
    lines.append(f"- Total cost: `\\${blind_key.get('cumulative_cost_usd', 0.0):.6f}` (budget_stopped=`{blind_key.get('budget_stopped')}`)")
    lines.append("")

    # Track A table
    lines.append("## 2. Track A (`single_turn`: V1 ~ V4, 5 scenarios × 3 repeats = 15 runs/version)")
    lines.append("")
    lines.append(
        "| Metric | V1 | V2 | V3 | V4 |"
    )
    lines.append("| --- | :---: | :---: | :---: | :---: |")

    def row_a(name: str, getter) -> str:
        vals = [getter(track_a_metrics[v]) for v in TRACK_A_VERSIONS]
        return f"| {name} | " + " | ".join(vals) + " |"

    lines.append(row_a("Runs / Calls", lambda m: f"{m['n_runs']} / {m['n_calls']}"))
    lines.append(row_a("Missing Micro P / R / F1", lambda m: f"{_fmt_pct(m['missing']['micro_p'])} / {_fmt_pct(m['missing']['micro_r'])} / **{_fmt_pct(m['missing']['micro_f1'])}**"))
    lines.append(row_a("Missing Macro P / R / F1", lambda m: f"{_fmt_pct(m['missing']['macro_p'])} / {_fmt_pct(m['missing']['macro_r'])} / {_fmt_pct(m['missing']['macro_f1'])}"))
    lines.append(row_a("Missing TP / FP / GT", lambda m: f"{m['missing']['tp_sum']} / {m['missing']['fp_sum']} / {m['missing']['gt_sum']}"))
    lines.append(row_a("Issue Total Micro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['micro_p'])} / {_fmt_pct(m['issue']['micro_r'])} / **{_fmt_pct(m['issue']['micro_f1'])}**"))
    lines.append(row_a("Issue Total Macro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['macro_p'])} / {_fmt_pct(m['issue']['macro_r'])} / {_fmt_pct(m['issue']['macro_f1'])}"))
    lines.append(row_a("Issue TP / FP / GT", lambda m: f"{m['issue']['tp_sum']} / {m['issue']['fp_sum']} / {m['issue']['gt_sum']}"))
    lines.append(row_a("Contradiction Micro P / R / F1", lambda m: f"{_fmt_pct(m['contradiction']['micro_p'])} / {_fmt_pct(m['contradiction']['micro_r'])} / **{_fmt_pct(m['contradiction']['micro_f1'])}**"))
    lines.append(row_a("Risk Micro P / R / F1", lambda m: f"{_fmt_pct(m['risk']['micro_p'])} / {_fmt_pct(m['risk']['micro_r'])} / **{_fmt_pct(m['risk']['micro_f1'])}**"))
    lines.append(row_a("Normal Scenario (`eval_a_05`) Issue FP", lambda m: str(m["normal_issue_fp"])))
    lines.append(row_a("Context Retention (Micro)", lambda m: f"**{_fmt_pct(m['ctx_micro'])}** ({m['ctx_kept_sum']}/{m['ctx_gt_sum']})"))
    lines.append(row_a("Context Retention (Mean±SD)", lambda m: m["ctx_mean_sd"]))
    lines.append(row_a("Question Appropriateness (0~3)", lambda m: m["q_score_mean_sd"]))
    lines.append(row_a("Hallucination Rate", lambda m: f"{_fmt_pct(m['hal_rate'])} ({m['hal_sum']}/{m['spec_sum']})"))
    lines.append(row_a("Input Reflection Fidelity (0~1)", lambda m: m["input_fidelity_mean_sd"]))
    lines.append(row_a("Partial Extraction Accuracy (0~1)", lambda m: m["partial_acc_mean_sd"]))
    lines.append(row_a("Schema Pass Rate", lambda m: _fmt_pct(m["schema_pass_rate"])))
    lines.append(row_a("Rule Violation (calls / items)", lambda m: f"{m['rule_viol_calls']} / {m['rule_viol_items']}"))
    lines.append(row_a("Call Latency Mean / p95 (ms)", lambda m: f"{m['call_lat_mean_ms']:.0f} / {m['call_lat_p95_ms']:.0f}"))
    lines.append(row_a("Run Total Latency Mean±SD (ms)", lambda m: m["run_lat_mean_sd_ms"]))
    lines.append(row_a("Tokens (Prompt / Comp / Reas)", lambda m: f"{m['prompt_tokens']:,} / {m['completion_tokens']:,} / {m['reasoning_tokens']:,}"))
    lines.append(row_a("Total Cost (USD)", lambda m: f"\\${m['cost_usd']:.6f}"))
    lines.append("")

    # Auxiliary: eval_a_01 unprompted issues
    lines.append("### 2.1 Auxiliary: `eval_a_01_sparse_idea` Unprompted Issues (when Critic is OFF)")
    lines.append("")
    lines.append("| Version | Runs Emitting Issues | Total Issues Emitted | Blind Labels |")
    lines.append("| --- | :---: | :---: | --- |")
    a01_logs = [r for r in raw_logs if r.get("scenario_id") == "eval_a_01_sparse_idea"]
    a01_df = df[df["scenario_id"] == "eval_a_01_sparse_idea"]
    for ver in TRACK_A_VERSIONS:
        ver_logs = [r for r in a01_logs if r.get("prompt_version") == ver]
        emitted_runs = 0
        total_iss = 0
        labels: list[str] = []
        for r in ver_logs:
            n_iss, _ = _extract_output_counts(r)
            if n_iss > 0:
                emitted_runs += 1
                total_iss += n_iss
                match = a01_df[(a01_df["prompt_version"] == ver) & (a01_df["repeat_index"] == r.get("repeat_index"))]
                if not match.empty:
                    labels.append(f"{match.iloc[0]['blind_label']}({n_iss})")
        lines.append(f"| {ver.upper()} | {emitted_runs}/{len(ver_logs)} | {total_iss} | {', '.join(labels) if labels else '-'} |")
    lines.append("")

    # Track B table
    lines.append("## 3. Track B (`multi_turn`: V3 vs V4, 3 scenarios × 3 repeats = 9 runs/version)")
    lines.append("")
    lines.append("| Metric | V3 | V4 |")
    lines.append("| --- | :---: | :---: |")

    def row_b(name: str, getter) -> str:
        vals = [getter(track_b_metrics[v]) for v in TRACK_B_VERSIONS]
        return f"| {name} | " + " | ".join(vals) + " |"

    lines.append(row_b("Runs / Calls", lambda m: f"{m['n_runs']} / {m['n_calls']}"))
    lines.append(row_b("Missing Micro P / R / F1", lambda m: f"{_fmt_pct(m['missing']['micro_p'])} / {_fmt_pct(m['missing']['micro_r'])} / **{_fmt_pct(m['missing']['micro_f1'])}**"))
    lines.append(row_b("Missing Macro P / R / F1", lambda m: f"{_fmt_pct(m['missing']['macro_p'])} / {_fmt_pct(m['missing']['macro_r'])} / {_fmt_pct(m['missing']['macro_f1'])}"))
    lines.append(row_b("Issue (T6) Micro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['micro_p'])} / {_fmt_pct(m['issue']['micro_r'])} / **{_fmt_pct(m['issue']['micro_f1'])}**"))
    lines.append(row_b("Issue (T6) Macro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['macro_p'])} / {_fmt_pct(m['issue']['macro_r'])} / {_fmt_pct(m['issue']['macro_f1'])}"))
    lines.append(row_b("Issue TP / FP / GT (T6)", lambda m: f"{m['issue']['tp_sum']} / {m['issue']['fp_sum']} / {m['issue']['gt_sum']}"))
    lines.append(row_b("Contradiction Micro P / R / F1", lambda m: f"{_fmt_pct(m['contradiction']['micro_p'])} / {_fmt_pct(m['contradiction']['micro_r'])} / **{_fmt_pct(m['contradiction']['micro_f1'])}**"))
    lines.append(row_b("Risk Micro P / R / F1", lambda m: f"{_fmt_pct(m['risk']['micro_p'])} / {_fmt_pct(m['risk']['micro_r'])} / **{_fmt_pct(m['risk']['micro_f1'])}**"))
    lines.append(row_b("Normal Scenario (`eval_b_03`) T6 Issue FP", lambda m: str(m["normal_issue_fp"])))
    lines.append(row_b("Context Retention (Micro)", lambda m: f"**{_fmt_pct(m['ctx_micro'])}** ({m['ctx_kept_sum']}/{m['ctx_gt_sum']})"))
    lines.append(row_b("Context Retention (Mean±SD)", lambda m: m["ctx_mean_sd"]))
    lines.append(row_b("Question Appropriateness (0~3)", lambda m: m["q_score_mean_sd"]))
    lines.append(row_b("Duplicate Question Rate", lambda m: f"{_fmt_pct(m['dup_rate'])} ({m['dup_sum']}/{m['valid_q_sum']})"))
    lines.append(row_b("Hallucination Rate", lambda m: f"{_fmt_pct(m['hal_rate'])} ({m['hal_sum']}/{m['spec_sum']})"))
    lines.append(row_b("Plan Completeness (0~10)", lambda m: m["completeness_mean_sd"]))
    lines.append(row_b("Schema Pass Rate", lambda m: _fmt_pct(m["schema_pass_rate"])))
    lines.append(row_b("Rule Violation (calls / items)", lambda m: f"{m['rule_viol_calls']} / {m['rule_viol_items']}"))
    lines.append(row_b("Call Latency Mean / p95 (ms)", lambda m: f"{m['call_lat_mean_ms']:.0f} / {m['call_lat_p95_ms']:.0f}"))
    lines.append(row_b("Run Total Latency Mean±SD (ms)", lambda m: m["run_lat_mean_sd_ms"]))
    lines.append(row_b("Tokens (Prompt / Comp / Reas)", lambda m: f"{m['prompt_tokens']:,} / {m['completion_tokens']:,} / {m['reasoning_tokens']:,}"))
    lines.append(row_b("Total Cost (USD)", lambda m: f"\\${m['cost_usd']:.6f}"))
    lines.append("")

    # Track B auxiliary: Evaluator scores on eval_b_03 and cumulative issues across T1-T6
    lines.append("### 3.1 Auxiliary: `eval_b_03_full_10_sections` Evaluator Self-Check & Cumulative Issues")
    lines.append("")
    lines.append("| Blind Label | Version | Repeat | Manual Completeness (/10) | Evaluator Score (/10) | Weak Sections (<1.0) |")
    lines.append("| --- | :---: | :---: | :---: | :---: | --- |")
    b03_df = df[df["scenario_id"] == "eval_b_03_full_10_sections"].sort_values(["prompt_version", "repeat_index"])
    for _, row in b03_df.iterrows():
        ver = row["prompt_version"]
        rep = int(row["repeat_index"])
        ev_logs = [
            r for r in raw_logs
            if r.get("scenario_id") == "eval_b_03_full_10_sections"
            and r.get("prompt_version") == ver
            and int(r.get("repeat_index", -1)) == rep
            and r.get("role") == "Evaluator"
        ]
        ev_score = "-"
        weak = "-"
        if ev_logs:
            try:
                ev_data = json.loads(ev_logs[0].get("raw_response") or "{}")
                checklist = ev_data.get("checklist") or []
                ev_total = sum(float(it.get("score", 0)) for it in checklist if isinstance(it, dict))
                ev_score = f"{ev_total:.1f}"
                weak = ", ".join(
                    f"{it.get('category')}({it.get('score')})"
                    for it in checklist
                    if isinstance(it, dict) and float(it.get("score", 1)) < 1.0
                ) or "-"
            except Exception:
                pass
        lines.append(
            f"| {row['blind_label']} | {ver.upper()} | {rep} | {row['completeness_score']} | {ev_score} | {weak} |"
        )
    lines.append("")

    # V3 cumulative issues across T1-T6 vs V4 Critic in Track B
    lines.append("### 3.2 Track B Cumulative Issues Emitted across All Turns (`raw_logs.jsonl`)")
    lines.append("")
    lines.append("| Scenario | Version | Calls with Issues > 0 | Total Issues Emitted (All Turns) |")
    lines.append("| --- | :---: | :---: | :---: |")
    tb_logs = [r for r in raw_logs if r.get("track") == "multi_turn"]
    for scen in sorted(df[df["track"] == "multi_turn"]["scenario_id"].unique()):
        for ver in TRACK_B_VERSIONS:
            s_logs = [
                r for r in tb_logs
                if r.get("scenario_id") == scen and r.get("prompt_version") == ver
                and r.get("role") in {"Single", "Critic"}
            ]
            c_with_iss = 0
            tot_iss = 0
            for r in s_logs:
                n_iss, _ = _extract_output_counts(r)
                if n_iss > 0:
                    c_with_iss += 1
                    tot_iss += n_iss
            lines.append(f"| `{scen}` | {ver.upper()} | {c_with_iss}/{len(s_logs)} | {tot_iss} |")
    lines.append("")

    # Error tags summary
    lines.append("## 4. Error Tags Distribution (Runs Count)")
    lines.append("")
    lines.append("| Track | Version | Runs | " + " | ".join(ERROR_TAGS_ORDER) + " |")
    lines.append("| --- | :---: | :---: | " + " | ".join([":---:"] * len(ERROR_TAGS_ORDER)) + " |")
    for t_name, t_label, m_dict, vers in [
        ("single_turn", "Track A", track_a_metrics, TRACK_A_VERSIONS),
        ("multi_turn", "Track B", track_b_metrics, TRACK_B_VERSIONS),
    ]:
        for v in vers:
            tc = m_dict[v]["tag_counts"]
            vals = " | ".join(str(tc[t]) for t in ERROR_TAGS_ORDER)
            lines.append(f"| {t_label} | {v.upper()} | {m_dict[v]['n_runs']} | {vals} |")
    lines.append("")

    # Per-scenario breakdown
    lines.append("## 5. Per-Scenario × Version Summary")
    lines.append("")
    lines.append(
        "| Scenario | Track | Version | Missing Micro F1 | Issue Micro F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |"
    )
    lines.append("| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |")
    for scen in sorted(df["scenario_id"].unique()):
        s_df = df[df["scenario_id"] == scen]
        track = s_df.iloc[0]["track"]
        vers = TRACK_A_VERSIONS if track == "single_turn" else TRACK_B_VERSIONS
        for v in vers:
            sv = s_df[s_df["prompt_version"] == v]
            m_prf = _compute_prf(sv, "missing_tp", "missing_fp", "gt_missing_count")
            i_prf = _compute_prf(sv, "issue_tp", "issue_fp", "gt_issue_count")
            ck = int(pd.to_numeric(sv["context_kept"], errors="coerce").sum())
            cg = int(pd.to_numeric(sv["gt_constraint_count"], errors="coerce").sum())
            ctx_str = f"{ck}/{cg}" if cg > 0 else "-"
            q_mean = float(pd.to_numeric(sv["question_score_avg"], errors="coerce").mean())
            hal_s = int(pd.to_numeric(sv["hallucination_count"], errors="coerce").sum())
            comp_s = _fmt_num(pd.to_numeric(sv["completeness_score"], errors="coerce").mean(), 2) if track == "multi_turn" else "-"
            tags_flat: list[str] = []
            for raw_t in sv["error_tags"]:
                tags_flat.extend(_parse_tags(raw_t))
            tag_summary = ", ".join(f"{t}×{tags_flat.count(t)}" for t in ERROR_TAGS_ORDER if tags_flat.count(t) > 0) or "-"
            lines.append(
                f"| `{scen}` | {track} | {v.upper()} | {_fmt_pct(m_prf['micro_f1'])} | {_fmt_pct(i_prf['micro_f1'])} | {ctx_str} | {q_mean:.2f} | {hal_s} | {comp_s} | {tag_summary} |"
            )
    lines.append("")

    # Rule violations detail
    lines.append("## 6. Rule Violations Detail (`raw_logs.jsonl`)")
    lines.append("")
    viol_rows = [r for r in raw_logs if (r.get("rule_errors") or [])]
    if not viol_rows:
        lines.append("- None (0 rule violations).")
    else:
        lines.append("| Blind Label | Scenario | Track | Version | Repeat | Turn | Role | Rule Errors |")
        lines.append("| --- | --- | --- | :---: | :---: | :---: | --- | --- |")
        for r in viol_rows:
            match = df[
                (df["scenario_id"] == r.get("scenario_id"))
                & (df["prompt_version"] == r.get("prompt_version"))
                & (df["repeat_index"] == r.get("repeat_index"))
            ]
            bl = match.iloc[0]["blind_label"] if not match.empty else "-"
            errs = "; ".join(str(e) for e in (r.get("rule_errors") or []))
            lines.append(
                f"| {bl} | `{r.get('scenario_id')}` | {r.get('track')} | {str(r.get('prompt_version')).upper()} | {r.get('repeat_index')} | {r.get('turn')} | {r.get('role')} | `{errs}` |"
            )
    lines.append("")

    # Tagged Error Cases Inventory
    lines.append("## 7. Unblinded Error Cases Inventory")
    lines.append("")
    tagged = df[df["error_tags"].notna() & (df["error_tags"].astype(str).str.strip() != "")].sort_values(
        ["track", "prompt_version", "scenario_id", "repeat_index"]
    )
    if tagged.empty:
        lines.append("- No error tags recorded.")
    else:
        lines.append("| Blind Label | Track | Version | Scenario | Rep | Error Tags | Notes |")
        lines.append("| --- | --- | :---: | --- | :---: | --- | --- |")
        for _, row in tagged.iterrows():
            note = str(row["notes"]).replace("|", "/").replace("\n", " ")
            lines.append(
                f"| {row['blind_label']} | {row['track']} | {str(row['prompt_version']).upper()} | `{row['scenario_id']}` | {int(row['repeat_index'])} | `{row['error_tags']}` | {note} |"
            )
    lines.append("")

    lines.append("## 8. Generated Charts")
    lines.append("")
    for ch in charts:
        lines.append(f"- `{ch.as_posix()}`")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Unblind and summarize IDEON eval benchmark results.")
    parser.add_argument(
        "--run-dir",
        type=Path,
        default=Path("results/experiments/run_20261209_eval_luna"),
        help="Experiment output directory containing blind_scoring_sheet.csv and blind_key.json",
    )
    parser.add_argument(
        "--charts-dir",
        type=Path,
        default=Path("results/reports/charts"),
        help="Directory to write 4 PNG charts",
    )
    args = parser.parse_args()

    run_dir: Path = args.run_dir
    sheet_path = run_dir / "blind_scoring_sheet.csv"
    key_path = run_dir / "blind_key.json"
    summary_path = run_dir / "summary.csv"
    logs_path = run_dir / "raw_logs.jsonl"
    config_path = run_dir / "run_config.json"

    for req in (sheet_path, key_path, summary_path, logs_path):
        if not req.exists():
            raise FileNotFoundError(f"Required file missing: {req}")

    df_sheet = pd.read_csv(sheet_path, encoding="utf-8-sig")
    blind_key = json.loads(key_path.read_text(encoding="utf-8"))
    run_config = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else {}
    df_summary = pd.read_csv(summary_path, encoding="utf-8-sig")
    raw_logs = _load_jsonl(logs_path)

    blind_to_version: dict[str, str] = blind_key["blind_to_version"]
    item_to_meta: dict[str, dict[str, Any]] = blind_key.get("item_to_meta", {})

    val_errors = validate_scoring_sheet(df_sheet, blind_to_version)
    if val_errors:
        raise ValueError("Scoring sheet validation failed:\n- " + "\n- ".join(val_errors))

    # Normalize optional GT=0 TP cells and coalesced duplicate_q column
    df = df_sheet.copy()
    if "duplicate_q_turns" in df.columns:
        df["duplicate_q_count"] = (
            pd.to_numeric(df["duplicate_q_count"], errors="coerce")
            .fillna(pd.to_numeric(df["duplicate_q_turns"], errors="coerce"))
            .fillna(0.0)
        )
    df.loc[
        (pd.to_numeric(df["gt_missing_count"], errors="coerce") == 0) & df["missing_tp"].isna(),
        "missing_tp",
    ] = 0.0
    issue_scored = pd.to_numeric(df["issue_tp"], errors="coerce").notna()
    for tp_c, gt_c in [("contradiction_tp", "gt_contradiction_count"), ("risk_tp", "gt_risk_count")]:
        df.loc[
            issue_scored & (pd.to_numeric(df[gt_c], errors="coerce") == 0) & df[tp_c].isna(),
            tp_c,
        ] = 0.0

    # Unblind and cross-check against item_to_meta
    df["prompt_version"] = df["blind_label"].astype(str).map(blind_to_version)
    if df["prompt_version"].isna().any():
        raise ValueError("Failed to map some blind_labels via blind_key.json")

    for _, row in df.iterrows():
        meta = item_to_meta.get(str(row["blind_label"]))
        if meta:
            if meta["scenario_id"] != row["scenario_id"] or int(meta["repeat_index"]) != int(row["repeat_index"]):
                raise ValueError(f"Metadata mismatch for {row['blind_label']}")

    # Merge summary.csv log totals onto df
    df = df.merge(
        df_summary[
            [
                "scenario_id",
                "prompt_version",
                "repeat_index",
                "call_count",
                "schema_pass_rate",
                "rule_violation_count",
                "error_count",
                "total_latency_ms",
                "total_prompt_tokens",
                "total_completion_tokens",
                "total_reasoning_tokens",
                "total_cost_usd",
            ]
        ],
        on=["scenario_id", "prompt_version", "repeat_index"],
        how="left",
        validate="one_to_one",
    )

    df_a = df[df["track"] == "single_turn"].copy()
    df_b = df[df["track"] == "multi_turn"].copy()
    logs_a = [r for r in raw_logs if r.get("track") == "single_turn"]
    logs_b = [r for r in raw_logs if r.get("track") == "multi_turn"]

    track_a_metrics = _compute_version_metrics(df_a, logs_a, TRACK_A_VERSIONS, "single_turn")
    track_b_metrics = _compute_version_metrics(df_b, logs_b, TRACK_B_VERSIONS, "multi_turn")

    charts = _make_charts(args.charts_dir, track_a_metrics, track_b_metrics, df)
    report_md = _build_markdown_report(
        run_dir=run_dir,
        run_config=run_config,
        blind_key=blind_key,
        df=df,
        raw_logs=raw_logs,
        track_a_metrics=track_a_metrics,
        track_b_metrics=track_b_metrics,
        charts=charts,
    )

    report_path = run_dir / "report.md"
    report_path.write_text(report_md, encoding="utf-8")

    print(f"[OK] Validation passed: {len(df)} rows unblinded.")
    print(f"[OK] Report written: {report_path}")
    for c in charts:
        print(f"[OK] Chart written ({c.stat().st_size} bytes): {c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
