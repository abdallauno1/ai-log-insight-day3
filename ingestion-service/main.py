
import time, requests, os
from datetime import datetime

API_URL = os.getenv("API_URL", "http://api:8000")

logs = [
    {"timestamp": datetime.utcnow().isoformat(), "level": "ERROR", "service": "payment", "message": "Payment timeout from gateway"},
    {"timestamp": datetime.utcnow().isoformat(), "level": "ERROR", "service": "order", "message": "Order processing failed"},
    {"timestamp": datetime.utcnow().isoformat(), "level": "WARN", "service": "payment", "message": "Retrying payment request"},
]

time.sleep(5)
for log in logs:
    requests.post(f"{API_URL}/logs", json=log)

while True:
    time.sleep(60)
