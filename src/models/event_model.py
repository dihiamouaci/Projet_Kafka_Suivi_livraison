from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field

DeliveryStatus = Literal["MOVING", "STOPPED", "DELAYED", "DELIVERED", "ANOMALY"]

class DeliveryEvent(BaseModel):
    event_id: str
    delivery_id: int
    vehicle_id: int
    driver_id: int
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    speed_kmh: int = Field(ge=0, le=160)
    fuel_level: int = Field(ge=0, le=100)
    temperature_c: Optional[float] = None
    status: DeliveryStatus
    event_ts: datetime

class Alert(BaseModel):
    event_id: str
    delivery_id: int
    vehicle_id: int
    alert_type: str
    severity: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    message: str
