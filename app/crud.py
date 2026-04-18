from app.models import TelemetryReading


def create_telemetry_record(db, telemetry):
    record = TelemetryReading(
        device_id=telemetry.device_id,
        timestamp=telemetry.timestamp,
        heart_rate=telemetry.heart_rate,
        spo2=telemetry.spo2,
        body_temperature=telemetry.body_temperature,
        battery_level=telemetry.battery_level,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record