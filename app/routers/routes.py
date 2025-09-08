from fastapi import APIRouter, HTTPException

from app.schemas import RouteQuery, RoutesResponse
from app.deps import store
from app.services.routing import generate_stub_routes


router = APIRouter()


@router.get("/routes", response_model=RoutesResponse)
def get_routes(
    session_type: str,
    origin_lat: float,
    origin_lon: float,
    radius_km: float = 5.0,
    shape: str = "loop",
    safety_mode: bool = True,
) -> RoutesResponse:
    # Optional: require user context later; for MVP just generate from origin
    cache_key = f"{session_type}:{origin_lat:.4f},{origin_lon:.4f}:{radius_km}:{shape}:{int(safety_mode)}"
    if cache_key in store.routes_cache:
        items = store.routes_cache[cache_key]
    else:
        items = generate_stub_routes(session_type, origin_lat, origin_lon, radius_km, shape, safety_mode)
        store.routes_cache[cache_key] = items
    return RoutesResponse(items=items)
