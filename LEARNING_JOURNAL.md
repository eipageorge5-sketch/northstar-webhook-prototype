# Learning & Blocker Journal

## Project
Northstar Inventory Webhook Prototype

## Unfamiliar Tool/Concept
Webhook handling and verification using FastAPI and HMAC SHA-256.

## Learning Goal
My goal was to understand how a system can receive inventory updates from another service using webhooks instead of repeatedly polling an API.

---

## Day 1 - Initial Setup and Learning

### What I worked on
- Created a Python virtual environment.
- Installed FastAPI and Uvicorn.
- Created my first FastAPI application.
- Ran the application locally.
- Explored the FastAPI Swagger documentation at `/docs`.

### What I learned
I learned that FastAPI can automatically create API documentation and provide an interface for testing endpoints.

### Blocker
At the beginning, I needed to understand how to activate and confirm that my Python virtual environment was working.

### How I handled it
I used terminal commands to verify the Python installation and virtual environment path.

### Result
The FastAPI server started successfully and returned `200 OK`.

---

## Day 2 - Payload Validation Experiment

### What I tested
I created an `InventoryUpdate` model using Pydantic.

The model required:

- event
- product_id
- product
- quantity

### Experiment
I intentionally sent:

```json
{
  "event": "stock.updated",
  "product_id": "LAP-001",
  "product": "HP Laptop",
  "quantity": "nineteen"
}

Result

FastAPI returned:

422 Unprocessable Entity
What I learned

The incoming data is validated before it reaches the main application logic. A value expected to be an integer cannot be processed if it does not match the required structure.

Inventory Update and Stock Query
What I worked on

I added an in-memory inventory store.

The webhook endpoint updates the inventory when it receives a valid stock update.

I also created:

GET /inventory/{product_id}
What I learned

A webhook can update data automatically when an event occurs, and another endpoint can later query the updated data.

Tests performed
Product quantity greater than zero.
Product quantity equal to zero.
Result

The system correctly returned whether the product was in stock.

Event Validation
Problem

The webhook initially accepted any event name.

For example:

payment.completed

could have been accepted by an inventory endpoint.

Solution

I added validation so the application only processes:

stock.updated
Result

Unsupported events return:

400 Bad Request
What I learned

Valid payload structure does not necessarily mean that an event is relevant to the application. Application logic must also determine whether an event is supported.

Webhook Signature Verification
What I worked on

I implemented HMAC SHA-256 signature verification.

Both the simulated warehouse and the webhook receiver use a shared secret.

The sender:

Creates the inventory payload.
Generates an HMAC SHA-256 signature.
Sends the signature in the X-Webhook-Signature header.

The receiver:

Recreates the expected signature.
Compares it with the received signature.
Rejects the request if they do not match.
Result

A valid signature was accepted with:

200 OK

An invalid signature was rejected with:

401 Unauthorized
What I learned

Webhook security is important because an API endpoint should not automatically trust every request that reaches it.

Blocker – Python and urllib3 Warning
Problem

When running sender.py, I received this warning:

NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+
currently the ssl module is compiled with LibreSSL
Result

Despite the warning, the webhook request completed successfully with:

Status: 200
What I learned

Not every terminal warning is a fatal error. It is important to check whether the program actually failed before changing the code.

Blocker – Refactoring Error
Problem

During the project refactor, I encountered:

SyntaxError: 'return' outside function

I also encountered an issue where:

updated_product is not defined
Cause

The code had incorrect indentation and the variable assignment was not correctly placed before the return statement.

Solution

I reorganized the webhook function and ensured that:

updated_product = update_inventory(...)

was inside the function and before:

return {
    "message": "Inventory updated successfully",
    "data": updated_product
}
What I learned

Python uses indentation to determine code blocks. Small indentation mistakes can change how Python interprets the program.

Project Refactor
What I worked on

I reorganized the project into separate modules:

app/
├── main.py
├── models.py
├── inventory.py
└── __init__.py
What I learned

Separating responsibilities makes the project easier to understand and maintain.

main.py handles HTTP requests.
models.py handles data validation.
inventory.py handles inventory operations.
Final Reflection

Before this project, webhook handling and HMAC signature verification were unfamiliar concepts to me.

By building the prototype, I learned how a webhook sender and receiver communicate, how incoming data can be validated, how signatures can be used to verify requests, and how an event-driven inventory update system differs from a polling approach.

The main challenges were understanding the request flow, handling HTTP status codes, working with signatures, and fixing Python indentation errors during refactoring.

The final prototype successfully receives signed inventory updates and provides an endpoint for checking whether a product is currently in stock.