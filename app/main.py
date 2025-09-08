from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.onboarding import router as onboarding_router
from app.routers.run_test import router as run_test_router
from app.routers.routes import router as routes_router
from app.routers.runs import router as runs_router
from app.routers.gamification import router as gamification_router


def create_app() -> FastAPI:
    application = FastAPI(title="Custom Running App - MVP API", version="0.1.0")

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(onboarding_router, prefix="/onboarding", tags=["onboarding"])
    application.include_router(run_test_router, prefix="/run-test", tags=["run-test"])
    application.include_router(routes_router, tags=["routes"])
    application.include_router(runs_router, prefix="/runs", tags=["runs"])
    application.include_router(gamification_router, prefix="/gamification", tags=["gamification"])

    return application


app = create_app()
