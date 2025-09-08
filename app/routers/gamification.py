from fastapi import APIRouter, HTTPException

from app.schemas import GamificationWeeklyOut
from app.deps import store


router = APIRouter()


@router.get("/weekly", response_model=GamificationWeeklyOut)
def weekly(user_id: str) -> GamificationWeeklyOut:
    if user_id not in store.users:
        raise HTTPException(status_code=404, detail="user not found")
    runs = store.runs.get(user_id, [])
    # Simple PC: +10 per run, +5 if rpe between 4-6, +2 if easy after hard
    points = 0
    last_hard = False
    for r in runs[-7:]:
        points += 10
        if 4 <= r.get("rpe", 5) <= 6:
            points += 5
        if last_hard and r.get("rpe", 5) <= 3:
            points += 2
        last_hard = r.get("rpe", 5) >= 7

    streak = min(len(runs), 30)
    league = "Bronze" if points < 60 else ("Prata" if points < 120 else "Ouro")
    missions = [
        "Complete 3 corridas nesta semana",
        "Faça 1 corrida em parque/ciclovia",
        "Informe RPE e segurança após a corrida",
    ]
    challenge = "Desafio 4/4: tempo run 15 min" if len(runs) % 4 == 3 else None
    return GamificationWeeklyOut(
        user_id=user_id,
        weekly_points=points,
        streak_days=streak,
        missions=missions,
        challenge=challenge,
        league=league,
    )
