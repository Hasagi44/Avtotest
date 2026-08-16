import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.models.create_account_response import CreateAccountResponse
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.models.deposit_request import DepositRequest


@allure.feature("Accounts")
@allure.story("Deposit")
@pytest.mark.api
class TestDepositAccount:
    @allure.title("Успешное пополнение банковского счёта")
    def test_deposit_account_valid(
        self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        created_account: CreateAccountResponse
    ):
        deposit_request = DepositRequest(
            accountId=created_account.id,
            amount=1500.5
        )

        response = api_manager.user_steps.deposit_account(
            create_user_request,
            deposit_request
        )

        assert response.id == created_account.id
        assert response.balance == created_account.balance + deposit_request.amount

        account_from_db = AccountCrudDb.get_account_by_id(db_session, created_account.id)
        assert account_from_db is not None, "Счёт не найден в БД"
        assert account_from_db.balance == response.balance

    @allure.title("Ошибка пополнения несуществующего счёта")
    def test_deposit_nonexistent_account(
        self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest
    ):
        nonexistent_account_id = 999999999
        deposit_request = DepositRequest(
            accountId=nonexistent_account_id,
            amount=1500.5
        )

        api_manager.user_steps.deposit_to_nonexistent_account(
            create_user_request,
            deposit_request
        )

        account_from_db = AccountCrudDb.get_account_by_id(db_session, nonexistent_account_id)
        assert account_from_db is None, "Несуществующий счёт найден в БД"
