#!/usr/bin/env python3
"""Summarize post-eval 3rd-tuning V4 benchmark and compare against 12/09 frozen V4.

Outputs:
1. `<r3-dir>/report.md` (full r3 V4 metrics, Evaluator check, per-scenario, error cases)
2. `<charts-dir>/v4_r2_vs_r3_comparison.png` (side-by-side Before r2 vs After r3 visual)
3. Printed Before (12/09 ca5400e) vs After (12/11 42676be) comparison JSON/summary.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.summarize_eval_results import (
    ERROR_TAGS_ORDER,
    _compute_prf,
    _compute_version_metrics,
    _configure_matplotlib,
    _fmt_num,
    _fmt_pct,
    _load_jsonl,
    _parse_tags,
    validate_scoring_sheet,
)


def _load_and_unblind(run_dir: Path) -> tuple[pd.DataFrame, list[dict[str, Any]], dict[str, Any], dict[str, Any]]:
    sheet_path = run_dir / "blind_scoring_sheet.csv"
    key_path = run_dir / "blind_key.json"
    summary_path = run_dir / "summary.csv"
    logs_path = run_dir / "raw_logs.jsonl"
    config_path = run_dir / "run_config.json"

    df_sheet = pd.read_csv(sheet_path, encoding="utf-8-sig")
    blind_key = json.loads(key_path.read_text(encoding="utf-8"))
    run_config = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else {}
    df_summary = pd.read_csv(summary_path, encoding="utf-8-sig")
    raw_logs = _load_jsonl(logs_path)

    blind_to_version: dict[str, str] = blind_key["blind_to_version"]
    val_errors = validate_scoring_sheet(df_sheet, blind_to_version)
    if val_errors:
        raise ValueError(f"Validation failed for {run_dir}: {val_errors}")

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

    df["prompt_version"] = df["blind_label"].astype(str).map(blind_to_version)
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
    return df, raw_logs, blind_key, run_config


def _extract_metrics_v4(df: pd.DataFrame, logs: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    ma = _compute_version_metrics(
        df[df["track"] == "single_turn"],
        [r for r in logs if r.get("track") == "single_turn"],
        ["v4"],
        "single_turn",
    )["v4"]
    mb = _compute_version_metrics(
        df[df["track"] == "multi_turn"],
        [r for r in logs if r.get("track") == "multi_turn"],
        ["v4"],
        "multi_turn",
    )["v4"]
    return ma, mb


def _make_comparison_chart(
    out_path: Path,
    r2_a: dict[str, Any],
    r2_b: dict[str, Any],
    r3_a: dict[str, Any],
    r3_b: dict[str, Any],
) -> None:
    _configure_matplotlib()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 5.4))

    # Left: Track A V4 Before vs After
    labels_a = [
        "누락 탐지\nF1 (Micro)",
        "이슈 탐지\nF1 (Micro)",
        "이슈 Precision\n(정밀도)",
        "모순 탐지\nF1 (Micro)",
        "입력 충실도\n(0~1 %)",
        "부분 추출\n정확도 (%)",
    ]
    r2_vals_a = [
        (r2_a["missing"]["micro_f1"] or 0.0) * 100,
        (r2_a["issue"]["micro_f1"] or 0.0) * 100,
        (r2_a["issue"]["micro_p"] or 0.0) * 100,
        (r2_a["contradiction"]["micro_f1"] or 0.0) * 100,
        r2_a["input_fidelity_mean"] * 100,
        r2_a["partial_acc_mean"] * 100,
    ]
    r3_vals_a = [
        (r3_a["missing"]["micro_f1"] or 0.0) * 100,
        (r3_a["issue"]["micro_f1"] or 0.0) * 100,
        (r3_a["issue"]["micro_p"] or 0.0) * 100,
        (r3_a["contradiction"]["micro_f1"] or 0.0) * 100,
        r3_a["input_fidelity_mean"] * 100,
        r3_a["partial_acc_mean"] * 100,
    ]
    xa = np.arange(len(labels_a))
    w = 0.34
    b1 = ax1.bar(xa - w / 2 - 0.01, r2_vals_a, w, label="V4 2차 동결 (12/09, ca5400e)", color="#94A3B8")
    b2 = ax1.bar(xa + w / 2 + 0.01, r3_vals_a, w, label="V4 3차 튜닝 (12/11, 42676be)", color="#2563EB")
    for bars in (b1, b2):
        for bar in bars:
            val = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontsize=7.0)
    ax1.set_xticks(xa)
    ax1.set_xticklabels(labels_a, fontsize=8.5)
    ax1.set_ylim(0, 114)
    ax1.set_ylabel("점수 (%)", fontsize=9.5)
    ax1.set_title("Track A (단일 턴) V4 2차 vs 3차 튜닝", fontsize=11, fontweight="bold", pad=28)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, fontsize=8)

    # Right: Track B V4 Before vs After
    labels_b = [
        "문맥 유지율\n(Context)",
        "이슈 T6\nPrecision",
        "이슈 T6\nRecall",
        "이슈 T6\nMicro F1",
        "기획 완성도\n(/10 %)",
        "비환각률\n(1-Halluc)",
    ]
    r2_vals_b = [
        (r2_b["ctx_micro"] or 0.0) * 100,
        (r2_b["issue"]["micro_p"] or 0.0) * 100,
        (r2_b["issue"]["micro_r"] or 0.0) * 100,
        (r2_b["issue"]["micro_f1"] or 0.0) * 100,
        (r2_b["completeness_mean"] / 10.0) * 100,
        (1.0 - (r2_b["hal_rate"] or 0.0)) * 100,
    ]
    r3_vals_b = [
        (r3_b["ctx_micro"] or 0.0) * 100,
        (r3_b["issue"]["micro_p"] or 0.0) * 100,
        (r3_b["issue"]["micro_r"] or 0.0) * 100,
        (r3_b["issue"]["micro_f1"] or 0.0) * 100,
        (r3_b["completeness_mean"] / 10.0) * 100,
        (1.0 - (r3_b["hal_rate"] or 0.0)) * 100,
    ]
    xb = np.arange(len(labels_b))
    b3 = ax2.bar(xb - w / 2 - 0.01, r2_vals_b, w, label="V4 2차 동결 (12/09, ca5400e)", color="#94A3B8")
    b4 = ax2.bar(xb + w / 2 + 0.01, r3_vals_b, w, label="V4 3차 튜닝 (12/11, 42676be)", color="#0D9488")
    for bars in (b3, b4):
        for bar in bars:
            val = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontsize=7.0)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels_b, fontsize=8.5)
    ax2.set_ylim(0, 114)
    ax2.set_ylabel("백분율 (%)", fontsize=9.5)
    ax2.set_title("Track B (멀티 턴) V4 2차 vs 3차 튜닝", fontsize=11, fontweight="bold", pad=28)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, fontsize=8)

    fig.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)


def _build_r3_report_md(
    r3_dir: Path,
    r3_df: pd.DataFrame,
    r3_logs: list[dict[str, Any]],
    r3_bk: dict[str, Any],
    r3_cfg: dict[str, Any],
    r2_a: dict[str, Any],
    r2_b: dict[str, Any],
    r3_a: dict[str, Any],
    r3_b: dict[str, Any],
) -> str:
    lines: list[str] = []
    lines.append(f"# IDEON 3차 튜닝(`42676be`) 사후 검증 집계 리포트 (`{r3_dir.name}`)")
    lines.append("")
    lines.append("## 1. Run Overview")
    lines.append(f"- Model: `{r3_bk.get('model_id')}` (reasoning_effort=`{r3_bk.get('reasoning_effort')}`)")
    lines.append(f"- Prompt source: `{r3_cfg.get('prompts_dir', 'prompts/eval_r3_42676be')}`")
    lines.append(f"- Total runs: `{len(r3_df)}` / Total LLM calls: `{len(r3_logs)}`")
    lines.append(f"- Total cost: `\\${r3_bk.get('cumulative_cost_usd', 0.0):.6f}` (budget_stopped=`{r3_bk.get('budget_stopped')}`)")
    lines.append("")

    # Track A Before vs After
    lines.append("## 2. Track A (`single_turn`, 15 runs): V4 2차(`ca5400e`) vs 3차(`42676be`)")
    lines.append("")
    lines.append("| Metric | V4 2차 동결 (12/09) | V4 3차 튜닝 (12/11) |")
    lines.append("| --- | :---: | :---: |")

    def row_cmp_a(name: str, getter) -> str:
        return f"| {name} | {getter(r2_a)} | {getter(r3_a)} |"

    lines.append(row_cmp_a("Missing Micro P / R / F1", lambda m: f"{_fmt_pct(m['missing']['micro_p'])} / {_fmt_pct(m['missing']['micro_r'])} / **{_fmt_pct(m['missing']['micro_f1'])}**"))
    lines.append(row_cmp_a("Missing TP / FP / GT", lambda m: f"{m['missing']['tp_sum']} / {m['missing']['fp_sum']} / {m['missing']['gt_sum']}"))
    lines.append(row_cmp_a("Issue Micro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['micro_p'])} / {_fmt_pct(m['issue']['micro_r'])} / **{_fmt_pct(m['issue']['micro_f1'])}**"))
    lines.append(row_cmp_a("Issue Macro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['macro_p'])} / {_fmt_pct(m['issue']['macro_r'])} / {_fmt_pct(m['issue']['macro_f1'])}"))
    lines.append(row_cmp_a("Issue TP / FP / GT", lambda m: f"{m['issue']['tp_sum']} / {m['issue']['fp_sum']} / {m['issue']['gt_sum']}"))
    lines.append(row_cmp_a("Contradiction Micro P / R / F1", lambda m: f"{_fmt_pct(m['contradiction']['micro_p'])} / {_fmt_pct(m['contradiction']['micro_r'])} / **{_fmt_pct(m['contradiction']['micro_f1'])}**"))
    lines.append(row_cmp_a("Risk Micro P / R / F1", lambda m: f"{_fmt_pct(m['risk']['micro_p'])} / {_fmt_pct(m['risk']['micro_r'])} / **{_fmt_pct(m['risk']['micro_f1'])}**"))
    lines.append(row_cmp_a("Normal (`eval_a_05`) Issue FP", lambda m: str(m["normal_issue_fp"])))
    lines.append(row_cmp_a("Context Retention (Micro)", lambda m: f"{_fmt_pct(m['ctx_micro'])} ({m['ctx_kept_sum']}/{m['ctx_gt_sum']})"))
    lines.append(row_cmp_a("Input Fidelity (0~1)", lambda m: m["input_fidelity_mean_sd"]))
    lines.append(row_cmp_a("Partial Accuracy (0~1)", lambda m: m["partial_acc_mean_sd"]))
    lines.append(row_cmp_a("Rule Violation (calls / items)", lambda m: f"{m['rule_viol_calls']} / {m['rule_viol_items']}"))
    lines.append(row_cmp_a("Call Latency Mean / p95 (ms)", lambda m: f"{m['call_lat_mean_ms']:.0f} / {m['call_lat_p95_ms']:.0f}"))
    lines.append(row_cmp_a("Total Cost (USD)", lambda m: f"\\${m['cost_usd']:.6f}"))
    lines.append("")

    # Track B Before vs After
    lines.append("## 3. Track B (`multi_turn`, 9 runs): V4 2차(`ca5400e`) vs 3차(`42676be`)")
    lines.append("")
    lines.append("| Metric | V4 2차 동결 (12/09) | V4 3차 튜닝 (12/11) |")
    lines.append("| --- | :---: | :---: |")

    def row_cmp_b(name: str, getter) -> str:
        return f"| {name} | {getter(r2_b)} | {getter(r3_b)} |"

    lines.append(row_cmp_b("Missing Micro F1", lambda m: f"{_fmt_pct(m['missing']['micro_f1'])} ({m['missing']['tp_sum']}/{m['missing']['gt_sum']})"))
    lines.append(row_cmp_b("Issue (T6) Micro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['micro_p'])} / {_fmt_pct(m['issue']['micro_r'])} / **{_fmt_pct(m['issue']['micro_f1'])}**"))
    lines.append(row_cmp_b("Issue (T6) Macro F1", lambda m: _fmt_pct(m['issue']['macro_f1'])))
    lines.append(row_cmp_b("Issue TP / FP / GT (T6)", lambda m: f"{m['issue']['tp_sum']} / {m['issue']['fp_sum']} / {m['issue']['gt_sum']}"))
    lines.append(row_cmp_b("Normal (`eval_b_03`) T6 FP", lambda m: str(m["normal_issue_fp"])))
    lines.append(row_cmp_b("Context Retention (Micro)", lambda m: f"{_fmt_pct(m['ctx_micro'])} ({m['ctx_kept_sum']}/{m['ctx_gt_sum']})"))
    lines.append(row_cmp_b("Hallucination Rate", lambda m: f"{_fmt_pct(m['hal_rate'])} ({m['hal_sum']}/{m['spec_sum']})"))
    lines.append(row_cmp_b("Duplicate Question Rate", lambda m: f"{_fmt_pct(m['dup_rate'])} ({m['dup_sum']}/{m['valid_q_sum']})"))
    lines.append(row_cmp_b("Plan Completeness (0~10)", lambda m: m["completeness_mean_sd"]))
    lines.append(row_cmp_b("Rule Violation (calls / items)", lambda m: f"{m['rule_viol_calls']} / {m['rule_viol_items']}"))
    lines.append(row_cmp_b("Call Latency Mean / p95 (ms)", lambda m: f"{m['call_lat_mean_ms']:.0f} / {m['call_lat_p95_ms']:.0f}"))
    lines.append(row_cmp_b("Run Total Latency Mean±SD (ms)", lambda m: m["run_lat_mean_sd_ms"]))
    lines.append(row_cmp_b("Total Cost (USD)", lambda m: f"\\${m['cost_usd']:.6f}"))
    lines.append("")

    # eval_b_03 Evaluator Self-Check in r3
    lines.append("### 3.1 `eval_b_03_full_10_sections` Evaluator Self-Check (r3 V4)")
    lines.append("")
    lines.append("| Blind Label | Repeat | Manual Completeness (/10) | Evaluator Score (/10) | Weak Sections (<1.0) |")
    lines.append("| --- | :---: | :---: | :---: | --- |")
    b03_df = r3_df[r3_df["scenario_id"] == "eval_b_03_full_10_sections"].sort_values("repeat_index")
    for _, row in b03_df.iterrows():
        rep = int(row["repeat_index"])
        ev_logs = [
            r for r in r3_logs
            if r.get("scenario_id") == "eval_b_03_full_10_sections"
            and int(r.get("repeat_index", -1)) == rep
            and r.get("role") == "Evaluator"
        ]
        ev_score = "-"
        weak = "-"
        if ev_logs:
            ev_data = json.loads(ev_logs[0].get("raw_response") or "{}")
            checklist = ev_data.get("checklist") or []
            ev_total = sum(float(it.get("score", 0)) for it in checklist if isinstance(it, dict))
            ev_score = f"{ev_total:.1f}"
            weak = ", ".join(
                f"{it.get('category')}({it.get('score')})"
                for it in checklist
                if isinstance(it, dict) and float(it.get("score", 1)) < 1.0
            ) or "-"
        lines.append(f"| {row['blind_label']} | {rep} | {row['completeness_score']} | {ev_score} | {weak} |")
    lines.append("")

    # Error Tags Comparison
    lines.append("## 4. Error Tags Comparison (Before r2 vs After r3, 24 runs)")
    lines.append("")
    lines.append("| Track | Round | Runs | " + " | ".join(ERROR_TAGS_ORDER) + " |")
    lines.append("| --- | --- | :---: | " + " | ".join([":---:"] * len(ERROR_TAGS_ORDER)) + " |")
    for t_label, r2_m, r3_m in [("Track A", r2_a, r3_a), ("Track B", r2_b, r3_b)]:
        lines.append(f"| {t_label} | V4 2차 (12/09) | {r2_m['n_runs']} | " + " | ".join(str(r2_m["tag_counts"][t]) for t in ERROR_TAGS_ORDER) + " |")
        lines.append(f"| {t_label} | V4 3차 (12/11) | {r3_m['n_runs']} | " + " | ".join(str(r3_m["tag_counts"][t]) for t in ERROR_TAGS_ORDER) + " |")
    lines.append("")

    # Per-Scenario Breakdown for r3
    lines.append("## 5. Per-Scenario Summary (`r3` V4)")
    lines.append("")
    lines.append("| Scenario | Track | Missing Micro F1 | Issue Micro F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |")
    lines.append("| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |")
    for scen in sorted(r3_df["scenario_id"].unique()):
        sv = r3_df[r3_df["scenario_id"] == scen]
        track = sv.iloc[0]["track"]
        m_prf = _compute_prf(sv, "missing_tp", "missing_fp", "gt_missing_count")
        i_prf = _compute_prf(sv, "issue_tp", "issue_fp", "gt_issue_count")
        ck = int(pd.to_numeric(sv["context_kept"], errors="coerce").sum())
        cg = int(pd.to_numeric(sv["gt_constraint_count"], errors="coerce").sum())
        q_mean = float(pd.to_numeric(sv["question_score_avg"], errors="coerce").mean())
        hal_s = int(pd.to_numeric(sv["hallucination_count"], errors="coerce").sum())
        comp_s = _fmt_num(pd.to_numeric(sv["completeness_score"], errors="coerce").mean(), 2) if track == "multi_turn" else "-"
        tags_flat: list[str] = []
        for raw_t in sv["error_tags"]:
            tags_flat.extend(_parse_tags(raw_t))
        tag_summary = ", ".join(f"{t}×{tags_flat.count(t)}" for t in ERROR_TAGS_ORDER if tags_flat.count(t) > 0) or "-"
        lines.append(
            f"| `{scen}` | {track} | {_fmt_pct(m_prf['micro_f1'])} | {_fmt_pct(i_prf['micro_f1'])} | {ck}/{cg} | {q_mean:.2f} | {hal_s} | {comp_s} | {tag_summary} |"
        )
    lines.append("")

    # Inventory
    lines.append("## 6. Error & Notable Cases (`r3` V4)")
    lines.append("")
    lines.append("| Blind Label | Scenario | Rep | Tags | Notes |")
    lines.append("| --- | --- | :---: | --- | --- |")
    for _, row in r3_df.sort_values(["scenario_id", "repeat_index"]).iterrows():
        t = str(row["error_tags"]) if pd.notna(row["error_tags"]) and str(row["error_tags"]).strip() else "-"
        note = str(row["notes"]).replace("|", "/")
        lines.append(f"| {row['blind_label']} | `{row['scenario_id']}` | {int(row['repeat_index'])} | `{t}` | {note} |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare V4 r2 (12/09) vs r3 (12/11).")
    parser.add_argument("--r2-dir", type=Path, default=Path("results/experiments/run_20261209_eval_luna"))
    parser.add_argument("--r3-dir", type=Path, default=Path("results/experiments/run_20261211_eval_luna_r3_v4"))
    parser.add_argument("--chart-path", type=Path, default=Path("results/reports/charts/v4_r2_vs_r3_comparison.png"))
    args = parser.parse_args()

    r2_df, r2_logs, _, _ = _load_and_unblind(args.r2_dir)
    r3_df, r3_logs, r3_bk, r3_cfg = _load_and_unblind(args.r3_dir)

    r2_a, r2_b = _extract_metrics_v4(r2_df, r2_logs)
    r3_a, r3_b = _extract_metrics_v4(r3_df, r3_logs)

    _make_comparison_chart(args.chart_path, r2_a, r2_b, r3_a, r3_b)
    report_md = _build_r3_report_md(args.r3_dir, r3_df, r3_logs, r3_bk, r3_cfg, r2_a, r2_b, r3_a, r3_b)
    out_report = args.r3_dir / "report.md"
    out_report.write_text(report_md, encoding="utf-8")

    print(f"[OK] Report written: {out_report}")
    print(f"[OK] Chart written ({args.chart_path.stat().st_size} bytes): {args.chart_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
