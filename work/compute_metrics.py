"""Reproducible, aggregate-only Preclass metrics for the Day 20 lab.

Run from the repository root: python work/compute_metrics.py
No message text or learner-level records are written to output files.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "work" / "dashboard"
START = pd.Timestamp("2026-11-17")
END = pd.Timestamp("2026-12-01")  # exclusive
STUDENT_GROUPS = {"AI20K Level 3-4", "AI20K Level 2", "3A", "3B", "2A", "2B"}


def read(number: str) -> pd.DataFrame:
    path = next(DATA.glob(f"{number}_*.csv"))
    return pd.read_csv(path, encoding="utf-8-sig", low_memory=False)


def dated(df: pd.DataFrame, column: str = "thoi_diem_vn") -> pd.DataFrame:
    result = df.copy()
    result[column] = pd.to_datetime(result[column], errors="coerce")
    return result


def in_window(df: pd.DataFrame, start: pd.Timestamp = START, end: pd.Timestamp = END) -> pd.DataFrame:
    return df.loc[df.thoi_diem_vn.ge(start) & df.thoi_diem_vn.lt(end)].copy()


def merge_seconds(items: list[tuple[float, float]], duration: float) -> float:
    intervals = []
    for left, right in items:
        left, right = max(0.0, min(float(left), duration)), max(0.0, min(float(right), duration))
        if right > left:
            intervals.append((left, right))
    intervals.sort()
    total = 0.0
    if not intervals:
        return total
    left, right = intervals[0]
    for a, b in intervals[1:]:
        if a <= right:
            right = max(right, b)
        else:
            total += right - left
            left, right = a, b
    return total + right - left


def parse_segments(value: object) -> list[tuple[float, float]]:
    if pd.isna(value):
        return []
    parsed = []
    for chunk in str(value).split(";"):
        try:
            a, b = chunk.strip().split("-", 1)
            parsed.append((float(a), float(b)))
        except ValueError:
            continue
    return parsed


def active_days(*frames: pd.DataFrame) -> dict[str, set]:
    days: dict[str, set] = defaultdict(set)
    for frame in frames:
        for user, time in frame[["ma_hv", "thoi_diem_vn"]].itertuples(index=False, name=None):
            if pd.notna(time):
                days[user].add(time.date())
    return days


def following_week_return(days: dict[str, set]) -> tuple[int, int]:
    eligible = returned = 0
    end_date = (END - pd.Timedelta(days=1)).date()
    for user_days in days.values():
        first = min(user_days)
        week_start = first - timedelta(days=first.weekday())
        next_start = week_start + timedelta(days=7)
        if next_start + timedelta(days=6) > end_date:
            continue  # do not count cohorts without a full observation week
        eligible += 1
        returned += any(next_start <= day < next_start + timedelta(days=7) for day in user_days)
    return returned, eligible


def main() -> None:
    learners = read("01")
    sessions = dated(read("02"))
    videos = read("03")
    video_events = dated(read("04"))
    chat = dated(read("05"))
    notebook_entries = read("07")
    notebook_events = dated(read("08"))

    students = set(learners.loc[learners.nhom_lop.isin(STUDENT_GROUPS), "ma_hv"])
    excluded = learners.loc[~learners.ma_hv.isin(students), "nhom_lop"].fillna("(không ghi)").value_counts().to_dict()
    all_accounts = set(learners.ma_hv)

    sessions_all = in_window(sessions)
    v_all = in_window(video_events)
    chat_all = in_window(chat)
    notebook_all = in_window(notebook_events)
    frames = [frame.loc[frame.ma_hv.isin(students)].copy() for frame in (sessions_all, v_all, chat_all, notebook_all)]
    s, v, c, n = frames

    active_all = set(pd.concat([frame.ma_hv for frame in (sessions_all, v_all, chat_all, notebook_all)])) & all_accounts
    active = set(pd.concat([frame.ma_hv for frame in frames]))
    session_active = set(s.loc[s.su_kien.eq("session_started"), "ma_hv"])
    session_counts = s.loc[s.su_kien.eq("session_started"), "ma_hv"].value_counts()
    chat_active = set(c.ma_hv)
    chat_only = chat_active - session_active - set(v.ma_hv) - set(n.ma_hv)

    duration = videos.set_index("video").do_dai_giay.to_dict()
    opened = set(map(tuple, v.loc[v.su_kien.eq("video_opened"), ["ma_hv", "video"]].itertuples(index=False, name=None)))
    ended = set(map(tuple, v.loc[v.su_kien.eq("video_ended"), ["ma_hv", "video"]].itertuples(index=False, name=None)))
    segments: dict[tuple[str, str], list[tuple[float, float]]] = defaultdict(list)
    for user, video, raw in v.loc[v.su_kien.eq("video_segments_flushed"), ["ma_hv", "video", "cac_doan_da_xem"]].itertuples(index=False, name=None):
        segments[(user, video)].extend(parse_segments(raw))
    coverage: dict[tuple[str, str], float] = {}
    for pair in opened | set(segments):
        length = duration.get(pair[1])
        if pd.notna(length) and length and length > 0:
            coverage[pair] = merge_seconds(segments.get(pair, []), float(length)) / float(length)
    completed = {pair for pair, ratio in coverage.items() if ratio >= 0.8}
    completed_people = {user for user, _ in completed}

    entry_window = notebook_entries.copy()
    entry_window["cap_nhat_luc_vn"] = pd.to_datetime(entry_window.cap_nhat_luc_vn, errors="coerce")
    entry_window = entry_window.loc[entry_window.ma_hv.isin(students) & entry_window.cap_nhat_luc_vn.ge(START) & entry_window.cap_nhat_luc_vn.lt(END)]
    notebook_openers = set(n.loc[n.su_kien.eq("so_hieu_bai_opened"), "ma_hv"])
    notebook_writers = set(entry_window.ma_hv)
    notebook_rewriters = set(entry_window.loc[entry_window.so_lan_nho_nhan_xet.fillna(0).ge(2), "ma_hv"])

    # Count only questions clearly self-authored; the two built-in buttons auto-fill these prefixes.
    text = c.cau_hoc_vien_viet.fillna("").astype(str).str.strip().str.casefold()
    button = text.str.startswith("giải thích giúp mình đoạn này trong bài giảng:") | text.str.startswith("vì sao mình chọn sai câu này?")
    substantive = c.loc[~button & text.str.len().ge(8)]
    authored_users = set(substantive.ma_hv)

    days = active_days(*frames)
    week_returned, week_eligible = following_week_return(days)
    weekday_counts = Counter(day.weekday() for user_days in days.values() for day in user_days)
    # Segment by active days only, then compare features not used in the segment rule.
    segment_members = {
        "one_day": {user for user, user_days in days.items() if len(user_days) == 1},
        "two_to_three_days": {user for user, user_days in days.items() if 2 <= len(user_days) <= 3},
        "four_plus_days": {user for user, user_days in days.items() if len(user_days) >= 4},
    }
    segments_summary = {}
    for name, members in segment_members.items():
        segments_summary[name] = {
            "people": len(members),
            "pct_of_active": round(100 * len(members) / len(active), 2) if active else None,
            "video_80pct_people": len(members & completed_people),
            "video_80pct_people_pct": round(100 * len(members & completed_people) / len(members), 2) if members else None,
            "chat_self_authored_8plus_people": len(members & authored_users),
            "chat_self_authored_8plus_people_pct": round(100 * len(members & authored_users) / len(members), 2) if members else None,
            "notebook_writers": len(members & notebook_writers),
            "notebook_writers_pct": round(100 * len(members & notebook_writers) / len(members), 2) if members else None,
        }

    summary = {
        "window": "2026-11-17 to 2026-11-30 inclusive; all event sources available",
        "student_group_rule": sorted(STUDENT_GROUPS),
        "all_accounts": len(all_accounts),
        "student_accounts": len(students),
        "excluded_by_group": excluded,
        "active_any_event_all_accounts": len(active_all),
        "active_any_event_students": len(active),
        "active_session_students": len(session_active),
        "people_with_2plus_session_starts": int(session_counts.ge(2).sum()),
        "chat_only_without_session_video_notebook": len(chat_only),
        "video_opened_pairs": len(opened),
        "video_ended_pairs": len(ended & opened),
        "video_pairs_with_known_duration_and_segments": len(coverage),
        "video_80pct_unique_coverage_pairs": len(completed & opened),
        "video_80pct_unique_coverage_people": len(completed_people),
        "video_80pct_rate_per_opened_pair_pct": round(100 * len(completed & opened) / len(opened), 2) if opened else None,
        "video_ended_rate_per_opened_pair_pct": round(100 * len(ended & opened) / len(opened), 2) if opened else None,
        "notebook_openers": len(notebook_openers),
        "notebook_writers": len(notebook_writers),
        "notebook_rewriters_2plus_feedback": len(notebook_rewriters),
        "notebook_writer_rate_per_active_pct": round(100 * len(notebook_writers) / len(active), 2) if active else None,
        "notebook_open_rate_per_active_pct": round(100 * len(notebook_openers) / len(active), 2) if active else None,
        "chat_any_users": len(chat_active),
        "chat_self_authored_8plus_users": len(authored_users),
        "chat_any_rate_per_active_pct": round(100 * len(chat_active) / len(active), 2) if active else None,
        "chat_self_authored_8plus_rate_per_active_pct": round(100 * len(authored_users) / len(active), 2) if active else None,
        "chat_auto_button_messages": int(button.sum()),
        "chat_total_messages": len(c),
        "next_calendar_week_retained": week_returned,
        "next_calendar_week_eligible": week_eligible,
        "next_calendar_week_retention_pct": round(100 * week_returned / week_eligible, 2) if week_eligible else None,
        "active_person_days_by_weekday_mon_to_sun": [weekday_counts[i] for i in range(7)],
        "segments_by_active_days": segments_summary,
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "metrics.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
