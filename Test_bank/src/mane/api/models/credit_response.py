from Test_bank.src.mane.api.models.base_model import BaseModel


class CreditResponse(BaseModel):
    # Swagger declares accountId, but the backend currently returns id.
    id: int
    amount: float
    termMonths: int
    balance: float
    creditId: int
