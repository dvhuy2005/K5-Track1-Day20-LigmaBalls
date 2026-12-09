"""Render an aggregate-only dashboard from metrics.json.

Run: python work/dashboard/render_dashboard.py
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


HERE = Path(__file__).resolve().parent
m = json.loads((HERE / "metrics.json").read_text(encoding="utf-8"))

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
fig = plt.figure(figsize=(16, 13), facecolor="#f4f7fc")
fig.text(0.06, 0.965, "PRECLASS  |  PRODUCT METRICS", fontsize=23, weight="bold", color="#172b4d")
fig.text(0.06, 0.934, "17–30 Nov 2026  •  student cohorts only  •  descriptive signals, not proof of learning", fontsize=11, color="#51627c")

cards = [
    ("Active learners", f"{m['active_any_event_students']:,}", f"of {m['student_accounts']:,} student accounts"),
    ("Video coverage ≥80%", f"{m['video_80pct_rate_per_opened_pair_pct']:.1f}%", f"{m['video_80pct_unique_coverage_pairs']:,}/{m['video_opened_pairs']:,} opened learner-video pairs"),
    ("AI chat users", f"{m['chat_any_rate_per_active_pct']:.1f}%", f"{m['chat_any_users']}/{m['active_any_event_students']} active learners"),
    ("Notebook writers", f"{m['notebook_writer_rate_per_active_pct']:.1f}%", f"{m['notebook_writers']}/{m['active_any_event_students']} active learners"),
    ("Next-week return", f"{m['next_calendar_week_retention_pct']:.1f}%", f"{m['next_calendar_week_retained']}/{m['next_calendar_week_eligible']} eligible learners"),
    ("Self-authored AI chat", f"{m['chat_self_authored_8plus_rate_per_active_pct']:.1f}%", f"{m['chat_self_authored_8plus_users']}/{m['active_any_event_students']} active learners"),
]
fig.text(0.06, 0.90, "A  |  Executive overview", fontsize=15, weight="bold", color="#172b4d")
for i, (title, value, desc) in enumerate(cards):
    col, row = i % 3, i // 3
    x, y = 0.06 + col * 0.31, 0.745 - row * 0.15
    fig.patches.append(FancyBboxPatch((x, y), 0.28, 0.125, boxstyle="round,pad=0.006,rounding_size=0.012", transform=fig.transFigure, facecolor="white", edgecolor="#dce5f1"))
    fig.text(x + 0.015, y + 0.089, title, fontsize=10, color="#51627c")
    fig.text(x + 0.015, y + 0.044, value, fontsize=26, weight="bold", color="#165dba")
    fig.text(x + 0.015, y + 0.013, desc, fontsize=8.4, color="#51627c")

fig.text(0.06, 0.55, "B  |  Feature signals", fontsize=15, weight="bold", color="#172b4d")
ax1 = fig.add_axes([0.15, 0.36, 0.32, 0.15], facecolor="white")
labels = ["Video ≥80%", "AI chat", "Notebook open", "Notebook write"]
vals = [m["video_80pct_rate_per_opened_pair_pct"], m["chat_any_rate_per_active_pct"], m["notebook_open_rate_per_active_pct"], m["notebook_writer_rate_per_active_pct"]]
ax1.barh(labels[::-1], vals[::-1], color=["#7e57c2", "#21a179", "#f09a42", "#2f75ce"][::-1])
ax1.set_xlim(0, 70)
ax1.set_xlabel("Percent; denominators differ, see labels below", fontsize=9)
for bar in ax1.patches:
    ax1.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2, f"{bar.get_width():.1f}%", va="center", fontsize=9)
for side in ["top", "right", "left"]:
    ax1.spines[side].set_visible(False)
fig.text(0.07, 0.32, "Video: opened learner-video pairs; other rows: active learners.", fontsize=8.5, color="#51627c")

ax2 = fig.add_axes([0.58, 0.36, 0.35, 0.15], facecolor="white")
weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
ax2.bar(weekdays, m["active_person_days_by_weekday_mon_to_sun"], color="#2f75ce")
ax2.set_ylabel("Active person-days", fontsize=9)
ax2.set_title("When learners returned", fontsize=11)
for side in ["top", "right"]:
    ax2.spines[side].set_visible(False)

fig.text(0.06, 0.285, "C  |  Segments by active days", fontsize=15, weight="bold", color="#172b4d")
ax3 = fig.add_axes([0.1, 0.09, 0.78, 0.16], facecolor="white")
segments = m["segments_by_active_days"]
names = ["1 day", "2–3 days", "4+ days"]
keys = ["one_day", "two_to_three_days", "four_plus_days"]
x = range(3)
w = 0.23
for offset, key, color, name in [(-w, "video_80pct_people_pct", "#2f75ce", "Video ≥80%"), (0, "chat_self_authored_8plus_people_pct", "#21a179", "Self-authored AI"), (w, "notebook_writers_pct", "#f09a42", "Notebook written")]:
    ax3.bar([i + offset for i in x], [segments[k][key] for k in keys], width=w, color=color, label=name)
ax3.set_xticks(list(x), [f"{label}\n(n={segments[key]['people']})" for label, key in zip(names, keys)])
ax3.set_ylim(0, 80)
ax3.set_ylabel("% within segment")
ax3.legend(loc="upper left", ncol=3, fontsize=9)
for side in ["top", "right"]:
    ax3.spines[side].set_visible(False)
fig.text(0.06, 0.035, "Caution: event logs show use, not whether a learner understood the lesson. Rules and source: work/compute_metrics.py.", fontsize=9, color="#51627c")
fig.savefig(HERE / "dashboard.png", dpi=160, facecolor=fig.get_facecolor())
print(HERE / "dashboard.png")
