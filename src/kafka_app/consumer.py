import json
import traceback
from kafka import KafkaConsumer, KafkaProducer
from src.kafka_app.config import settings
from src.monitoring.metrics import PROCESSING_ERRORS, start_metrics_server
from src.services.processing_service import process_event
from src.services.storage_service import save_processing_error


def build_producer() -> KafkaProducer:
    return KafkaProducer(
        bootstrap_servers=settings.kafka_bootstrap_servers,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )


def main():
    start_metrics_server(8001)
    dlq_producer = build_producer()
    consumer = KafkaConsumer(
        settings.topic_delivery_events,
        bootstrap_servers=settings.kafka_bootstrap_servers,
        group_id=settings.consumer_group,
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        value_deserializer=lambda x: json.loads(x.decode("utf-8")),
        consumer_timeout_ms=1000,
    )
    print(f"Consumer started topic={settings.topic_delivery_events} group={settings.consumer_group}")
    while True:
        for msg in consumer:
            payload = msg.value
            try:
                alerts = process_event(payload)
                if alerts:
                    dlq_producer.send(settings.topic_alerts, {"event": payload, "alerts": alerts})
                    dlq_producer.flush()
                print("PROCESSED", payload.get("event_id"), "alerts=", len(alerts))
            except Exception as exc:
                PROCESSING_ERRORS.inc()
                raw_payload = json.dumps(payload, default=str)
                save_processing_error(raw_payload, str(exc))
                dlq_producer.send(settings.topic_dlq, {
                    "payload": payload,
                    "error": str(exc),
                    "traceback": traceback.format_exc(),
                })
                dlq_producer.flush()
                print("DLQ", exc)


if __name__ == "__main__":
    main()
