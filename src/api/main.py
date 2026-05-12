from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordRequestForm
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response
from src.api.auth import authenticate_user, create_access_token, require_roles
from src.database.db import get_connection

app = FastAPI(title="Real-Time Delivery Tracking API", version="1.0.0")
API_REQUESTS = Counter("delivery_api_requests_total", "Total API requests", ["endpoint"])

@app.get("/health")
def health():
    API_REQUESTS.labels(endpoint="health").inc()
    return {"status": "OK", "service": "delivery-api"}

@app.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        return {"error": "Invalid username or password"}
    token = create_access_token({"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer", "role": user.role}

@app.get("/deliveries", dependencies=[Depends(require_roles("admin", "operator", "viewer"))])
def list_deliveries(limit: int = 50):
    API_REQUESTS.labels(endpoint="deliveries").inc()
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM deliveries ORDER BY delivery_id LIMIT %s", (limit,))
            return cur.fetchall()

@app.get("/events/latest", dependencies=[Depends(require_roles("admin", "operator", "viewer"))])
def latest_events(limit: int = 100):
    API_REQUESTS.labels(endpoint="latest_events").inc()
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM delivery_events ORDER BY event_ts DESC LIMIT %s", (limit,))
            return cur.fetchall()

@app.get("/deliveries/{delivery_id}/events", dependencies=[Depends(require_roles("admin", "operator", "viewer"))])
def delivery_events(delivery_id: int, limit: int = 100):
    API_REQUESTS.labels(endpoint="delivery_events").inc()
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT * FROM delivery_events
                WHERE delivery_id=%s
                ORDER BY event_ts DESC
                LIMIT %s
            """, (delivery_id, limit))
            return cur.fetchall()

@app.get("/alerts", dependencies=[Depends(require_roles("admin", "operator", "viewer"))])
def list_alerts(limit: int = 100, unresolved_only: bool = False):
    API_REQUESTS.labels(endpoint="alerts").inc()
    query = "SELECT * FROM alerts"
    params = []
    if unresolved_only:
        query += " WHERE resolved = FALSE"
    query += " ORDER BY created_at DESC LIMIT %s"
    params.append(limit)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)
            return cur.fetchall()

@app.get("/kpis", dependencies=[Depends(require_roles("admin", "operator", "viewer"))])
def kpis():
    API_REQUESTS.labels(endpoint="kpis").inc()
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS total_events FROM delivery_events")
            total_events = cur.fetchone()["total_events"]
            cur.execute("SELECT COUNT(*) AS total_alerts FROM alerts")
            total_alerts = cur.fetchone()["total_alerts"]
            cur.execute("SELECT COUNT(*) AS active_deliveries FROM deliveries WHERE status='IN_TRANSIT'")
            active_deliveries = cur.fetchone()["active_deliveries"]
            cur.execute("SELECT COUNT(DISTINCT vehicle_id) AS active_vehicles FROM delivery_events WHERE event_ts > NOW() - INTERVAL '10 minutes'")
            active_vehicles = cur.fetchone()["active_vehicles"]
    return {
        "total_events": total_events,
        "total_alerts": total_alerts,
        "active_deliveries": active_deliveries,
        "active_vehicles_last_10_min": active_vehicles,
    }

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
