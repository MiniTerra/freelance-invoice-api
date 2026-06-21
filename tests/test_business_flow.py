from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_full_invoice_payment_flow():
    #1. Create client
    client_response = client.post(
        "/clients",
        json={
            "name": "Flow Test CLient",
            "email": "flow@gmail.com",
            "company": "FLow Company"
        }
    )

    assert client_response.status_code == 200

    client_data = client_response.json()
    client_id = client_data["client"]["id"]

    #2. Create project fro that client
    project_response = client.post(
        "/projects",
        json={
            "client_id": client_id,
            "name": "Flow Test Project",
            "status": "active",
            "hourly_rate": 50
        }
    )

    assert project_response.status_code == 200

    project_data = project_response.json()
    project_id = project_data["project"]["id"]

    #3. Create invoice for that project
    invoice_response = client.post(
        "/invoices",
        json={
            "project_id": project_id,
            "amount": 500,
            "status": "unpaid",
            "due_date": "2026-06-30"
        }
    )

    assert invoice_response.status_code == 200

    invoice_data = invoice_response.json()
    invoice_id = invoice_data["invoice"]["id"]


    #4. Add partial payment
    payment_response = client.post(
        "/payments",
        json={
            "invoice_id": invoice_id,
            "amount": 200,
            "paid_at": "2026-06-18"
        }
    )

    assert payment_response.status_code == 200

    #5. Check balance
    balance_response = client.get(f"invoices/{invoice_id}/balance")

    assert balance_response.status_code == 200

    balance_data = balance_response.json()

    assert balance_data["invoice_amount"] == 500
    assert balance_data["total_paid"] == 200
    assert balance_data["remaining_balance"] == 300
    assert balance_data["payment_status"] == "partially_paid"










