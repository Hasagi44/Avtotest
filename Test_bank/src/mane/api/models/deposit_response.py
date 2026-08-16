from Test_bank.src.mane.api.models.base_model import BaseModel


class DepositResponse(BaseModel):
    id: int
    balance: float
