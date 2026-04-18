import logging

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import Base, SessionLocal, engine
from app import models, crud
from app.schemas import TelemetryInput
from app.config import INSTANCE_ID

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
async def root():
    logger.info(f"Root endpoint accessed on {INSTANCE_ID}")
    return {"message": "Wearable backend API is running", "instance": INSTANCE_ID}


@app.get("/health")
async def health():
    logger.info(f"Health check accessed on {INSTANCE_ID}")
    return {"status": "ok", "instance": INSTANCE_ID}


@app.post("/ingest")
async def ingest_telemetry(data: TelemetryInput, db: Session = Depends(get_db)):
    record = crud.create_telemetry_record(db, data)
    logger.info(f"Telemetry stored successfully on {INSTANCE_ID} with id={record.id} for device={record.device_id}")
    return {
        "message": "Telemetry stored successfully",
        "id": record.id,
        "instance": INSTANCE_ID
    }