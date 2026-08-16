import json

import requests

from Test_bank.src.mane.api.configs.config import Config
from Test_bank.src.mane.api.foundation.http_requester import HttpRequester
from Test_bank.src.mane.api.models.base_model import BaseModel
from typing import Optional
from requests import Response
import allure


class CrudRequester(HttpRequester):
    def post(self, model: Optional[BaseModel]) -> Response:
        body = model.model_dump() if model is not None else ""
        url = f"{Config.fetch('backendUrl')}{self.endpoint.value.url}"

        with allure.step(f"POST {url}"):
            allure.attach(
                json.dumps(body, ensure_ascii=False, indent=2),
                "Request body",
                allure.attachment_type.JSON,
            )
            response = requests.post(
                url=url,
                headers=self.request_spec,
                json=body,
                timeout=float(Config.fetch("requestTimeout", 10)),
            )
            allure.attach(
                response.text,
                "Response body",
                allure.attachment_type.JSON,
            )
            self.response_spec(response)
        return response

    def delete(self, user_id: int) -> Response:
        url = f"{Config.fetch('backendUrl')}{self.endpoint.value.url}/{user_id}"
        with allure.step(f"DELETE {url}"):
            response = requests.delete(
                url=url,
                headers=self.request_spec,
                timeout=float(Config.fetch("requestTimeout", 10)),
            )
            allure.attach(
                response.text,
                "Response body",
                allure.attachment_type.JSON,
            )
            self.response_spec(response)
        return response
