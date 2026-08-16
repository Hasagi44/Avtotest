from requests import Response
from http import HTTPStatus

class ResponseSpecs:
    @staticmethod
    def request_ok():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.OK, (
                f"Ожидали статус 200 OK, получили {response.status_code}: {response.text}"
            )
        return confirm

    @staticmethod
    def request_created():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CREATED, (
                f"Ожидали статус 201 Created, получили {response.status_code}: {response.text}"
            )
        return confirm

    @staticmethod
    def request_bad():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.BAD_REQUEST, (
                f"Ожидали статус 400 Bad Request, получили {response.status_code}: {response.text}"
            )
        return confirm

    @staticmethod
    def request_not_found():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.NOT_FOUND, (
                f"Ожидали статус 404 Not Found, получили {response.status_code}: {response.text}"
            )
        return confirm

    @staticmethod
    def request_unprocessable_entity():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, (
                f"Ожидали статус 422 Unprocessable Entity, получили {response.status_code}: {response.text}"
            )
        return confirm
