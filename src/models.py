from pydantic import BaseModel, Field


class Client(BaseModel):
    name: str = Field(min_length=1)
    email: str = Field(min_length=1)
    company: str | None = None


class Project(BaseModel):
    client_id: int = Field(gt=0)
    name: str = Field(min_length=1)
    status: str = Field(min_length=1)
    hourly_rate: float = Field(gt=0)


class Invoice(BaseModel):
    project_id:  int = Field(gt=0)
    amount: float = Field(gt=0)
    status: str = Field(min_length=1)
    due_date: str = Field(min_length=1)


class Payment(BaseModel):
    invoice_id: int = Field(gt=0)
    amount: float = Field(gt=0)
    paid_at: str | None = None


