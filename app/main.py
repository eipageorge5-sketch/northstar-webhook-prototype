from fastapi import FastAPI, HTTPException, Header
from .models import InventoryUpdate
from .inventory import update_inventory, get_product
import hmac
import hashlib
import os

app = FastAPI()

WEBHOOK_SECRET = os.getenv(
    "WEBHOOK_SECRET",
    "northstar-secret-key"
)


@app.get("/")
def home():
    return {"message": "Northstar Webhook Service is running"}


@app.post("/webhook/inventory")
def receive_inventory_update(
    update: InventoryUpdate,
    x_webhook_signature: str = Header(...)
):

    payload = f"{update.event}:{update.product_id}:{update.quantity}"

    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()

   # if not hmac.compare_digest(
        x_webhook_signature,
        expected_signature
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook signature"
        )

    if update.event != "stock.updated":
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported event: {update.event}"
        )

    updated_product = update_inventory(
        update.product_id,
        update.product,
        update.quantity
    )

    return {
        "message": "Inventory updated successfully",
        "data": updated_product
    }


@app.get("/inventory/{product_id}")
def check_inventory(product_id: str):
    product = get_product(product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail=f"Product {product_id} not found"
        )

    return {
        "product_id": product_id,
        "product": product["product"],
        "quantity": product["quantity"],
        "in_stock": product["quantity"] > 0
    }
