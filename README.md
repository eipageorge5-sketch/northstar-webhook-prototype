# Northstar Inventory Webhook Prototype

## Project Overview

This project is a prototype inventory synchronization service built for the **Northstar Retail Co.** scenario.

The service demonstrates how inventory updates can be received through a **webhook** instead of repeatedly polling an external warehouse API.

A simulated warehouse sends signed inventory updates to a FastAPI application. The application validates the request, verifies its signature, processes supported events, and updates the inventory.

A separate endpoint allows users to check whether a product is currently in stock.

---

## Features

- Receive inventory updates through webhooks.
- Validate incoming data using Pydantic.
- Support the `stock.updated` event.
- Reject unsupported events.
- Verify webhook requests using HMAC SHA-256 signatures.
- Store inventory data in memory.
- Check product availability.
- Return appropriate HTTP status codes.
- Simulate a warehouse webhook sender.

---

## Project Architecture

```text
Warehouse Simulator
      │
      │ Signed Webhook Request
      ▼
POST /webhook/inventory
      │
      ▼
FastAPI Application
      │
      ├── Validate Payload
      ├── Verify HMAC Signature
      ├── Validate Event Type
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

## Project Structure

northstar-webhook-prototype/
│
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and API endpoints
│   ├── models.py        # Pydantic data models
│   └── inventory.py     # Inventory operations
│
├── sender.py            # Warehouse webhook simulator
├── requirements.txt     # Project dependencies
├── .gitignore           # Files ignored by Git
├── LEARNING_JOURNAL.md  # Learning and troubleshooting journal
└── README.md            # Project documentation

## Requirements

1.Python 3
2.FastAPI
3.Uvicorn
4.Requests

## Installation

### 1. Clone the Project
git clone <your-repository-url>

### 2. Move Into the Project Folder
cd northstar-webhook-prototype

### 3. Create a Virtual Environment
python3 -m venv .venv

### 4. Activate the Virtual Environment
#### On MacOS or Linux:
source .venv/bin/activate

#### On Windows:
.venv\Scripts\activate

### 5. Install Dependencies
pip install -r requirements.txt

## Running the Application

### Start the FastAPI server:
uvicorn app.main:app --reload

### The application will run locally at:
http://127.0.0.1:8000

### The interactive API documentation is available at:
http://127.0.0.1:8000/docs


# Sending a Webhook

## With the FastAPI server running, open another terminal.

### Activate the virtual environment:

source .venv/bin/activate

###Then run:

python3 sender.py

### The warehouse simulator will:

Create a stock.updated event.
Generate an HMAC SHA-256 signature.
Add the signature to the X-Webhook-Signature header.
Send the inventory update to the webhook endpoint.

### A successful request should return:

Status: 200


# Checking Inventory

### After sending a webhook, open:

http://127.0.0.1:8000/docs

### Use the following endpoint:

GET /inventory/{product_id}

### For example:

GET /inventory/LAP-003

The response should include the product information, quantity, and stock availability.

##Example:

{
  "product_id": "LAP-003",
  "product": "Lenovo ThinkPad",
  "quantity": 25,
  "in_stock": true
}


# HTTP Status Codes

## Status Code	                      ## Meaning

200 OK	                Request was successfully processed
400 Bad Request	        Unsupported event
401 Unauthorized	    Invalid webhook signature
404 Not Found	        Product was not found
422 Unprocessable Entity	Invalid request data

# Technologies Used

1.Python
2.FastAPI
3.Pydantic
4.Uvicorn
5.Requests
6.HMAC SHA-256
7.Git

# Learning Objectives

## The purpose of this project was to learn and understand:

-Webhook-based communication.
-Event-driven systems.
-API development with FastAPI.
-Payload validation using Pydantic.
-HTTP status codes and error handling.
-HMAC SHA-256 signature verification.
-Separation of concerns.
-Git version control.

# Limitations

## This project is a learning prototype.

### Current limitations include:

-Inventory data is stored in memory.
-Data is lost when the server restarts.
-The webhook secret is currently hard-coded for demonstration purposes.
-The application does not yet use a database.
-The application does not yet prevent duplicate webhook events.

# Future Improvements

## Possible future improvements include:

-Adding a PostgreSQL database.
-Moving the webhook secret into environment variables.
-Adding webhook event logging.
-Adding retry handling.
-Preventing duplicate webhook processing.
-Adding automated tests.
-Deploying the application to a cloud platform.

# Author

Built as part of The Meridian Pivot industry working simulation for the Northstar Retail Co. scenario.