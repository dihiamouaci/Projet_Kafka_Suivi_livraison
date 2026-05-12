import json
import time
from kafka import KafkaProducer
from kafka.errors import NoBrokersAvailable

from src.utils.generator import generate_delivery_event


KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "delivery_events"
SLEEP_SECONDS = 2


def main():
    print(f"Connexion à Kafka : {KAFKA_SERVER}")

    try:
        producer = KafkaProducer(
            bootstrap_servers=KAFKA_SERVER,
            value_serializer=lambda v: json.dumps(v).encode("utf-8"),
            key_serializer=lambda v: str(v).encode("utf-8"),
            retries=5,
        )

        print(f"Producer démarré sur le topic : {TOPIC_NAME}")

        while True:
            event = generate_delivery_event()

            producer.send(
                TOPIC_NAME,
                key=event["vehicle_id"],
                value=event
            )

            producer.flush()

            print("SENT :", event)

            time.sleep(SLEEP_SECONDS)

    except NoBrokersAvailable:
        print("Erreur : Aucun broker Kafka disponible.")
        print("Vérifie que Kafka est démarré sur localhost:9092")


if __name__ == "__main__":
    main()