from Test_bank.src.mane.api.models.base_model import BaseModel

class CreateAccountResponse(BaseModel):
    id: int
    number: str
    balance: float