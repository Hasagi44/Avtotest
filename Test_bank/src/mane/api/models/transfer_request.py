from Test_bank.src.mane.api.models.base_model import BaseModel


class TransferRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: float
