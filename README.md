# Freelance Invoice API

A FastAPI backend project for managing freelance clients, projects, invoices, payments, and revenue reports using SQLite.

This project simulates a small backend system a freelancer or small business could use to track clients, manage projects, create invoices, record payments, and calculate unpaid balances.

## Features

* Create, view, update, and delete clients
* Create, view, update, and delete projects
* Link projects to clients
* Create, view, update, and delete invoices
* Link invoices to projects
* Create and view payments
* Link payments to invoices
* Calculate invoice balance
* Track unpaid, partially paid, and paid invoices
* View projects for a specific client
* View invoices for a specific project
* View payments for a specific invoice
* Revenue report endpoint
* Unpaid invoice report endpoint
* SQLite database storage
* Pydantic request validation
* Automatic API documentation with FastAPI

## Tech Stack

* Python
* FastAPI
* SQLite
* Pydantic
* Uvicorn

## Project Structure

```text
freelance-invoice-api/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── crud.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Database Relationships

```text
Client
  └── Project
        └── Invoice
              └── Payment
```

Relationship structure:

```text
clients.id  → projects.client_id
projects.id → invoices.project_id
invoices.id → payments.invoice_id
```

## Installation

Clone the repository:

```bash
git clone MiniTerra
cd freelance-invoice-api
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the API

Run the server from the project root:

```bash
uvicorn src.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Example API Flow

### 1. Create a client

```http
POST /clients
```

```json
{
  "name": "John Smith",
  "email": "john@example.com",
  "company": "Smith Design"
}
```

### 2. Create a project

```http
POST /projects
```

```json
{
  "client_id": 1,
  "name": "Website Redesign",
  "status": "active",
  "hourly_rate": 35
}
```

### 3. Create an invoice

```http
POST /invoices
```

```json
{
  "project_id": 1,
  "amount": 500,
  "status": "unpaid",
  "due_date": "2026-06-30"
}
```

### 4. Create a payment

```http
POST /payments
```

```json
{
  "invoice_id": 1,
  "amount": 200,
  "paid_at": "2026-06-18"
}
```

### 5. Check invoice balance

```http
GET /invoices/1/balance
```

Example response:

```json
{
  "invoice_id": 1,
  "invoice_amount": 500,
  "total_paid": 200,
  "remaining_balance": 300,
  "payment_status": "partially_paid"
}
```

## Main Endpoints

### Clients

```http
POST /clients
GET /clients
GET /clients/{client_id}
PUT /clients/{client_id}
DELETE /clients/{client_id}
```

### Projects

```http
POST /projects
GET /projects
GET /projects/{project_id}
GET /clients/{client_id}/projects
PUT /projects/{project_id}
DELETE /projects/{project_id}
```

### Invoices

```http
POST /invoices
GET /invoices
GET /invoices/unpaid
GET /invoices/{invoice_id}
GET /projects/{project_id}/invoices
PUT /invoices/{invoice_id}
DELETE /invoices/{invoice_id}
```

### Payments

```http
POST /payments
GET /payments
GET /invoices/{invoice_id}/payments
GET /invoices/{invoice_id}/balance
```

### Reports

```http
GET /reports/revenue
GET /reports/unpaid-invoices
```

## Example Revenue Report

```json
{
  "total_invoices": 3,
  "total_invoiced": 1550,
  "total_paid": 500,
  "outstanding_balance": 1050
}
```

## Running Tests

This project includes automated API tests using `pytest` and FastAPI's `TestClient`.

Run tests from the project root:

```bash
pytest

## What I Learned

While building this project, I practiced:

* Building APIs with FastAPI
* Creating CRUD endpoints
* Structuring a backend project
* Using SQLite with Python
* Creating related database tables
* Using foreign keys
* Working with one-to-many relationships
* Handling HTTP errors
* Validating request data with Pydantic
* Calculating invoice balances
* Using SQL `SUM()`
* Using `COALESCE()` for safe calculations
* Creating business report endpoints
