from prometheus_client import Counter, Histogram, start_http_server

EVENTS_PROCESSED = Counter("delivery_events_processed_total", "Total processed delivery events")
ALERTS_CREATED = Counter("delivery_alerts_created_total", "Total generated alerts", ["alert_type", "severity"])
PROCESSING_ERRORS = Counter("delivery_processing_errors_total", "Total processing errors")
PROCESSING_LATENCY = Histogram("delivery_event_processing_seconds", "Event processing latency")


def start_metrics_server(port: int = 8001):
    start_http_server(port)
