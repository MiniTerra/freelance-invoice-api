from fastapi import FastAPI, HTTPException

from src.crud import (
    add_client,
    add_project,
    delete_client_by_id,
    delete_project_by_id,
    get_all_clients,
    get_all_projects,
    get_client_by_id,
    get_project_by_id,
    get_projects_by_client_id,
    update_client_by_id,
    update_project_by_id,
    add_invoice,
    get_all_invoices,
    get_invoice_by_id,
    get_invoices_by_project_id,
    get_unpaid_invoices,
    update_invoice_by_id,
    delete_invoice_by_id,
    add_payment,
    get_all_payments,
    get_payments_by_invoice_id,
    get_invoice_balance,
    get_revenue_report,
    get_unpaid_invoice_report
)
from src.database import create_tables
from src.models import Client, Project, Invoice, Payment

app = FastAPI()

create_tables()


@app.get("/")
def home():
    return {"message": "Welcome to the Freelance Invoice API"}


@app.post("/clients")
def create_client(client: Client):
    new_client = add_client(client.name, client.email, client.company)

    return {"message": "Client created successfully.", "client": new_client}


@app.get("/clients")
def get_clients():
    return get_all_clients()


@app.get("/clients/{client_id}")
def get_client(client_id: int):
    client = get_client_by_id(client_id)

    if client is None:
        raise HTTPException(status_code=404, detail="Client not found")

    return client


@app.put("/client/{client_id}")
def update_client(client_id: int, client: Client):
    updated_client = update_client_by_id(
        client_id, client.name, client.email, client.company
    )

    if updated_client is None:
        raise HTTPException(status_code=404, detail="Client not found")

    return {"message": "Client updated successfully.", "client": updated_client}


@app.delete("/client/{client_id}")
def delete_client(client_id: int):
    deleted_client = delete_client_by_id(client_id)

    if delete_client is None:
        raise HTTPException(status_code=404, detail="Client not found")

    return {"message": "Client successfully deleted.", "client": deleted_client}


@app.post("/projects")
def create_project(project: Project):
    new_project = add_project(
        project.client_id, project.name, project.status, project.hourly_rate
    )

    if new_project is None:
        raise HTTPException(status_code=404, detail="Client not found")

    return {"message": "Project created successfully.", "project": new_project}


@app.get("/projects")
def get_projects():
    return get_all_projects()


@app.get("/clients/{client_id}/projects")
def get_client_projects(client_id: int):
    projects = get_projects_by_client_id(client_id)

    if projects is None:
        raise HTTPException(
            status_code=404,
            detail="Client not found"
        )
    
    return projects


@app.get("/projects/{project_id}")
def get_project(project_id: int):
    project = get_project_by_id(project_id)

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    return project


@app.put("/projects/{project_id}")
def update_project(project_id: int, project: Project):
    updated_project = update_project_by_id(
        project_id,
        project.client_id,
        project.name,
        project.status,
        project.hourly_rate
    )

    if updated_project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    if updated_project == "client_not_found":
        raise HTTPException(
            status_code=404,
            detail="Client not found"
        )
    
    return {"message": "Project updated successfully", "project": updated_project}


@app.delete("/projects/{project_id}")
def delete_project(project_id: int):
    deleted_project = delete_project_by_id(project_id)

    if deleted_project is None:
        raise HTTPException(
            status_code=404,
            detail = "Project not found"
        )
    
    return {"message": "Project deleted successfully", "project": deleted_project}


@app.post("/invoices")
def create_invoice(invoice: Invoice):
    new_invoice = add_invoice(
        invoice.project_id,
        invoice.amount,
        invoice.status,
        invoice.due_date
    )

    if new_invoice is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    return {
        "message": "Invoice created successfully.",
        "invoice": new_invoice
    }


@app.get("/invoices")
def get_invoices():
    return get_all_invoices()


@app.get("/invoices/unpaid")
def unpaid_invoices():
    return get_unpaid_invoices()


@app.get("/projects/{project_id}/invoices")
def get_project_invoices(project_id: int):
    invoices = get_invoices_by_project_id(project_id)

    if invoices is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    return invoices


@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: int):
    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )
    
    return invoice


@app.put("/invoices/{invoice_id}")
def update_invoice(invoice_id: int, invoice: Invoice):
    updated_invoice = update_invoice_by_id(
        invoice_id,
        invoice.project_id,
        invoice.amount,
        invoice.status,
        invoice.due_date
    )

    if updated_invoice == "project_not_found":
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    if updated_invoice is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )
    
    return {
        "message": "Invoice updated successfully.",
        "invoice": updated_invoice
    }


@app.delete("/invoices/{invoice_id}")
def delete_invoice(invoice_id: int):
    deleted_invoice = delete_invoice_by_id(invoice_id)

    if deleted_invoice is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )
    
    return {
        "message": "Invoice deleted successfully.",
        "invoice": deleted_invoice
    }


@app.post("/payments")
def create_payment(payment: Payment):
    new_payment = add_payment(
        payment.invoice_id,
        payment.amount,
        payment.paid_at
    )

    if new_payment is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )
    
    return {
        "message": "Payment created successfully.",
        "payment": new_payment
    }


@app.get("/payments")
def get_payments():
    return get_all_payments()


@app.get("/invoices/{invoice_id}/payments")
def get_invoice_payments(invoice_id: int):
    payments = get_payments_by_invoice_id(invoice_id)

    if payments is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )
    
    return payments


@app.get("/invoices/{invoice_id}/balance")
def invoice_balance(invoice_id: int):
    balance = get_invoice_balance(invoice_id)

    if balance is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )
    
    return balance


@app.get("/reports/revenue")
def revenue_report():
    return get_revenue_report()


@app.get("/reports/unpaid-invoices")
def unpaid_invoices_report():
    return get_unpaid_invoice_report()


