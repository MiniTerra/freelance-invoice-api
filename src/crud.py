from datetime import date

from src.database import connect_db
    

def add_client(name: str, email: str, company: str | None):
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO clients (name, email, company)
            VALUES (?, ?, ?)
            """,
            (name, email, company),
        )

        conn.commit()

        client_id = cursor.lastrowid

        return {"id": client_id, "name": name, "email": email, "company": company}


def get_all_clients():
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM clients
            ORDER BY id DESC
            """
        )

        clients = cursor.fetchall()

        return [dict(client) for client in clients]


def get_client_by_id(client_id: int):
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM clients
            WHERE id = ?
            """,
            (client_id,),
        )

        client = cursor.fetchone()

        if client is None:
            return None

        return dict(client)


def update_client_by_id(client_id: int, name: str, email: str, company: str | None):
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE clients
            SET name = ?, email = ?, company = ?
            WHERE id = ?
            """,
            (name, email, company, client_id),
        )

        conn.commit()

        if cursor.rowcount == 0:
            return None

        return get_client_by_id(client_id)


def delete_client_by_id(client_id: int):
    client = get_client_by_id(client_id)

    if client is None:
        return None

    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM clients
            WHERE id = ?
            """,
            (client_id,),
        )

        conn.commit()

    return client


def add_project(client_id: int, name: str, status: str, hourly_rate: float):
    client = get_client_by_id(client_id)

    if client is None:
        return None

    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO projects (client_id, name, status, hourly_rate)
            VALUES (?, ?, ?, ?)
            """,
            (client_id, name, status, hourly_rate),
        )

        conn.commit()

        project_id = cursor.lastrowid

        return {
            "id": project_id,
            "client_id": client_id,
            "name": name,
            "status": status,
            "hourly_rate": hourly_rate,
        }


def get_all_projects():
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM projects
            ORDER BY id DESC
            """
        )

        projects = cursor.fetchall()

        return [dict(project) for project in projects]


def get_project_by_id(project_id: int):
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM projects
            WHERE id = ?
            """,
            (project_id,),
        )

        project = cursor.fetchone()

        if project is None:
            return None

        return dict(project)


def get_projects_by_client_id(client_id: int):
    client = get_client_by_id(client_id)

    if client is None:
        return None

    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM projects
            WHERE client_id = ?
            ORDER BY id DESC
            """,
            (client_id,),
        )

        projects = cursor.fetchall()

        return [dict(project) for project in projects]


def update_project_by_id(
    project_id: int, client_id: int, name: str, status: str, hourly_rate: float
):
    client = get_client_by_id(client_id)

    if client is None:
        return "client_not_found"

    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE projects
            SET client_id = ?, name = ?, status = ?, hourly_rate = ?
            WHERE id = ?
            """,
            (client_id, name, status, hourly_rate, project_id),
        )

        conn.commit()

        if cursor.rowcount == 0:
            return None

        return get_project_by_id(project_id)


def delete_project_by_id(project_id: int):
    project = get_project_by_id(project_id)

    if project is None:
        return None

    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM projects
            WHERE id = ?
            """,
            (project_id,),
        )

        conn.commit()

    return project


def add_invoice(project_id: int, amount: float, status: str, due_date: str):
    project = get_project_by_id(project_id)

    if project is None:
        return None
    
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO invoices (project_id, amount, status, due_date)
            VALUES (?, ?, ?, ?)
            """,
            (project_id, amount, status, due_date)
        )

        conn.commit()

        invoice_id = cursor.lastrowid

        return {
            "id": invoice_id,
            "project_id": project_id,
            "amount": amount,
            "status": status,
            "due_date": due_date
        }
    

def get_all_invoices():
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM invoices
            ORDER BY id DESC
            """
        )
    
        invoices = cursor.fetchall()

        return [dict(invoice) for invoice in invoices]
    

def get_invoice_by_id(invoice_id: int):
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM invoices
            WHERE id = ?
            """,
            (invoice_id,)
        )

        invoice = cursor.fetchone()

        if invoice is None:
            return None
        
        return dict(invoice)


def get_invoices_by_project_id(project_id: int):
    project = get_project_by_id(project_id)

    if project is None:
        return None
    
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM invoices
            WHERE project_id = ?
            ORDER BY id DESC
            """,
            (project_id,)
        )

        invoices = cursor.fetchall()

        return [dict(invoice) for invoice in invoices]


def get_unpaid_invoices():
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM invoices
            WHERE LOWER(status) != 'paid'
            ORDER BY due_date ASC
            """
        )

        invoices = cursor.fetchall()

        return [dict(invoice) for invoice in invoices]
    

def update_invoice_by_id(invoice_id: int, project_id: int, amount: float, status: str, due_date: str):
    project = get_project_by_id(project_id)

    if project is None:
        return "project_not_found"
    
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE invoices
            SET project_id = ?, amount = ?, status = ?, due_date = ?
            WHERE id = ?
            """,
            (project_id, amount, status, due_date, invoice_id)
        )

        conn.commit()

        if cursor.rowcount == 0:
            return None
        
        return get_invoice_by_id(invoice_id)
    

def delete_invoice_by_id(invoice_id: int):
    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        return None
    
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM invoices
            WHERE id = ?
            """,
            (invoice_id,)
        )

        conn.commit()

    return invoice


def add_payment(invoice_id: int, amount: float, paid_at: str | None):
    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        return None
    
    if paid_at is None:
        paid_at = date.today().isoformat()

    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO payments (invoice_id, amount, paid_at)
            VALUES (?, ?, ?)
            """,
            (invoice_id, amount, paid_at)
        )

        conn.commit()

        payment_id = cursor.lastrowid

        return {
            "id": payment_id,
            "invoice_id": invoice_id,
            "amount": amount,
            "paid_at": paid_at
        }
    

def get_all_payments():
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM payments
            ORDER BY id DESC
            """
        )

        payments = cursor.fetchall()

        return [dict(payment) for payment in payments]
    

def get_payments_by_invoice_id(invoice_id: int):
    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        return None
    
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM payments
            WHERE invoice_id = ?
            ORDER BY paid_at DESC, id DESC
            """,
            (invoice_id,)
        )

        payments = cursor.fetchall()

        return [dict(payment) for payment in payments]
    

def get_invoice_balance(invoice_id: int):
    invoice = get_invoice_by_id(invoice_id)

    if invoice is None:
        return None
    
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COALESCE(SUM(amount), 0) AS total_paid
            FROM payments
            WHERE invoice_id = ?
            """,
            (invoice_id,)
        )

        result = cursor.fetchone()

        invoice_amount = invoice["amount"]
        total_paid = result["total_paid"]
        remaining_balance = invoice_amount - total_paid

        if remaining_balance <= 0:
            payment_status = "paid"
        elif total_paid > 0:
            payment_status = "partially paid"
        else:
            payment_status = "unpaid"

        return {
            "invoice_id": invoice_id,
            "invoice_amount": invoice_amount,
            "total_paid": total_paid,
            "remaining_balance": remaining_balance,
            "payment_status": payment_status
        }


def get_revenue_report():
    with connect_db() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT COALESCE(SUM(amount), 0) AS total_invoiced
            FROM invoices
            """
        )

        total_invoiced = cursor.fetchone()["total_invoiced"]

        cursor.execute(
            """
            SELECT COALESCE(SUM(amount), 0) AS total_paid
            FROM payments
            """
        )

        total_paid = cursor.fetchone()["total_paid"]

        cursor.execute(
            """
            SELECT COUNT(*) AS total_invoices
            FROM invoices
            """
        )

        total_invoices = cursor.fetchone()["total_invoices"]

        outstanding_balance = total_invoiced - total_paid

        return {
            "total_invoices": total_invoices,
            "total_invoiced": total_invoiced,
            "total_paid": total_paid,
            "outstanding_balance": outstanding_balance
        }
    

def get_unpaid_invoice_report():
    invoices = get_all_invoices()

    unpaid_invoices = []

    for invoice in invoices:
        balance = get_invoice_balance(invoice["id"])
        
        if balance["remaining_balance"] > 0:
            unpaid_invoices.append({
                "invoice_id": invoice["id"],
                "project_id": invoice["project_id"],
                "invoice_amount": balance["invoice_amount"],
                "total_paid": balance["total_paid"],
                "remaining_balance": balance["remaining_balance"],
                "payment_status": balance["payment_status"],
                "due_date": invoice["due_date"],
                "invoice_status": invoice["status"]
            })

    return unpaid_invoices
