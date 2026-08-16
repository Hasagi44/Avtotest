import allure
import pytest
from Test_bank.src.mane.api.models.login_user_request import LoginUserRequest

@allure.feature("Authorization")
@allure.story("User login")
@pytest.mark.api
class TestUserLogin():
    @allure.title("Успешная авторизация администратора")
    def test_login_admin(self, api_manager):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(login_user_request)

        assert login_user_request.username == response.user.username
        assert response.user.role == "ROLE_ADMIN"

    @allure.title("Успешная авторизация пользователя")
    def test_login_user(self, api_manager, create_user_request):
        response = api_manager.admin_steps.login_user(create_user_request)

        assert create_user_request.username == response.user.username
        assert response.user.role == "ROLE_USER"
