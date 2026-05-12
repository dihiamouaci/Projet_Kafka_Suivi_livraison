# Real-Time Delivery Tracking System — Version Industrie

Projet Data Engineering complet pour le suivi des livraisons en temps réel, construit selon le DAT fourni : ingestion GPS, Kafka, traitement temps réel, alertes, historique, API sécurisée, dashboard et monitoring.

## Objectif

Le système fournit une visibilité en temps réel sur l’état des livraisons, détecte les anomalies de trajet, génère des alertes contextualisées et conserve un historique exploitable pour le reporting.


## Architecture

```text
GPS Producer -> Kafka Topic delivery.events -> Consumer Processing
                                     |-> PostgreSQL history
                                     |-> delivery.alerts
                                     |-> delivery.dlq en cas d'erreur
FastAPI -> PostgreSQL -> Streamlit Dashboard
Prometheus -> Grafana
Kafka UI -> supervision Kafka
```

## Fonctionnalités

- Simulation de véhicules avec données GPS réalistes.
- Messages Kafka JSON indépendants.
- Traitement temps réel par consumer.
- Règles métier : arrêt, retard potentiel, excès de vitesse, carburant faible.
- PostgreSQL pour historique des événements et alertes.
- Dead Letter Queue pour messages invalides.
- API FastAPI sécurisée par JWT avec rôles admin/operator/viewer.
- Dashboard Streamlit.
- Monitoring Prometheus et Grafana.
- Déploiement Docker Compose.

## Structure du projet

```text
suivi-livraisons-industrie/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
├── main.py
├── database/init.sql
├── prometheus/prometheus.yml
├── grafana/
├── scripts/create_topics.sh
└── src/
    ├── kafka_app/producer.py
    ├── kafka_app/consumer.py
    ├── api/main.py
    ├── dashboard/app.py
    ├── services/
    ├── database/
    ├── models/
    ├── utils/
    └── monitoring/
```

## Démarrage rapide avec Docker

```bash
docker compose up -d --build
```

Attendre 1 à 2 minutes, puis ouvrir :

- Kafka UI : http://localhost:8080
- API : http://localhost:8000/docs
- Dashboard : http://localhost:8501
- Prometheus : http://localhost:9090
- Grafana : http://localhost:3000

Identifiants Grafana :

```text
admin / admin
```

Identifiants API / Dashboard :

```text
admin / admin123
operator / operator123
viewer / viewer123
```

## Commandes utiles

Voir les conteneurs :

```bash
docker compose ps
```

Voir les logs du producer :

```bash
docker compose logs -f producer
```

Voir les logs du consumer :

```bash
docker compose logs -f consumer
```

Arrêter :

```bash
docker compose down
```

Arrêter et supprimer les volumes DB :

```bash
docker compose down -v
```

## Exécution locale partielle

Démarrer seulement Kafka et PostgreSQL :

```bash
docker compose up -d kafka zookeeper postgres kafka-ui
```

Installer Python :

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Lancer consumer :

```bash
python -m src.kafka_app.consumer
```

Lancer producer dans un autre terminal :

```bash
python -m src.kafka_app.producer
```

Lancer API :

```bash
uvicorn src.api.main:app --reload
```

Lancer dashboard :

```bash
streamlit run src/dashboard/app.py
```

## Base de données

Tables principales :

- drivers
- vehicles
- deliveries
- delivery_events
- alerts
- processing_errors

Le script `database/init.sql` crée automatiquement le schéma et insère des données de référence.

## Topics Kafka

- `delivery.events` : événements GPS.
- `delivery.alerts` : alertes générées.
- `delivery.dlq` : messages en erreur.

## Conformité DAT

- Producteurs Kafka pour ingestion GPS.
- Kafka comme bus événementiel distribué.
- Consommateurs pour analyse continue.
- Service d’alerte.
- Base PostgreSQL pour historique.
- Sécurité API via JWT et rôles.
- Monitoring via Prometheus/Grafana.
- Résilience via retry Kafka et DLQ.
- Déploiement conteneurisé Docker.

## Améliorations possibles

- Kubernetes.
- HTTPS via reverse proxy Nginx.
- Authentification Kafka SASL/SSL.
- Spark Structured Streaming.
- Modèle ML pour prédiction de retard.
- Data lake S3/MinIO pour archivage brut.
