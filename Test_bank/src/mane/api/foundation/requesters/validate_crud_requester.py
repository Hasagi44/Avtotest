from Test_bank.src.mane.api.foundation.http_requester import HttpRequester
from Test_bank.src.mane.api.foundation.requesters.crud_requester import CrudRequester
from Test_bank.src.mane.api.models.base_model import BaseModel
from typing import Optional
import allure

from Test_bank.src.mane.api.configs.config import Config


class ValidateCrudRequester(HttpRequester):
    def __init__(self, request_spec, endpoint, response_spec):
        super().__init__(request_spec, endpoint, response_spec)
        self.crud_requester = CrudRequester(
            request_spec = request_spec,
            endpoint = endpoint,
            response_spec = response_spec
        )


    def post(self, model: Optional[BaseModel]) -> BaseModel:
        response = self.crud_requester.post(model)
        with allure.step(f"POST {Config.fetch("backendUrl")}{self.endpoint.value.url} and Validated Model"):
            allure.attach(f"Valideted Model response: {self.endpoint.value.response_model.__name__}")

        return self.endpoint.value.response_model.model_validate(response.json())

    def delete(self, user_id: int):
        response = self.crud_requester.delete(user_id)
        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())
