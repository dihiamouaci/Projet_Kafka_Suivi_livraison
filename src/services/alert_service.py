from src.models.event_model import Alert, DeliveryEvent


def detect_alerts(event: DeliveryEvent) -> list[Alert]:
    alerts: list[Alert] = []

    if event.speed_kmh == 0:
        alerts.append(Alert(
            event_id=event.event_id,
            delivery_id=event.delivery_id,
            vehicle_id=event.vehicle_id,
            alert_type="STOPPED_VEHICLE",
            severity="HIGH",
            message=f"Vehicle {event.vehicle_id} is stopped for delivery {event.delivery_id}.",
        ))

    if event.speed_kmh > 110:
        alerts.append(Alert(
            event_id=event.event_id,
            delivery_id=event.delivery_id,
            vehicle_id=event.vehicle_id,
            alert_type="OVERSPEED",
            severity="CRITICAL",
            message=f"Vehicle {event.vehicle_id} speed is {event.speed_kmh} km/h.",
        ))

    if event.fuel_level < 20:
        alerts.append(Alert(
            event_id=event.event_id,
            delivery_id=event.delivery_id,
            vehicle_id=event.vehicle_id,
            alert_type="LOW_FUEL",
            severity="MEDIUM",
            message=f"Vehicle {event.vehicle_id} fuel level is {event.fuel_level}%.",
        ))

    if event.status == "DELAYED":
        alerts.append(Alert(
            event_id=event.event_id,
            delivery_id=event.delivery_id,
            vehicle_id=event.vehicle_id,
            alert_type="POTENTIAL_DELAY",
            severity="LOW",
            message=f"Delivery {event.delivery_id} may be delayed because speed is low.",
        ))

    return alerts
