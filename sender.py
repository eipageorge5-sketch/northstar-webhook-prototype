import requests
import hmac
import hashlib


WEBHOOK_SECRET = "northstar-secret-key"

payload = {
    "event": "stock.updated",
    "product_id": "LAP-003",
    "product": "Lenovo ThinkPad",
    "quantity": 25
}

signature_payload = (
    f"{payload['event']}:{payload['product_id']}:{payload['quantity']}"
)

signature = hmac.new(
    WEBHOOK_SECRET.encode(),
    signature_payload.encode(),
    hashlib.sha256
).hexdigest()

headers = {
    "X-Webhook-Signature": signature
}

response = requests.post(
    "northstar-webhook-prototype.onrender.com",
    json=payload,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.json())
