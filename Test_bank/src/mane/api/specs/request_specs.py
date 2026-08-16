from wsgiref import headers

import requests

from Test_bank.src.mane.api.configs.config import Config
from Test_bank.src.mane.api.models.login_user_request import LoginUserRequest
from Test_bank.src.mane.api.models.login_user_response import LoginUserResponse


class RequestSpec:
    @staticmethod
    def base_heders():
        return {
            "Content-Type": "application/json",
            "accept": "application/json"
        }

    @staticmethod
    def auth_heders(username: str, password: str):
        request = LoginUserRequest(username=username, password=password)
        response = requests.post(
            url=f"{Config.fetch('backendUrl')}auth/token/login",
            json=request.model_dump(),
            headers=RequestSpec.base_heders(),
            timeout=float(Config.fetch("requestTimeout", 10))
        )
        if response.status_code == 200:
            response_data = LoginUserResponse(**response.json())
            token = response_data.token
            headers = RequestSpec.base_heders()
            headers["Authorization"] = f"Bearer {token}"
            return headers
        raise Exception("Failed to login")

    @staticmethod
    def unauth_heders():
        return RequestSpec.base_heders()
