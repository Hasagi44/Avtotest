from Test_bank.src.mane.api.models.base_model import BaseModel


class User(BaseModel):
    username: str
    role: str

class LoginUserResponse(BaseModel):
    token: str
    user: User