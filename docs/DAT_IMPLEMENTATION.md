# Mapping DAT -> Implémentation

## Introduction générale
Le projet implémente un système de suivi des livraisons en temps réel avec Kafka, Docker, PostgreSQL, FastAPI et Streamlit.

## Objectifs
- Suivi temps réel : producer GPS + Kafka + dashboard.
- Détection anomalies : `alert_service.py`.
- Alertes : topic `delivery.alerts` + table `alerts`.
- Historique : table `delivery_events`.

## Architecture technique
- Producteur Kafka : `src/kafka_app/producer.py`.
- Cluster Kafka : service `kafka` dans Docker Compose.
- Consommateur : `src/kafka_app/consumer.py`.
- Service d’alerte : `src/services/alert_service.py`.
- Base de données : PostgreSQL.

## Flux de données
1. Génération GPS.
2. Publication JSON Kafka.
3. Lecture continue par consumer.
4. Analyse métier.
5. Alertes.
6. Stockage.

## Sécurité
- JWT dans `src/api/auth.py`.
- RBAC avec rôles admin/operator/viewer.

## Performance
- Kafka partitions.
- Consumer group.
- Métriques de latence Prometheus.

## Scalabilité
- Ajout de consumers possible avec `docker compose up --scale consumer=3`.
- Kafka topic partitionné.

## Monitoring
- Prometheus scrape consumer + API.
- Grafana dashboard provisionné.

## Résilience
- Retry Kafka côté producer.
- DLQ `delivery.dlq`.
- Table `processing_errors`.

## Déploiement
Docker Compose pour local/POC, Kubernetes recommandé en production.
