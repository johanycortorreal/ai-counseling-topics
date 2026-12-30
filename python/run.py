"""Who brings counseling-type topics to AI, and is it for work?
Run: python python/run.py data/claude_ai.csv"""
import csv
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, PAPER = "#3b1d1a", "#7a5a52", "#fffdfb"
MONTHS = ["2026-08-01", "2026-09-01", "2026-10-01"]
# name: (category in the file, level, node)
GROUPS = {
    "community_and_social_service": ("soc_occupation", "1", "21"),
    "mental_health_counselors": ("soc_occupation", "0", "Mental Health Counselors"),
    "all_topics": ("overall", "0", "Overall"),
}
METRICS = ["pct", "use_case_personal_pct", "use_case_coursework_pct", "use_case_work_pct",
           "collaboration_bucket_augmentation_pct"]


def read(path):
    out = {g: {m: {} for m in MONTHS} for g in GROUPS}
    ranking = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if r["geo_id"] != "GLOBAL" or r["date_start"] not in MONTHS or r["metric_id"] not in METRICS:
                continue
            for g, (category, level, node) in GROUPS.items():
                if r["category_name"] == category and r["hierarchy_level"] == level \
                        and node in (r["node_name"], r["node_external_id"]):
                    out[g][r["date_start"]][r["metric_id"]] = round(float(r["value"]), 2)
            if r["date_start"] == MONTHS[-1] and r["category_name"] == "soc_occupation" and r["hierarchy_level"] == "1" \
                    and r["metric_id"] == "collaboration_bucket_augmentation_pct":
                ranking[r["node_name"]] = round(float(r["value"]), 2)
    out["augmentation_ranking_october"] = sorted(ranking.items(), key=lambda x: -x[1])
    return out


def draw(result, path):
    names = [("community_and_social_service", "Community and\nsocial service"),
             ("mental_health_counselors", "Mental health\ncounselor tasks"), ("all_topics", "All topics")]
    parts = [("use_case_personal_pct", "Personal", "#e3bdb4", INK), ("use_case_coursework_pct", "Coursework", "#b98277", INK),
             ("use_case_work_pct", "Work", "#8c3b3f", "white")]
    fig, ax = plt.subplots(figsize=(10, 4.9), facecolor=PAPER)
    ax.set_facecolor(PAPER)
    for y, (key, _) in enumerate(names):
        left = 0
        for metric, _, color, ink in parts:
            v = result[key][MONTHS[-1]][metric]
            ax.barh(y, v, left=left, color=color, height=.56, edgecolor=PAPER, linewidth=2)
            if v > 5:
                ax.text(left + v / 2, y, f"{v:.0f}%", ha="center", va="center", color=ink, fontsize=13, weight="bold")
            left += v
    x = 0
    for _, label, color, _ in parts:
        ax.text(x, -.62, "■", color=color, fontsize=13, va="center")
        ax.text(x + 3, -.62, label, color=INK, fontsize=11, va="center")
        x += 19
    ax.set_yticks(range(3), [n for _, n in names])
    ax.set_xticks([]), ax.set_xlim(0, 101), ax.set_ylim(2.45, -.8)
    ax.tick_params(length=0, colors=INK, labelsize=12)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(.03, .925, "People bring counseling topics to AI for themselves, rarely for work", color=INK, fontsize=16, weight="bold")
    fig.text(.03, .865, "Share of Claude conversations by use, October 2026, worldwide", color=MUTED, fontsize=11)
    fig.text(.03, .03, "One AI product. Topics are assigned by a model. Data: Anthropic Economic Index, CC-BY.", color=MUTED, fontsize=9.5)
    fig.subplots_adjust(left=.17, right=.97, top=.84, bottom=.09)
    fig.savefig(path, dpi=180, facecolor=PAPER)
    plt.close(fig)


if __name__ == "__main__":
    result = read(sys.argv[1])
    (ROOT / "data/results.json").write_text(json.dumps(result, indent=1) + "\n")
    draw(result, ROOT / "charts/use_by_topic.png")
    print(json.dumps(result, indent=1))
