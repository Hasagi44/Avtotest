import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.generators.test_data_generator import TestDataGenerator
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
        transfer_amount = TestDataGenerator.positive_amount()
        deposit_request = DepositRequest(
            accountId=source_account.id,
            amount=transfer_amount
        )
        api_manager.user_steps.deposit_account(create_user_request, deposit_request)

        transfer_request = TransferRequest(
            fromAccountId=source_account.id,
            toAccountId=target_account.id,
            amount=transfer_amount
        )
        response = api_manager.user_steps.transfer_between_accounts(
            create_user_request,
            transfer_request
        )

        assert response.fromAccountId == source_account.id, "Ожидали списание со счёта отправителя"
        assert response.toAccountId == target_account.id, "Ожидали зачисление на счёт получателя"
        assert response.fromAccountIdBalance == 0, "Ожидали нулевой остаток на счёте отправителя"

        source_account_from_db = AccountCrudDb.get_account_by_id(db_session, source_account.id)
        target_account_from_db = AccountCrudDb.get_account_by_id(db_session, target_account.id)
        assert source_account_from_db, "Ожидали найти счёт отправителя в БД"
        assert target_account_from_db, "Ожидали найти счёт получателя в БД"
        assert source_account_from_db.balance == response.fromAccountIdBalance, "Ожидали совпадение баланса отправителя в API и БД"
        assert target_account_from_db.balance == transfer_request.amount, "Ожидали зачисление всей суммы перевода получателю"

    @allure.title("Ошибка перевода при недостаточном балансе")
    @pytest.mark.parametrize("transfer_amount", [700.0])
    def test_transfer_with_insufficient_funds(
        self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        created_accounts: list[CreateAccountResponse],
        transfer_amount: float
    ):
        source_account, target_account = created_accounts
        transfer_request = TransferRequest(
            fromAccountId=source_account.id,
            toAccountId=target_account.id,
            amount=transfer_amount
        )

        api_manager.user_steps.transfer_with_insufficient_funds(
            create_user_request,
            transfer_request
        )

        source_account_from_db = AccountCrudDb.get_account_by_id(db_session, source_account.id)
        target_account_from_db = AccountCrudDb.get_account_by_id(db_session, target_account.id)
        assert source_account_from_db, "Ожидали найти счёт отправителя в БД"
        assert target_account_from_db, "Ожидали найти счёт получателя в БД"
        assert source_account_from_db.balance == source_account.balance, "Ожидали неизменный баланс отправителя после отклонённого перевода"
        assert target_account_from_db.balance == target_account.balance, "Ожидали неизменный баланс получателя после отклонённого перевода"
