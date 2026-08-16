import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.db.crud.credit_crud import CreditCrudDb
from Test_bank.src.mane.api.models.create_account_response import CreateAccountResponse
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.models.credit_repay_request import CreditRepayRequest
from Test_bank.src.mane.api.models.credit_response import CreditResponse
from Test_bank.src.mane.api.models.deposit_request import DepositRequest


@allure.feature("Credits")
@allure.story("Credit repayment")
@pytest.mark.api
class TestCreditRepay:
    @allure.title("Успешное полное погашение кредита")
    def test_repay_credit_valid(
        self,
        db_session: Session,
        api_manager: ApiManager,
        credit_user_request: CreateUserRequest,
        credit_account: CreateAccountResponse,
        active_credit: CreditResponse
    ):
        repay_request = CreditRepayRequest(
            creditId=active_credit.creditId,
            accountId=credit_account.id,
            amount=active_credit.amount
        )

        response = api_manager.user_steps.repay_credit(
            credit_user_request,
            repay_request
        )

        assert response.creditId == active_credit.creditId, "Ожидали погашение выбранного кредита"
        assert response.amountDeposited == repay_request.amount, "Ожидали внесение полной суммы погашения"

        credit_from_db = CreditCrudDb.get_credit_by_id(db_session, active_credit.creditId)
        account_from_db = AccountCrudDb.get_account_by_id(db_session, credit_account.id)
        assert credit_from_db, "Ожидали найти погашенный кредит в БД"
        assert account_from_db, "Ожидали найти банковский счёт в БД"
        assert credit_from_db.balance == 0, "Ожидали нулевой остаток долга после полного погашения"
        assert account_from_db.balance == 0, "Ожидали списание полной суммы кредита со счёта"

    @allure.title("Ошибка погашения суммой больше остатка долга")
    @pytest.mark.parametrize("deposit_amount,repay_amount", [(1000.0, 6000.0)])
    def test_repay_credit_over_debt(
        self,
        db_session: Session,
        api_manager: ApiManager,
        credit_user_request: CreateUserRequest,
        credit_account: CreateAccountResponse,
        active_credit: CreditResponse,
        deposit_amount: float,
        repay_amount: float
    ):
        deposit_request = DepositRequest(
            accountId=credit_account.id,
            amount=deposit_amount
        )
        deposit_response = api_manager.user_steps.deposit_account(
            credit_user_request,
            deposit_request
        )
        repay_request = CreditRepayRequest(
            creditId=active_credit.creditId,
            accountId=credit_account.id,
            amount=repay_amount
        )

        api_manager.user_steps.repay_credit_over_debt(
            credit_user_request,
            repay_request
        )

        credit_from_db = CreditCrudDb.get_credit_by_id(db_session, active_credit.creditId)
        account_from_db = AccountCrudDb.get_account_by_id(db_session, credit_account.id)
        assert credit_from_db, "Ожидали найти непогашенный кредит в БД"
        assert account_from_db, "Ожидали найти банковский счёт в БД"
        assert credit_from_db.balance < 0, "Ожидали сохранение долга после отклонённого погашения"
        assert account_from_db.balance == deposit_response.balance, "Ожидали неизменный баланс счёта после отклонённого погашения"
