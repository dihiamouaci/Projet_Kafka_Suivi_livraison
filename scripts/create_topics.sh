#!/usr/bin/env bash
set -e
BOOTSTRAP=${1:-localhost:9092}
for topic in delivery.events delivery.alerts delivery.dlq; do
  docker exec delivery-kafka kafka-topics --bootstrap-server kafka:29092 --create --if-not-exists --topic $topic --partitions 3 --replication-factor 1
done
