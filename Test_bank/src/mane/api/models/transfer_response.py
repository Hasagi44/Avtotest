from Test_bank.src.mane.api.models.base_model import BaseModel


class TransferResponse(BaseModel):
    fromAccountId: int
    toAccountId: int
    fromAccountIdBalance: float
