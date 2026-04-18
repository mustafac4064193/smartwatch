from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TelemetryInput(BaseModel):
    device_id: str
    timestamp: datetime
    heart_rate: int
    spo2: int
    body_temperature: Optional[float] = None
    battery_level: Optional[int] = None 