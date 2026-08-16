from http import HTTPStatus

from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.models.create_user_response import CreateUserResponse
from Test_bank.src.mane.api.requests.requester import Requester
import requests

class CreateUserRequester(Requester):
    def post(self, create_user_request: CreateUserRequest):
        url=f"{self.base_url}/admin/create"
        response = requests.post(
            url=url,
            json=create_user_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return CreateUserResponse(**response.json())
        return response