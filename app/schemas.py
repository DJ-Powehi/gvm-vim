from typing import List, Optional, Literal, Dict, Any
from pydantic import BaseModel, Field


# ---------- Core Shared ----------

class Point(BaseModel):
    lat: float
    lon: float


class WeeklyPlanItem(BaseModel):
    day: Literal["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    session_type: Literal["easy", "tempo", "intervals", "long"]
    target_distance_km: float
    notes: Optional[str] = None


class WeeklyPlan(BaseModel):
    items: List[WeeklyPlanItem]


# ---------- Onboarding ----------

class OnboardingProfileIn(BaseModel):
    goal: Literal["health", "5k", "10k", "21k", "42k", "weight_loss", "routine"]
    level: Literal["beginner", "intermediate", "advanced"]
    comfort_distance_km: Literal["2-3", "4-6", "7-10", "10-15", "16+"]
    avg_pace_min_per_km_selfreport: Optional[float] = Field(default=None, description="Minutes per km")
    available_days: List[Literal["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]]
    preferred_window: Literal["dawn", "morning", "lunch", "afternoon", "night"]
    surface_pref: List[Literal["parks", "cycleways", "residential", "treadmill"]] = []
    grade_preference: Literal["avoid", "neutral", "like_hills"] = "neutral"
    route_radius_km: float = 5.0
    home_location: Optional[Point] = None
    recent_injury: Literal["none", "knee", "shin", "ankle_foot", "hip", "other"] = "none"
    safety_mode: bool = True

    # Optional advanced
    age: Optional[int] = None
    weight_kg: Optional[float] = None
    height_cm: Optional[float] = None
    hr_rest: Optional[int] = None
    hr_max_known: Optional[int] = None
    medical_flags: Optional[List[str]] = None
    longest_recent_km: Optional[float] = None
    pb_5k: Optional[float] = None
    pb_10k: Optional[float] = None
    pb_21k: Optional[float] = None
    pb_42k: Optional[float] = None
    has_coach: Optional[bool] = None
    sessions_per_week_target: Optional[int] = None
    workout_likes: Optional[List[str]] = None
    quality_venue_pref: Optional[str] = None
    footstrike: Optional[str] = None
    shoe_model: Optional[str] = None
    shoe_mileage_km: Optional[float] = None
    avoid_dark: Optional[bool] = None
    avoid_high_speed_roads: Optional[bool] = None
    heat_sensitivity: Optional[Literal["low", "medium", "high"]] = None
    env_alerts: Optional[bool] = None
    audio_coach_pref: Optional[bool] = None
    safety_reports_optin: Optional[bool] = None
    beacon_optin: Optional[bool] = None
    blackout_hours: Optional[List[str]] = None
    integrations: Optional[List[str]] = None
    bg_location_optin: Optional[bool] = None
    notif_prefs: Optional[List[str]] = None

    # Start/finish preferences
    start_type: Optional[Literal["home", "work_gym", "park_cycleway", "other"]] = None
    start_point: Optional[Point] = None
    finish_type: Optional[Literal["same", "different", "park_cycleway", "track"]] = None
    finish_point: Optional[Point] = None
    route_shape_pref: Optional[Literal["loop", "out_and_back", "a_to_b"]] = None
    few_crossings: Optional[bool] = None
    prefer_parks: Optional[bool] = None
    amenities_required: Optional[List[Literal["water", "bathroom"]]] = None
    needs_same_start: Optional[bool] = None


class OnboardingProfileOut(BaseModel):
    user_id: str
    weekly_plan: WeeklyPlan
    invite_run_test: bool = True


# ---------- Run Test ----------

class RunTestScheduleIn(BaseModel):
    user_id: str
    when_ts: Optional[str] = None


class RunTestScheduleOut(BaseModel):
    user_id: str
    scheduled: bool
    tips: List[str]


class RunTestFinishIn(BaseModel):
    user_id: str
    distance_m_in_6min: float
    elevation_gain_m: float = 0.0
    pct_time_over_4pct_grade: float = 0.0
    rpe: Optional[int] = None
    hr_avg: Optional[int] = None
    cadence: Optional[int] = None
    gps_quality: Optional[Literal["poor", "fair", "good"]] = None


class Zones(BaseModel):
    z1_min_per_km: float
    z2_min_per_km: float
    z3_min_per_km: float
    z4_min_per_km: float


class RunTestFinishOut(BaseModel):
    user_id: str
    pace_5k_min_per_km: float
    zones: Zones
    hill_tolerance: Literal["good", "low"]


# ---------- Routes ----------

class RouteQuery(BaseModel):
    session_type: Literal["easy", "tempo", "intervals", "long"]
    origin: Point
    radius_km: float = 5.0
    shape: Literal["loop", "out_and_back", "a_to_b"] = "loop"
    start_point: Optional[Point] = None
    finish_point: Optional[Point] = None
    safety_mode: bool = True


class RouteWhy(BaseModel):
    illuminated_pct: Optional[int] = None
    in_parks_pct: Optional[int] = None
    crossings_count: Optional[int] = None
    elevation_gain_m: Optional[float] = None
    notes: Optional[str] = None


class RouteCard(BaseModel):
    id: str
    name: Literal["Plano", "Equilíbrio", "Subida"]
    distance_km: float
    elevation_gain_m: float
    safety_score: Optional[float] = None
    polyline: str
    form: Literal["loop", "out_and_back", "a_to_b"]
    why: RouteWhy
    tags: List[str] = []


class RoutesResponse(BaseModel):
    items: List[RouteCard]


# ---------- Runs ----------

class RunFinishIn(BaseModel):
    user_id: str
    route_id: Optional[str] = None
    dist_m: float
    dur_s: float
    rpe: int
    safe_rating: int
    detours: Optional[int] = 0
    stops: Optional[int] = 0
    notes: Optional[str] = None


class RunFinishOut(BaseModel):
    user_id: str
    plan_adjustment: Literal["increase_5pct_or_add_short_tempo", "decrease_5_10pct_and_swap_to_easy", "maintain"]
    message: str


# ---------- Gamification ----------

class GamificationWeeklyOut(BaseModel):
    user_id: str
    weekly_points: int
    streak_days: int
    missions: List[str]
    challenge: Optional[str] = None
    league: Literal["Bronze", "Prata", "Ouro"]

