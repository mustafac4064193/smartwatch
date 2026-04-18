from locust import HttpUser, task, between
from datetime import datetime
import random


class TelemetryUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def send_telemetry(self):
        payload = {
            "device_id": f"dev_{random.randint(1, 100)}",
            "timestamp": datetime.utcnow().isoformat(),
            "heart_rate": random.randint(60, 100),
            "spo2": random.randint(95, 100),
            "body_temperature": round(random.uniform(36.0, 37.5), 1),
            "battery_level": random.randint(20, 100)
        }

        self.client.post("/ingest", json=payload)