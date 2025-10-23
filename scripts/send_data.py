#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import random
import time
from typing import Any, Dict

import paho.mqtt.publish as publish

BROKER: str = "localhost"
TOPIC: str = "telemetry/vehicle1"


def fake_telemetry() -> Dict[str, Any]:
    """Синтетическая телеметрия для тестов."""
    return {
        "vehicle_id": "v001",
        "lat": round(55 + random.random(), 6),
        "lon": round(37 + random.random(), 6),
        "speed_kmh": random.randint(30, 90),
        "parcels_left": random.randint(0, 20),
    }


def main() -> None:
    print("Sending 5 telemetry messages...")
    for _ in range(5):
        msg = fake_telemetry()
        try:
            publish.single(TOPIC, json.dumps(msg), hostname=BROKER)
            print("Sent:", msg)
        except Exception as e:
            print("Publish failed:", e)
        time.sleep(1)
    print("Done.")


if __name__ == "__main__":
    main()
