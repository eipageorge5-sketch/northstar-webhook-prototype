# Learning & Blocker Journal

## Project: Northstar Inventory Webhook Prototype

## Unfamiliar Tool/Concept

Webhook handling and verification using FastAPI and HMAC SHA-256.

## Learning Goal

My goal was to understand how a system can receive inventory updates from another service using webhooks instead of repeatedly polling an API.

---

## Day 1 – Initial Setup and Learning

### What I worked on

- Created a Python virtual environment.
- Installed FastAPI and Uvicorn.
- Created my first FastAPI application.
- Ran the application locally.
- Explored the FastAPI Swagger documentation at `/docs`.

### What I learned

I learned that FastAPI can automatically create API documentation and provide an interface for testing endpoints.

### Blocker

At the beginning, I needed to understand how to create, activate, and confirm that my Python virtual environment was working correctly.

### How I handled it

I used terminal commands to verify my Python installation, Git installation, and the location of the active Python interpreter.

Commands used:

```bash
python3 --version
git --version
python3 -m venv .venv
source .venv/bin/activate
which python3
```

### Result

The virtual environment was successfully activated, and FastAPI was able to run inside it.

---

## Initial FastAPI Server Test

### What I worked on

I created a basic FastAPI application and started the development server using Uvicorn.

### What I tested

I tested:

- The root endpoint `/`
- The automatically generated API documentation at `/docs`

### Result

The server started successfully and returned:

```text
200 OK
```

### What I learned

I learned that FastAPI automatically provides interactive API documentation through Swagger UI, which made it easier to test API endpoints during development.

---

## Payload Validation Experiment

### What I worked on

I created an `InventoryUpdate` model using Pydantic.

The model required the following information:

- `event`
- `product_id`
- `product`
- `quantity`

### Experiment

I intentionally sent an invalid value for `quantity`:

```json
{
  "event": "stock.updated",
  "product_id": "LAP-001",
  "product": "HP Laptop",
  "quantity": "nineteen"
}
```

### Result

FastAPI returned:

```text
422 Unprocessable Entity
```

### What I learned

The incoming data is validated before it reaches the main application logic. Since `quantity` was expected to be an integer, the invalid value was rejected.

This helped me understand the difference between receiving a request and accepting valid data.

---

## Inventory Update and Stock Query

### What I worked on

I added an in-memory inventory store to temporarily store product information.

The webhook endpoint was updated so that it could receive a stock update and store the product information.

I also created the following endpoint:

```text
GET /inventory/{product_id}
```

### What I tested

I sent a stock update for:

```json
{
  "event": "stock.updated",
  "product_id": "LAP-001",
  "product": "HP Laptop",
  "quantity": 19
}
```

Then I queried:

```text
GET /inventory/LAP-001
```

### Result

The system returned the product information and correctly showed that the product was in stock.

### Out-of-Stock Test

I changed the quantity to:

```json
"quantity": 0
```

The application then correctly returned:

```json
"in_stock": false
```

### What I learned

A webhook can update data automatically when an event occurs, while another API endpoint can retrieve the latest stored information.

This helped me understand how an event-driven system differs from manually checking for updates.

---

## Event Validation

### Problem

The webhook initially accepted any event name.

For example, an unrelated event such as:

```text
payment.completed
```

could reach the inventory webhook endpoint.

### Solution

I added application logic to only accept:

```text
stock.updated
```

Any other event is rejected.

### Result

Unsupported events return:

```text
400 Bad Request
```

### What I learned

A payload can have the correct structure but still contain an event that the application does not support.

Therefore, data validation and business logic validation are two different things.

---

## Product Not Found Handling

### Problem

Initially, when an unknown product was requested, the application returned a normal response even though the product did not exist.

### Solution

I added proper error handling using:

```python
raise HTTPException(
    status_code=404,
    detail=f"Product {product_id} not found"
)
```

### Result

Unknown products now return:

```text
404 Not Found
```

### What I learned

HTTP status codes are important because they communicate the actual result of a request.

For example:

- `200 OK` means the request was successful.
- `400 Bad Request` means the request was invalid.
- `401 Unauthorized` means authentication or verification failed.
- `404 Not Found` means the requested resource does not exist.
- `422 Unprocessable Entity` means the request data failed validation.

---

## Webhook Signature Verification

### What I worked on

I implemented HMAC SHA-256 signature verification.

Both the simulated warehouse and the webhook receiver use a shared secret.

### How the Sender Works

The sender:

1. Creates an inventory payload.
2. Creates a signature from the payload using HMAC SHA-256.
3. Adds the signature to the `X-Webhook-Signature` header.
4. Sends the webhook to the FastAPI application.

### How the Receiver Works

The receiver:

1. Receives the webhook request.
2. Validates the payload.
3. Recreates the expected signature.
4. Compares the received signature with the expected signature.
5. Rejects the webhook if the signatures do not match.
6. Processes the inventory update if the signature is valid.

### Result

A valid signature was accepted with:

```text
200 OK
```

An invalid signature was rejected with:

```text
401 Unauthorized
```

### What I learned

Webhook security is important because an API endpoint should not automatically trust every request that reaches it.

Signature verification provides a way to check whether the request was created by a trusted sender.

---

## Warehouse Webhook Simulator

### What I worked on

I created a separate Python file called:

```text
sender.py
```

This file simulates the Northstar warehouse system.

### What the Simulator Does

The simulator:

1. Creates a `stock.updated` event.
2. Generates an HMAC SHA-256 signature.
3. Sends the signature in the request headers.
4. Sends the inventory data to:

```text
POST /webhook/inventory
```

### Result

The simulator successfully received:

```text
Status: 200
```

with a response confirming that the inventory was updated.

### What I learned

A webhook system normally involves two sides:

```text
Sender
   ↓
Creates Event
   ↓
Signs Request
   ↓
Sends HTTP Request
   ↓
Receiver
   ↓
Validates Request
   ↓
Verifies Signature
   ↓
Processes Data
```

Building both the sender and receiver helped me understand the complete communication flow.

---

## Blocker – Python and urllib3 Warning

### Problem

When running `sender.py`, I received the following warning:

```text
NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+
currently the ssl module is compiled with LibreSSL
```

### What I observed

Although the warning appeared, the request still completed successfully.

The output showed:

```text
Status: 200
```

### What I learned

Not every warning is a fatal error.

It is important to check whether the application actually failed before making unnecessary changes to the code.

---

## Project Refactor

### What I worked on

After the prototype was working, I reorganized the project into separate modules.

The project structure became:

```text
northstar-webhook-prototype/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   └── inventory.py
│
├── sender.py
├── requirements.txt
└── .gitignore
```

### Purpose of Each File

#### `app/main.py`

Handles:

- FastAPI application setup.
- HTTP endpoints.
- Webhook processing.
- Signature verification.
- Error handling.

#### `app/models.py`

Handles:

- The `InventoryUpdate` Pydantic model.
- Validation of incoming webhook data.

#### `app/inventory.py`

Handles:

- Updating inventory.
- Retrieving products.

#### `sender.py`

Handles:

- Simulating the warehouse.
- Creating stock events.
- Generating webhook signatures.
- Sending webhook requests.

### What I learned

Separating the project into different files makes the application easier to understand and maintain.

This concept is known as **separation of concerns**.

---

## Blocker – Refactoring Error

### Problem

During the refactoring process, I encountered the following error:

```text
SyntaxError: 'return' outside function
```

I also encountered an issue where:

```text
updated_product is not defined
```

### Cause

The code had incorrect indentation, causing Python to interpret the `return` statement as being outside the function.

The `updated_product` variable was also not correctly placed before it was used.

### Solution

I reorganized the webhook function and ensured that:

```python
updated_product = update_inventory(
    update.product_id,
    update.product,
    update.quantity
)
```

was inside the webhook function and before:

```python
return {
    "message": "Inventory updated successfully",
    "data": updated_product
}
```

### What I learned

Python uses indentation to define code blocks.

A small indentation mistake can completely change how Python interprets the program.

I also learned that a variable must be defined before it can be used.

---

## Inventory Module Improvement

### What I worked on

Initially, `main.py` directly modified the inventory dictionary.

I later moved the inventory operations into:

```text
app/inventory.py
```

I created functions for:

```python
update_inventory()
get_product()
```

### What I learned

The API should focus on receiving and responding to requests, while the inventory module should focus on inventory operations.

This made the code cleaner and easier to maintain.

---

## Dependency Management

### What I worked on

I created:

```text
requirements.txt
```

using:

```bash
pip freeze > requirements.txt
```

### What I learned

The `requirements.txt` file records the Python packages required for the project.

Another developer can install the required dependencies using:

```bash
pip install -r requirements.txt
```

---

## Git and Version Control

### What I worked on

I initialized Git for the project using:

```bash
git init
```

I checked the project status using:

```bash
git status
```

I then staged the project files:

```bash
git add .
```

Finally, I created a commit:

```bash
git commit -m "Build signed inventory webhook prototype"
```

### What I learned

Git allows me to track changes and preserve the development history of the project.

This provides evidence of how the project was developed rather than only showing the final version.

---

## Final Prototype Flow

The completed prototype works as follows:

```text
Warehouse Simulator
      │
      │ Creates stock.updated event
      ▼
Generate HMAC SHA-256 Signature
      │
      ▼
POST /webhook/inventory
      │
      ▼
FastAPI Receiver
      │
      ├── Validate Payload
      ├── Verify Signature
      ├── Validate Event
      └── Update Inventory
              │
              ▼
       In-Memory Inventory
              │
              ▼
GET /inventory/{product_id}
              │
              ▼
Return Product Information
and Stock Availability
```

---

## Final Reflection

Before this project, webhook handling, FastAPI API development, and HMAC signature verification were unfamiliar concepts to me.

By building this prototype step by step, I learned how a webhook sender and receiver communicate. I also learned how incoming data can be validated, how HTTP status codes communicate different outcomes, and how signatures can help verify that a webhook comes from a trusted sender.

The main challenges I encountered included understanding the request flow, handling different HTTP errors, implementing signature verification, interpreting terminal warnings, and fixing Python indentation errors during refactoring.

The final prototype successfully:

- Receives signed inventory updates.
- Validates incoming payloads.
- Rejects unsupported events.
- Rejects invalid signatures.
- Updates inventory data.
- Allows products to be queried.
- Determines whether a product is in stock.
- Returns appropriate HTTP status codes for different situations.

This project gave me practical experience with an event-driven approach to inventory updates and helped me understand why a webhook-based system can be useful when a system needs to react to changes instead of repeatedly polling another API.