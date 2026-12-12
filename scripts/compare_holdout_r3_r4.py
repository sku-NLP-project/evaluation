#!/usr/bin/env python3
"""Compare PR #14 (r3, 42676be) vs PR #15 (r4, 8367266) on unseen holdout scenarios.

Outputs:
1. `<r3-dir>/report.md` and `<r4-dir>/report.md`
2. `<charts-dir>/holdout_r3_vs_r4_comparison.png`
3. Printed summary of Before vs After metrics.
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

from scripts.compare_v4_r2_r3 import _extract_metrics_v4, _load_and_unblind
from scripts.summarize_eval_results import (
    ERROR_TAGS_ORDER,
    _compute_prf,
    _configure_matplotlib,
    _fmt_num,
    _fmt_pct,
    _parse_tags,
)

HOLDOUT_NORMAL_SCENARIO = "holdout_03_clean_multi_turn_with_revision"


def _extract_holdout_metrics(
    df: pd.DataFrame, logs: list[dict[str, Any]]
) -> tuple[dict[str, Any], dict[str, Any]]:
    ma, mb = _extract_metrics_v4(df, logs)
    norm_b = df[(df["track"] == "multi_turn") & (df["scenario_id"] == HOLDOUT_NORMAL_SCENARIO)]
    mb["normal_issue_fp"] = int(pd.to_numeric(norm_b["issue_fp"], errors="coerce").fillna(0).sum())
    mb["normal_zero_fp_runs"] = int(
        (pd.to_numeric(norm_b["issue_fp"], errors="coerce").fillna(0) == 0).sum()
    )
    mb["normal_total_runs"] = int(len(norm_b))
    ma["normal_issue_fp"] = 0
    return ma, mb


def _count_missing_type_fp(logs: list[dict[str, Any]]) -> int:
    """Count total Critic issues emitted with type=='MISSING' that were FP or across all Critic calls."""
    # Exact check per run using raw_logs + expected_issues matching is done in manual sheet;
    # here we count raw Critic MISSING issues emitted vs expected.
    count = 0
    for rec in logs:
        if rec.get("role") != "Critic":
            continue
        try:
            data = json.loads(rec.get("raw_response") or "{}")
            for iss in data.get("issues") or []:
                if str(iss.get("type", "")).upper() == "MISSING":
                    count += 1
        except Exception:
            pass
    return count


def _make_holdout_chart(
    out_path: Path,
    r3_a: dict[str, Any],
    r3_b: dict[str, Any],
    r4_a: dict[str, Any],
    r4_b: dict[str, Any],
    r3_critic_missing: int,
    r4_critic_missing: int,
) -> None:
    _configure_matplotlib()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16.5, 5.4))

    # Panel 1: Track A Detection & Precision/F1 (%)
    labels_a = [
        "누락\nF1",
        "이슈\nF1",
        "이슈\n정밀도(P)",
        "이슈\n재현율(R)",
        "모순\nF1",
        "리스크\nF1",
    ]
    r3_vals_a = [
        (r3_a["missing"]["micro_f1"] or 0.0) * 100,
        (r3_a["issue"]["micro_f1"] or 0.0) * 100,
        (r3_a["issue"]["micro_p"] or 0.0) * 100,
        (r3_a["issue"]["micro_r"] or 0.0) * 100,
        (r3_a["contradiction"]["micro_f1"] or 0.0) * 100,
        (r3_a["risk"]["micro_f1"] or 0.0) * 100,
    ]
    r4_vals_a = [
        (r4_a["missing"]["micro_f1"] or 0.0) * 100,
        (r4_a["issue"]["micro_f1"] or 0.0) * 100,
        (r4_a["issue"]["micro_p"] or 0.0) * 100,
        (r4_a["issue"]["micro_r"] or 0.0) * 100,
        (r4_a["contradiction"]["micro_f1"] or 0.0) * 100,
        (r4_a["risk"]["micro_f1"] or 0.0) * 100,
    ]
    xa = np.arange(len(labels_a))
    w = 0.35
    b1 = ax1.bar(xa - w / 2 - 0.01, r3_vals_a, w, label="수정 전 r3 (42676be)", color="#94A3B8")
    b2 = ax1.bar(xa + w / 2 + 0.01, r4_vals_a, w, label="수정 후 r4 (8367266, PR #15)", color="#2563EB")
    for bars in (b1, b2):
        for bar in bars:
            val = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontsize=7.2)
    ax1.set_xticks(xa)
    ax1.set_xticklabels(labels_a, fontsize=8.5)
    ax1.set_ylim(0, 114)
    ax1.set_ylabel("점수 (%)", fontsize=9.5)
    ax1.set_title("Track A (단일 턴 2종 · 각 6회) 성능", fontsize=10.5, fontweight="bold", pad=28)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, fontsize=7.8)

    # Panel 2: Track B Quality & Consistency (%)
    labels_b = [
        "문맥 유지율\n(T4 3섹션 수정)",
        "기획 완성도\n(/10 %)",
        "비환각률\n(Stale 0)",
        "질문 비중복률\n(1-Dup)",
        "정상 0-FP\n통과율",
    ]
    r3_vals_b = [
        (r3_b["ctx_micro"] or 0.0) * 100,
        (r3_b["completeness_mean"] / 10.0) * 100,
        (1.0 - (r3_b["hal_rate"] or 0.0)) * 100,
        (1.0 - (r3_b["dup_rate"] or 0.0)) * 100,
        (r3_b["normal_zero_fp_runs"] / max(1, r3_b["normal_total_runs"])) * 100,
    ]
    r4_vals_b = [
        (r4_b["ctx_micro"] or 0.0) * 100,
        (r4_b["completeness_mean"] / 10.0) * 100,
        (1.0 - (r4_b["hal_rate"] or 0.0)) * 100,
        (1.0 - (r4_b["dup_rate"] or 0.0)) * 100,
        (r4_b["normal_zero_fp_runs"] / max(1, r4_b["normal_total_runs"])) * 100,
    ]
    xb = np.arange(len(labels_b))
    b3 = ax2.bar(xb - w / 2 - 0.01, r3_vals_b, w, label="수정 전 r3 (42676be)", color="#94A3B8")
    b4 = ax2.bar(xb + w / 2 + 0.01, r4_vals_b, w, label="수정 후 r4 (8367266, PR #15)", color="#0D9488")
    for bars in (b3, b4):
        for bar in bars:
            val = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontsize=7.2)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels_b, fontsize=8.2)
    ax2.set_ylim(0, 114)
    ax2.set_ylabel("백분율 (%)", fontsize=9.5)
    ax2.set_title("Track B (멀티 턴 1종 · 각 3회) 품질", fontsize=10.5, fontweight="bold", pad=28)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, fontsize=7.8)

    # Panel 3: False Positive & Error Count Reduction (lower is better)
    labels_c = [
        "Track A\n이슈 FP",
        "Track B\n정상 FP",
        "Critic MISSING\n발생 수(A+B)",
        "이슈 미탐 태그\n(CONTRA_FAIL)",
        "누락 실패 태그\n(MISSING_FAIL)",
    ]
    r3_vals_c = [
        r3_a["issue"]["fp_sum"],
        r3_b["normal_issue_fp"],
        r3_critic_missing,
        r3_a["tag_counts"]["CONTRADICTION_FAIL"] + r3_b["tag_counts"]["CONTRADICTION_FAIL"],
        r3_a["tag_counts"]["MISSING_FAIL"] + r3_b["tag_counts"]["MISSING_FAIL"],
    ]
    r4_vals_c = [
        r4_a["issue"]["fp_sum"],
        r4_b["normal_issue_fp"],
        r4_critic_missing,
        r4_a["tag_counts"]["CONTRADICTION_FAIL"] + r4_b["tag_counts"]["CONTRADICTION_FAIL"],
        r4_a["tag_counts"]["MISSING_FAIL"] + r4_b["tag_counts"]["MISSING_FAIL"],
    ]
    xc = np.arange(len(labels_c))
    b5 = ax3.bar(xc - w / 2 - 0.01, r3_vals_c, w, label="수정 전 r3 (42676be)", color="#F59E0B", alpha=0.85)
    b6 = ax3.bar(xc + w / 2 + 0.01, r4_vals_c, w, label="수정 후 r4 (8367266, PR #15)", color="#16A34A", alpha=0.90)
    for bars in (b5, b6):
        for bar in bars:
            val = int(round(bar.get_height()))
            ax3.text(bar.get_x() + bar.get_width() / 2, val + 0.25, f"{val}건", ha="center", va="bottom", fontsize=7.8)
    ax3.set_xticks(xc)
    ax3.set_xticklabels(labels_c, fontsize=8.0)
    ax3.set_ylim(0, max(max(r3_vals_c), max(r4_vals_c)) + 3)
    ax3.set_ylabel("발생 건수 (낮을수록 우수)", fontsize=9.5)
    ax3.set_title("오탐(FP) 및 오류 감소 효과 (A+B 9회)", fontsize=10.5, fontweight="bold", pad=28)
    ax3.grid(axis="y", linestyle="--", alpha=0.35)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    ax3.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, fontsize=7.8)

    fig.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)


def _build_holdout_report_md(
    title: str,
    run_dir: Path,
    df: pd.DataFrame,
    logs: list[dict[str, Any]],
    bk: dict[str, Any],
    cfg: dict[str, Any],
    r3_a: dict[str, Any],
    r3_b: dict[str, Any],
    r4_a: dict[str, Any],
    r4_b: dict[str, Any],
) -> str:
    lines: list[str] = []
    lines.append(f"# {title} (`{run_dir.name}`)")
    lines.append("")
    lines.append("## 1. Run Overview")
    lines.append(f"- Model: `{bk.get('model_id')}` (reasoning_effort=`{bk.get('reasoning_effort')}`)")
    lines.append(f"- Prompt source: `{cfg.get('prompts_dir')}`")
    lines.append(f"- Total runs: `{len(df)}` / Total LLM calls: `{len(logs)}`")
    lines.append(f"- Total cost: `\\${bk.get('cumulative_cost_usd', 0.0):.6f}` (budget_stopped=`{bk.get('budget_stopped')}`)")
    lines.append("")

    lines.append("## 2. Track A (`single_turn`, 6 runs): r3 (`42676be`) vs r4 (`8367266`)")
    lines.append("")
    lines.append("| Metric | 수정 전 r3 (`42676be`) | 수정 후 r4 (`8367266`) |")
    lines.append("| --- | :---: | :---: |")

    def row_a(name: str, getter) -> str:
        return f"| {name} | {getter(r3_a)} | {getter(r4_a)} |"

    lines.append(row_a("Missing Micro P / R / F1", lambda m: f"{_fmt_pct(m['missing']['micro_p'])} / {_fmt_pct(m['missing']['micro_r'])} / **{_fmt_pct(m['missing']['micro_f1'])}**"))
    lines.append(row_a("Missing TP / FP / GT", lambda m: f"{m['missing']['tp_sum']} / {m['missing']['fp_sum']} / {m['missing']['gt_sum']}"))
    lines.append(row_a("Issue Micro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['micro_p'])} / {_fmt_pct(m['issue']['micro_r'])} / **{_fmt_pct(m['issue']['micro_f1'])}**"))
    lines.append(row_a("Issue Macro P / R / F1", lambda m: f"{_fmt_pct(m['issue']['macro_p'])} / {_fmt_pct(m['issue']['macro_r'])} / {_fmt_pct(m['issue']['macro_f1'])}"))
    lines.append(row_a("Issue TP / FP / GT", lambda m: f"{m['issue']['tp_sum']} / {m['issue']['fp_sum']} / {m['issue']['gt_sum']}"))
    lines.append(row_a("Contradiction Micro P / R / F1", lambda m: f"{_fmt_pct(m['contradiction']['micro_p'])} / {_fmt_pct(m['contradiction']['micro_r'])} / **{_fmt_pct(m['contradiction']['micro_f1'])}**"))
    lines.append(row_a("Risk Micro P / R / F1", lambda m: f"{_fmt_pct(m['risk']['micro_p'])} / {_fmt_pct(m['risk']['micro_r'])} / **{_fmt_pct(m['risk']['micro_f1'])}**"))
    lines.append(row_a("Context Retention (Micro)", lambda m: f"{_fmt_pct(m['ctx_micro'])} ({m['ctx_kept_sum']}/{m['ctx_gt_sum']})"))
    lines.append(row_a("Input Fidelity (0~1)", lambda m: m["input_fidelity_mean_sd"]))
    lines.append(row_a("Partial Accuracy (0~1)", lambda m: m["partial_acc_mean_sd"]))
    lines.append(row_a("Rule Violation (calls / items)", lambda m: f"{m['rule_viol_calls']} / {m['rule_viol_items']}"))
    lines.append(row_a("Call Latency Mean / p95 (ms)", lambda m: f"{m['call_lat_mean_ms']:.0f} / {m['call_lat_p95_ms']:.0f}"))
    lines.append(row_a("Total Cost (USD)", lambda m: f"\\${m['cost_usd']:.6f}"))
    lines.append("")

    lines.append("## 3. Track B (`multi_turn`, 3 runs): r3 (`42676be`) vs r4 (`8367266`)")
    lines.append("")
    lines.append("| Metric | 수정 전 r3 (`42676be`) | 수정 후 r4 (`8367266`) |")
    lines.append("| --- | :---: | :---: |")

    def row_b(name: str, getter) -> str:
        return f"| {name} | {getter(r3_b)} | {getter(r4_b)} |"

    lines.append(row_b("Normal (`holdout_03`) T6 Issue FP", lambda m: f"{m['normal_issue_fp']} (0-FP: {m['normal_zero_fp_runs']}/{m['normal_total_runs']})"))
    lines.append(row_b("Context Retention (Micro)", lambda m: f"{_fmt_pct(m['ctx_micro'])} ({m['ctx_kept_sum']}/{m['ctx_gt_sum']})"))
    lines.append(row_b("Hallucination Rate", lambda m: f"{_fmt_pct(m['hal_rate'])} ({m['hal_sum']}/{m['spec_sum']})"))
    lines.append(row_b("Duplicate Question Rate", lambda m: f"{_fmt_pct(m['dup_rate'])} ({m['dup_sum']}/{m['valid_q_sum']})"))
    lines.append(row_b("Plan Completeness (0~10)", lambda m: m["completeness_mean_sd"]))
    lines.append(row_b("Rule Violation (calls / items)", lambda m: f"{m['rule_viol_calls']} / {m['rule_viol_items']}"))
    lines.append(row_b("Call Latency Mean / p95 (ms)", lambda m: f"{m['call_lat_mean_ms']:.0f} / {m['call_lat_p95_ms']:.0f}"))
    lines.append(row_b("Run Total Latency Mean±SD (ms)", lambda m: m["run_lat_mean_sd_ms"]))
    lines.append(row_b("Total Cost (USD)", lambda m: f"\\${m['cost_usd']:.6f}"))
    lines.append("")

    lines.append(f"### 3.1 `{HOLDOUT_NORMAL_SCENARIO}` Evaluator Self-Check (this run)")
    lines.append("")
    lines.append("| Blind Label | Repeat | Manual Completeness (/10) | Evaluator Score (/10) | Weak Sections (<1.0) |")
    lines.append("| --- | :---: | :---: | :---: | --- |")
    h03_df = df[df["scenario_id"] == HOLDOUT_NORMAL_SCENARIO].sort_values("repeat_index")
    for _, row in h03_df.iterrows():
        rep = int(row["repeat_index"])
        ev_logs = [
            r for r in logs
            if r.get("scenario_id") == HOLDOUT_NORMAL_SCENARIO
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

    lines.append("## 4. Error Tags Comparison (Before r3 vs After r4)")
    lines.append("")
    lines.append("| Track | Round | Runs | " + " | ".join(ERROR_TAGS_ORDER) + " |")
    lines.append("| --- | --- | :---: | " + " | ".join([":---:"] * len(ERROR_TAGS_ORDER)) + " |")
    for t_label, r3_m, r4_m in [("Track A", r3_a, r4_a), ("Track B", r3_b, r4_b)]:
        lines.append(f"| {t_label} | 수정 전 r3 (42676be) | {r3_m['n_runs']} | " + " | ".join(str(r3_m["tag_counts"][t]) for t in ERROR_TAGS_ORDER) + " |")
        lines.append(f"| {t_label} | 수정 후 r4 (8367266) | {r4_m['n_runs']} | " + " | ".join(str(r4_m["tag_counts"][t]) for t in ERROR_TAGS_ORDER) + " |")
    lines.append("")

    lines.append("## 5. Per-Scenario Summary (this run)")
    lines.append("")
    lines.append("| Scenario | Track | Missing Micro F1 | Issue Micro F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |")
    lines.append("| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |")
    for scen in sorted(df["scenario_id"].unique()):
        sv = df[df["scenario_id"] == scen]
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

    lines.append("## 6. Case Inventory (this run)")
    lines.append("")
    lines.append("| Blind Label | Scenario | Rep | Tags | Notes |")
    lines.append("| --- | --- | :---: | --- | --- |")
    for _, row in df.sort_values(["scenario_id", "repeat_index"]).iterrows():
        t = str(row["error_tags"]) if pd.notna(row["error_tags"]) and str(row["error_tags"]).strip() else "-"
        note = str(row["notes"]).replace("|", "/")
        lines.append(f"| {row['blind_label']} | `{row['scenario_id']}` | {int(row['repeat_index'])} | `{t}` | {note} |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare r3 (42676be) vs r4 (8367266) on unseen holdout scenarios.")
    parser.add_argument("--r3-dir", type=Path, default=Path("results/experiments/run_20261212_holdout_r3_v4"))
    parser.add_argument("--r4-dir", type=Path, default=Path("results/experiments/run_20261212_holdout_r4_v4"))
    parser.add_argument("--chart-path", type=Path, default=Path("results/reports/charts/holdout_r3_vs_r4_comparison.png"))
    args = parser.parse_args()

    r3_df, r3_logs, r3_bk, r3_cfg = _load_and_unblind(args.r3_dir)
    r4_df, r4_logs, r4_bk, r4_cfg = _load_and_unblind(args.r4_dir)

    r3_a, r3_b = _extract_holdout_metrics(r3_df, r3_logs)
    r4_a, r4_b = _extract_holdout_metrics(r4_df, r4_logs)

    r3_critic_missing = _count_missing_type_fp(r3_logs)
    r4_critic_missing = _count_missing_type_fp(r4_logs)

    _make_holdout_chart(args.chart_path, r3_a, r3_b, r4_a, r4_b, r3_critic_missing, r4_critic_missing)

    r3_report = _build_holdout_report_md(
        "IDEON Holdout 검증 집계 — 수정 전 r3(`42676be`)",
        args.r3_dir, r3_df, r3_logs, r3_bk, r3_cfg, r3_a, r3_b, r4_a, r4_b,
    )
    r4_report = _build_holdout_report_md(
        "IDEON Holdout 검증 집계 — 수정 후 r4(`8367266`, PR #15)",
        args.r4_dir, r4_df, r4_logs, r4_bk, r4_cfg, r3_a, r3_b, r4_a, r4_b,
    )
    (args.r3_dir / "report.md").write_text(r3_report, encoding="utf-8")
    (args.r4_dir / "report.md").write_text(r4_report, encoding="utf-8")

    print(f"[OK] Reports written: {args.r3_dir / 'report.md'}, {args.r4_dir / 'report.md'}")
    print(f"[OK] Chart written ({args.chart_path.stat().st_size} bytes): {args.chart_path}")
    print(json.dumps({
        "critic_missing_count": {"r3": r3_critic_missing, "r4": r4_critic_missing},
        "track_a": {"r3": r3_a, "r4": r4_a},
        "track_b": {"r3": r3_b, "r4": r4_b},
    }, ensure_ascii=False, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
