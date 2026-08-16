import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.generators.test_data_generator import TestDataGenerator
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
            amount=TestDataGenerator.positive_amount()
        )

        response = api_manager.user_steps.deposit_account(
            create_user_request,
            deposit_request
        )

        assert response.id == created_account.id, "Ожидали пополнение выбранного банковского счёта"
        assert response.balance == deposit_request.amount, "Ожидали баланс счёта, равный внесённой сумме"

        account_from_db = AccountCrudDb.get_account_by_id(db_session, created_account.id)
        assert account_from_db, "Ожидали найти пополненный счёт в БД"
        assert account_from_db.balance == response.balance, "Ожидали совпадение баланса счёта в API и БД"

    @allure.title("Ошибка пополнения несуществующего счёта")
    @pytest.mark.parametrize(
        "nonexistent_account_id,deposit_amount",
        [(999999999, 1500.5)]
    )
    def test_deposit_nonexistent_account(
        self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        nonexistent_account_id: int,
        deposit_amount: float
    ):
        deposit_request = DepositRequest(
            accountId=nonexistent_account_id,
            amount=deposit_amount
        )

        api_manager.user_steps.deposit_to_nonexistent_account(
            create_user_request,
            deposit_request
        )

        account_from_db = AccountCrudDb.get_account_by_id(db_session, nonexistent_account_id)
        assert not account_from_db, "Ожидали, что несуществующий счёт отсутствует в БД"
