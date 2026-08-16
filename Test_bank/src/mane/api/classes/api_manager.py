from typing import List, Any

from Test_bank.src.mane.api.steps.admin_steps import AdminSteps
from Test_bank.src.mane.api.steps.user_steps import UserSteps

class ApiManager:
    def __init__(self, created_obj: List[Any]):
        self.admin_steps = AdminSteps(created_obj)
        self.user_steps = UserSteps(created_obj)