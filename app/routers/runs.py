from statistics import median
from fastapi import APIRouter, HTTPException

from app.schemas import RunFinishIn, RunFinishOut
from app.deps import store
from app.services.planning import simple_plan_adjustment


router = APIRouter()


@router.post("/finish", response_model=RunFinishOut)
def finish_run(payload: RunFinishIn) -> RunFinishOut:
    if payload.user_id not in store.users:
        raise HTTPException(status_code=404, detail="user not found")
    runs_list = store.runs.setdefault(payload.user_id, [])
    runs_list.append(payload.model_dump())

    rpe_values = [r.get("rpe", 5) for r in runs_list[-5:]]
    rpe_med = median(rpe_values)
    # Simple pace delta proxy: assume predicted pace is dist/dur mean; compare last two runs
    if len(runs_list) >= 2:
        def pace_min_per_km(run):
            if run["dist_m"] <= 0: return 10.0
            pace_s = run["dur_s"] / (run["dist_m"] / 1000.0)
            return pace_s / 60.0
        last = pace_min_per_km(runs_list[-1])
        prev = pace_min_per_km(runs_list[-2])
        pace_delta = (prev - last) / prev if prev > 0 else 0.0
    else:
        pace_delta = 0.0

    adj = simple_plan_adjustment(rpe_median=rpe_med, pace_delta=pace_delta)
    messages = {
        "increase_5pct_or_add_short_tempo": "Ótimo! Podemos aumentar 5% o volume ou incluir um tempo curto.",
        "decrease_5_10pct_and_swap_to_easy": "Vamos aliviar 5–10% e trocar intervalos por fácil nesta semana.",
        "maintain": "Manter como está nesta semana.",
    }
    return RunFinishOut(user_id=payload.user_id, plan_adjustment=adj, message=messages[adj])
