from Test_bank.src.mane.api.models.base_model import BaseModel


class CreditRequest(BaseModel):
    accountId: int
    amount: float
    termMonths: int
