import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.models.create_account_response import CreateAccountResponse
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.models.deposit_request import DepositRequest
from Test_bank.src.mane.api.models.transfer_request import TransferRequest


@allure.feature("Accounts")
@allure.story("Transfer")
@pytest.mark.api
class TestTransferAccount:
    @allure.title("Успешный перевод между банковскими счетами")
    def test_transfer_between_accounts_valid(
        self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        created_accounts: list[CreateAccountResponse]
    ):
        source_account, target_account = created_accounts
        deposit_request = DepositRequest(
            accountId=source_account.id,
            amount=2000.0
        )
        api_manager.user_steps.deposit_account(create_user_request, deposit_request)

        transfer_request = TransferRequest(
            fromAccountId=source_account.id,
            toAccountId=target_account.id,
            amount=700.0
        )
        response = api_manager.user_steps.transfer_between_accounts(
            create_user_request,
            transfer_request
        )

        expected_source_balance = deposit_request.amount - transfer_request.amount
        expected_target_balance = target_account.balance + transfer_request.amount

        assert response.fromAccountId == source_account.id
        assert response.toAccountId == target_account.id
        assert response.fromAccountIdBalance == expected_source_balance

        source_account_from_db = AccountCrudDb.get_account_by_id(db_session, source_account.id)
        target_account_from_db = AccountCrudDb.get_account_by_id(db_session, target_account.id)
        assert source_account_from_db is not None, "Счёт отправителя не найден в БД"
        assert target_account_from_db is not None, "Счёт получателя не найден в БД"
        assert source_account_from_db.balance == expected_source_balance
        assert target_account_from_db.balance == expected_target_balance

    @allure.title("Ошибка перевода при недостаточном балансе")
    def test_transfer_with_insufficient_funds(
        self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        created_accounts: list[CreateAccountResponse]
    ):
        source_account, target_account = created_accounts
        transfer_request = TransferRequest(
            fromAccountId=source_account.id,
            toAccountId=target_account.id,
            amount=700.0
        )

        api_manager.user_steps.transfer_with_insufficient_funds(
            create_user_request,
            transfer_request
        )

        source_account_from_db = AccountCrudDb.get_account_by_id(db_session, source_account.id)
        target_account_from_db = AccountCrudDb.get_account_by_id(db_session, target_account.id)
        assert source_account_from_db is not None, "Счёт отправителя не найден в БД"
        assert target_account_from_db is not None, "Счёт получателя не найден в БД"
        assert source_account_from_db.balance == source_account.balance
        assert target_account_from_db.balance == target_account.balance
