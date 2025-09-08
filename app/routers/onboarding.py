import uuid
from fastapi import APIRouter

from app.schemas import OnboardingProfileIn, OnboardingProfileOut
from app.deps import store
from app.services.planning import generate_weekly_plan


router = APIRouter()


@router.post("/profile", response_model=OnboardingProfileOut)
def save_profile(payload: OnboardingProfileIn) -> OnboardingProfileOut:
    user_id = str(uuid.uuid4())
    weekly_plan = generate_weekly_plan(level=payload.level, available_days=payload.available_days)
    store.users[user_id] = {
        "profile": payload.model_dump(),
        "weekly_plan": weekly_plan.model_dump(),
    }
    return OnboardingProfileOut(user_id=user_id, weekly_plan=weekly_plan, invite_run_test=True)
