from typing import List
from app.schemas import WeeklyPlan, WeeklyPlanItem


def generate_weekly_plan(level: str, available_days: List[str]) -> WeeklyPlan:
    days_sorted = [
        d for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] if d in set(available_days)
    ]
    if not days_sorted:
        days_sorted = ["Tue", "Thu", "Sat"]

    # Simple template: 3–5 sessions depending on availability
    num_sessions = min(5, max(3, len(days_sorted)))
    selected_days = days_sorted[:num_sessions]

    items: List[WeeklyPlanItem] = []
    for idx, day in enumerate(selected_days):
        if num_sessions == 3:
            session_type = ["easy", "tempo", "long"][idx]
        elif num_sessions == 4:
            session_type = ["easy", "tempo", "easy", "long"][idx]
        else:
            session_type = ["easy", "tempo", "easy", "intervals", "long"][idx]

        base_dist = 4.0 if level == "beginner" else (6.0 if level == "intermediate" else 8.0)
        if session_type == "long":
            target = base_dist * (2.0 if level != "beginner" else 1.75)
        elif session_type in ("tempo", "intervals"):
            target = base_dist * 1.25
        else:
            target = base_dist

        items.append(
            WeeklyPlanItem(
                day=day,
                session_type=session_type,
                target_distance_km=round(target, 1),
            )
        )

    return WeeklyPlan(items=items)


def simple_plan_adjustment(rpe_median: float, pace_delta: float) -> str:
    if rpe_median <= 3 and pace_delta >= 0.03:
        return "increase_5pct_or_add_short_tempo"
    if rpe_median >= 7 or pace_delta <= -0.03:
        return "decrease_5_10pct_and_swap_to_easy"
    return "maintain"
