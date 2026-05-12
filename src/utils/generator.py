import random
import uuid
from datetime import datetime, timezone

PARIS_LAT_MIN, PARIS_LAT_MAX = 48.70, 48.95
PARIS_LON_MIN, PARIS_LON_MAX = 2.15, 2.55


def compute_status(speed: int) -> str:
    if speed == 0:
        return "STOPPED"
    if speed < 10:
        return "DELAYED"
    return "MOVING"


def generate_delivery_event() -> dict:
    speed = random.choices(
        population=[0, random.randint(1, 9), random.randint(10, 110), random.randint(111, 140)],
        weights=[0.10, 0.12, 0.70, 0.08],
        k=1,
    )[0]
    return {
        "event_id": str(uuid.uuid4()),
        "delivery_id": random.randint(1001, 1050),
        "vehicle_id": random.randint(1, 20),
        "driver_id": random.randint(1, 20),
        "latitude": round(random.uniform(PARIS_LAT_MIN, PARIS_LAT_MAX), 6),
        "longitude": round(random.uniform(PARIS_LON_MIN, PARIS_LON_MAX), 6),
        "speed_kmh": int(speed),
        "fuel_level": random.randint(5, 100),
        "temperature_c": round(random.uniform(2.0, 25.0), 2),
        "status": compute_status(int(speed)),
        "event_ts": datetime.now(timezone.utc).isoformat(),
    }
