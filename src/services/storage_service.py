from src.database.db import get_connection
from src.models.event_model import Alert, DeliveryEvent


def save_event(event: DeliveryEvent) -> None:
    query = """
        INSERT INTO delivery_events (
            event_id, delivery_id, vehicle_id, driver_id, latitude, longitude,
            speed_kmh, fuel_level, temperature_c, status, event_ts
        ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        ON CONFLICT (event_id) DO NOTHING
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (
                event.event_id, event.delivery_id, event.vehicle_id, event.driver_id,
                event.latitude, event.longitude, event.speed_kmh, event.fuel_level,
                event.temperature_c, event.status, event.event_ts,
            ))


def save_alert(alert: Alert) -> None:
    query = """
        INSERT INTO alerts(event_id, delivery_id, vehicle_id, alert_type, severity, message)
        VALUES (%s,%s,%s,%s,%s,%s)
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (
                alert.event_id, alert.delivery_id, alert.vehicle_id,
                alert.alert_type, alert.severity, alert.message,
            ))


def save_processing_error(raw_payload: str, error_message: str) -> None:
    query = "INSERT INTO processing_errors(raw_payload, error_message) VALUES (%s,%s)"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (raw_payload, error_message))
