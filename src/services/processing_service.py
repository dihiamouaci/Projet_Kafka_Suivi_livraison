from src.models.event_model import DeliveryEvent
from src.services.alert_service import detect_alerts
from src.services.storage_service import save_alert, save_event
from src.monitoring.metrics import ALERTS_CREATED, EVENTS_PROCESSED, PROCESSING_LATENCY


def process_event(payload: dict) -> list[dict]:
    with PROCESSING_LATENCY.time():
        event = DeliveryEvent.model_validate(payload)
        save_event(event)
        alerts = detect_alerts(event)
        for alert in alerts:
            save_alert(alert)
            ALERTS_CREATED.labels(alert_type=alert.alert_type, severity=alert.severity).inc()
        EVENTS_PROCESSED.inc()
        return [alert.model_dump() for alert in alerts]
