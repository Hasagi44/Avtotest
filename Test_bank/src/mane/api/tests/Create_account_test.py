import allure
import pytest
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest


@allure.feature("Accounts")
@allure.story("Account creation")
@pytest.mark.api
class TestCreateAccount():
    @allure.title("Успешное создание банковского счёта")
    def test_create_account(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0


        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db.id == response.id, "Аккаунт не создан id аккаунта нет в бд"
        assert account_from_db.balance is not None, "Поле баланча для созданного аккаунта отсутствует в бд"
