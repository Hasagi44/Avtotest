from Test_bank.src.mane.api.models.base_model import BaseModel


class LoginUserRequest(BaseModel):
    username: str
    password: str