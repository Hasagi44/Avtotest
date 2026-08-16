import allure
import pytest

@allure.feature("Authorization")
@allure.story("User login")
@pytest.mark.api
class TestUserLogin():
    @allure.title("Успешная авторизация администратора")
    def test_login_admin(self, api_manager):
        response = api_manager.admin_steps.login_admin()

        assert response.user.username == "admin", "Ожидали авторизацию под учётной записью администратора"
        assert response.user.role == "ROLE_ADMIN", "Ожидали роль администратора в ответе авторизации"

    @allure.title("Успешная авторизация пользователя")
    def test_login_user(self, api_manager, create_user_request):
        response = api_manager.admin_steps.login_user(create_user_request)

        assert create_user_request.username == response.user.username, "Ожидали авторизацию созданного пользователя"
        assert response.user.role == "ROLE_USER", "Ожидали пользовательскую роль в ответе авторизации"
