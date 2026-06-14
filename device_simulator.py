import argparse
import logging
import random
import time
from datetime import datetime, timezone

import requests


logger = logging.getLogger("device_simulator")


def generate_payload(index: int) -> dict[str, object]:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    return {
        "sample_code": f"SG-{timestamp}-{index:03d}",
        "weight": round(random.uniform(0.1, 100.0), 3),
        "operator": "device-simulator",
    }


def run_simulator(api_url: str, count: int, interval: float) -> None:
    endpoint = f"{api_url.rstrip('/')}/samples"
    for index in range(1, count + 1):
        payload = generate_payload(index)
        response = requests.post(endpoint, json=payload, timeout=10)
        response.raise_for_status()
        logger.info("Created sample: %s", response.json())
        if index != count:
            time.sleep(interval)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="SmartGold sample device simulator")
    parser.add_argument("--api-url", default="http://localhost:8000", help="Base URL of the REST API")
    parser.add_argument("--count", type=int, default=20, help="Number of samples to create")
    parser.add_argument("--interval", type=float, default=2.0, help="Delay between requests in seconds")
    return parser.parse_args()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    args = parse_args()
    run_simulator(api_url=args.api_url, count=args.count, interval=args.interval)
