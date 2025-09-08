from fastapi import APIRouter, HTTPException

from app.schemas import RunTestScheduleIn, RunTestScheduleOut, RunTestFinishIn, RunTestFinishOut, Zones
from app.deps import store
from app.services.run_test import compute_v6, v6_to_pace5k_min_per_km, zones_from_pace5k_min_per_km, hill_tolerance


router = APIRouter()


@router.post("/schedule", response_model=RunTestScheduleOut)
def schedule_run_test(payload: RunTestScheduleIn) -> RunTestScheduleOut:
    if payload.user_id not in store.users:
        raise HTTPException(status_code=404, detail="user not found")
    store.tests[payload.user_id] = {"scheduled": True, "when": payload.when_ts}
    return RunTestScheduleOut(user_id=payload.user_id, scheduled=True, tips=[
        "Aqueça por 5 minutos e faça 3 acelerações de 15s.",
        "Corra 6 minutos forte e constante (RPE 6–7/10).",
        "Na esteira use 1% de inclinação.",
    ])


@router.post("/finish", response_model=RunTestFinishOut)
def finish_run_test(payload: RunTestFinishIn) -> RunTestFinishOut:
    if payload.user_id not in store.users:
        raise HTTPException(status_code=404, detail="user not found")
    v6 = compute_v6(payload.distance_m_in_6min)
    pace5k = v6_to_pace5k_min_per_km(v6)
    z1, z2, z3, z4 = zones_from_pace5k_min_per_km(pace5k)
    ht = hill_tolerance(payload.pct_time_over_4pct_grade, payload.rpe if payload.rpe is not None else 7)
    store.users[payload.user_id]["zones"] = {
        "pace5k": pace5k,
        "z1": z1,
        "z2": z2,
        "z3": z3,
        "z4": z4,
        "hill_tolerance": ht,
    }
    return RunTestFinishOut(
        user_id=payload.user_id,
        pace_5k_min_per_km=round(pace5k, 2),
        zones=Zones(z1_min_per_km=round(z1, 2), z2_min_per_km=round(z2, 2), z3_min_per_km=round(z3, 2), z4_min_per_km=round(z4, 2)),
        hill_tolerance=ht,
    )
