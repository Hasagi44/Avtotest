import allure
import pytest
from sqlalchemy.orm import Session
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.fixtures.user_fixture import create_user_request
from Test_bank.src.mane.api.generators.model_generator import RandomModelGenerator
from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.user_crud import UserCrudDb


@allure.feature("Users")
@allure.story("User creation")
@pytest.mark.api
class TestCreateUser:
    @allure.title("Успешное создание пользователя")
    @pytest.mark.parametrize(
        "create_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)],
    )
    def test_create_user_valid(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username
        assert create_user_request.role == response.role

        user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db.username == create_user_request.username, "Созданого пользователя, нет в бд"

    @allure.title("Ошибка создания пользователя с невалидными данными: {param_id}")
    @pytest.mark.parametrize(
        "username,password",
        [
            ("ГАДЕМ", "DN2005Temppas"),
            ("ab", "DN2005Temppas"),
            ("am!", "DN2005Temppas"),
            ("Danil101", "DN2005TemppasП"),
            ("Danil1011", "DcD!126"),
            ("Danil23", "asd!343qq")
        ]
    )
    def test_create_user_invalid(self, db_session: Session, username: str, password: str, api_manager: ApiManager):
        create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")
        api_manager.admin_steps.create_invalid_user(create_user_request)

        user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db is None, "Пользователь создан, ошибка"
