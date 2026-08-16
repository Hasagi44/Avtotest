import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.db.crud.credit_crud import CreditCrudDb
from Test_bank.src.mane.api.generators.test_data_generator import TestDataGenerator
from Test_bank.src.mane.api.models.create_account_response import CreateAccountResponse
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.models.credit_request import CreditRequest


@allure.feature("Credits")
@allure.story("Credit request")
@pytest.mark.api
class TestCreditRequest:
    @allure.title("Успешное получение кредита")
    @allure.tag("contract-mismatch")
    @allure.description(
        "Известное расхождение: Swagger описывает поле accountId, "
        "но backend сейчас возвращает поле id."
    )
    @pytest.mark.contract_mismatch(reason="Swagger: accountId; backend: id")
    def test_request_credit_valid(
        self,
        db_session: Session,
        api_manager: ApiManager,
        credit_user_request: CreateUserRequest,
        credit_account: CreateAccountResponse
    ):
        credit_data = TestDataGenerator.credit_data()
        credit_request = CreditRequest(
            accountId=credit_account.id,
            amount=credit_data.amount,
            termMonths=credit_data.term_months
        )

        response = api_manager.user_steps.request_credit(
            credit_user_request,
            credit_request
        )

        assert response.id == credit_account.id, "Ожидали выдачу кредита на выбранный счёт"
        assert response.amount == credit_request.amount, "Ожидали выдачу запрошенной суммы кредита"
        assert response.termMonths == credit_request.termMonths, "Ожидали кредит с запрошенным сроком"
        assert response.balance == credit_request.amount, "Ожидали зачисление суммы кредита на пустой счёт"

        credit_from_db = CreditCrudDb.get_credit_by_id(db_session, response.creditId)
        account_from_db = AccountCrudDb.get_account_by_id(db_session, credit_account.id)
        assert credit_from_db, "Ожидали найти выданный кредит в БД"
        assert account_from_db, "Ожидали найти кредитный счёт в БД"
        assert credit_from_db.account_id == credit_account.id, "Ожидали связь кредита с выбранным счётом"
        assert credit_from_db.amount == credit_request.amount, "Ожидали сохранение суммы кредита в БД"
        assert credit_from_db.term_months == credit_request.termMonths, "Ожидали сохранение срока кредита в БД"
        assert credit_from_db.balance == credit_data.expected_debt_balance, "Ожидали полный долг по выданному кредиту"
        assert account_from_db.balance == response.balance, "Ожидали совпадение баланса кредитного счёта в API и БД"

    @allure.title("Ошибка получения кредита сверх допустимого лимита")
    @allure.tag("contract-mismatch")
    @allure.description(
        "Известное расхождение: Swagger описывает статус 422, "
        "но backend сейчас возвращает статус 400."
    )
    @pytest.mark.contract_mismatch(reason="Swagger: 422; backend: 400")
    @pytest.mark.parametrize("credit_amount,term_months", [(15001.0, 12)])
    def test_request_credit_over_limit(
        self,
        db_session: Session,
        api_manager: ApiManager,
        credit_user_request: CreateUserRequest,
        credit_account: CreateAccountResponse,
        credit_amount: float,
        term_months: int
    ):
        credit_request = CreditRequest(
            accountId=credit_account.id,
            amount=credit_amount,
            termMonths=term_months
        )

        api_manager.user_steps.request_credit_over_limit(
            credit_user_request,
            credit_request
        )

        credit_from_db = CreditCrudDb.get_credit_by_account_id(db_session, credit_account.id)
        account_from_db = AccountCrudDb.get_account_by_id(db_session, credit_account.id)
        assert not credit_from_db, "Ожидали отсутствие кредита сверх лимита в БД"
        assert account_from_db, "Ожидали найти банковский счёт в БД"
        assert account_from_db.balance == credit_account.balance, "Ожидали неизменный баланс после отклонения кредита"
