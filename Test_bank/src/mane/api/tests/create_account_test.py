import allure
import pytest
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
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

        assert response.balance == 0, "Ожидали нулевой баланс нового счёта"

        account_from_db = AccountCrudDb.get_account_by_id(db_session, response.id)
        assert account_from_db, "Ожидали найти созданный счёт в БД"
        assert account_from_db.id == response.id, "Ожидали совпадение ID счёта в API и БД"
        assert account_from_db.balance == response.balance, "Ожидали совпадение баланса счёта в API и БД"
