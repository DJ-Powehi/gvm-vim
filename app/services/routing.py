import base64
from typing import List

from app.schemas import RouteCard, RouteWhy


def _encode_polyline_stub(points: List[tuple[float, float]]) -> str:
    # Minimal placeholder: base64 lat,lon pairs CSV (not a real polyline)
    blob = ";".join(f"{lat:.5f},{lon:.5f}" for lat, lon in points)
    return base64.urlsafe_b64encode(blob.encode("utf-8")).decode("utf-8")


def generate_stub_routes(session_type: str, origin_lat: float, origin_lon: float, radius_km: float, shape: str, safety_mode: bool) -> List[RouteCard]:
    base_km = {
        "easy": 5.0,
        "tempo": 8.0,
        "intervals": 6.0,
        "long": 14.0,
    }[session_type]

    variants = [
        ("Plano", 0.3, 0.9, ["flat", "few_turns"]),
        ("Equilíbrio", 0.6, 0.8, ["balanced"]),
        ("Subida", 1.2, 0.7, ["hills"]),
    ]

    items: List[RouteCard] = []
    for idx, (name, climb_factor, safety, tags) in enumerate(variants):
        distance_km = round(base_km * (0.95 + idx * 0.05), 1)
        elevation_gain_m = int(distance_km * 10 * climb_factor)
        safety_score = safety if safety_mode else None
        # Simple square-ish loop stub
        dlat = (radius_km / 111.0) * (0.6 + 0.2 * idx)
        dlon = dlat
        points = [
            (origin_lat, origin_lon),
            (origin_lat + dlat, origin_lon),
            (origin_lat + dlat, origin_lon + dlon),
            (origin_lat, origin_lon + dlon),
            (origin_lat, origin_lon),
        ]
        polyline = _encode_polyline_stub(points)
        why = RouteWhy(
            illuminated_pct=90 - idx * 5,
            in_parks_pct=80 - idx * 10,
            crossings_count=2 + idx,
            elevation_gain_m=elevation_gain_m,
            notes="Stubbed scoring; replace with routing engine",
        )
        items.append(
            RouteCard(
                id=f"route_{idx+1}",
                name=name, distance_km=distance_km, elevation_gain_m=elevation_gain_m,
                safety_score=safety_score, polyline=polyline, form=shape, why=why, tags=tags,
            )
        )

    return items
