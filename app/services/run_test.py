from typing import Tuple


def compute_v6(distance_m_in_6min: float) -> float:
    return distance_m_in_6min / 360.0


def v6_to_pace5k_min_per_km(v6_mps: float) -> float:
    v5k = 0.93 * v6_mps
    if v5k <= 0:
        return 8.0
    pace_s_per_km = 1000.0 / v5k
    return pace_s_per_km / 60.0


def zones_from_pace5k_min_per_km(pace5k: float) -> Tuple[float, float, float, float]:
    z1 = pace5k + 2.0
    z2 = pace5k + 1.25
    z3 = pace5k + 0.3
    z4 = max(pace5k - 0.25, pace5k * 0.9)
    return z1, z2, z3, z4


def hill_tolerance(pct_time_over_4pct: float, rpe: int | None) -> str:
    if pct_time_over_4pct >= 20.0 and (rpe is None or rpe <= 7):
        return "good"
    return "low"
