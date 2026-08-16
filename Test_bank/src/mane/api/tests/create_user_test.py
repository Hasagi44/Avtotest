import allure
import pytest
from sqlalchemy.orm import Session
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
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

        assert create_user_request.username == response.username, "Ожидали созданного пользователя с переданным username"
        assert create_user_request.role == response.role, "Ожидали созданного пользователя с переданной ролью"

        user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db, "Ожидали найти созданного пользователя в БД"
        assert user_from_db.username == create_user_request.username, "Ожидали совпадение username пользователя в API и БД"

    @allure.title("Ошибка создания пользователя с невалидными данными: {param_id}")
    @pytest.mark.parametrize(
        "username,password,role",
        [
            ("ГАДЕМ", "DN2005Temppas", "ROLE_USER"),
            ("ab", "DN2005Temppas", "ROLE_USER"),
            ("am!", "DN2005Temppas", "ROLE_USER"),
            ("Danil101", "DN2005TemppasП", "ROLE_USER"),
            ("Danil1011", "DcD!126", "ROLE_USER"),
            ("Danil23", "asd!343qq", "ROLE_USER")
        ]
    )
    def test_create_user_invalid(
        self,
        db_session: Session,
        username: str,
        password: str,
        role: str,
        api_manager: ApiManager
    ):
        create_user_request = CreateUserRequest(username=username, password=password, role=role)
        api_manager.admin_steps.create_invalid_user(create_user_request)

        user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        assert not user_from_db, "Ожидали, что пользователь с невалидными данными не появится в БД"
