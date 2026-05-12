import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    kafka_bootstrap_servers: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    topic_delivery_events: str = os.getenv("KAFKA_TOPIC_DELIVERY_EVENTS", "delivery.events")
    topic_alerts: str = os.getenv("KAFKA_TOPIC_ALERTS", "delivery.alerts")
    topic_dlq: str = os.getenv("KAFKA_TOPIC_DLQ", "delivery.dlq")
    consumer_group: str = os.getenv("KAFKA_CONSUMER_GROUP", "delivery-processing-group")
    producer_sleep_seconds: float = float(os.getenv("PRODUCER_SLEEP_SECONDS", "1"))

settings = Settings()
