import allure
import pytest
from sqlalchemy.orm import Session

from Test_bank.src.mane.api.classes.api_manager import ApiManager
from Test_bank.src.mane.api.db.crud.account_crud import AccountCrudDb
from Test_bank.src.mane.api.db.crud.credit_crud import CreditCrudDb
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
        credit_request = CreditRequest(
            accountId=credit_account.id,
            amount=5000.0,
            termMonths=12
        )

        response = api_manager.user_steps.request_credit(
            credit_user_request,
            credit_request
        )

        assert response.id == credit_account.id
        assert response.amount == credit_request.amount
        assert response.termMonths == credit_request.termMonths
        assert response.balance == credit_account.balance + credit_request.amount

        credit_from_db = CreditCrudDb.get_credit_by_id(db_session, response.creditId)
        account_from_db = AccountCrudDb.get_account_by_id(db_session, credit_account.id)
        assert credit_from_db is not None, "Кредит не найден в БД"
        assert account_from_db is not None, "Счёт не найден в БД"
        assert credit_from_db.account_id == credit_account.id
        assert credit_from_db.amount == credit_request.amount
        assert credit_from_db.term_months == credit_request.termMonths
        assert credit_from_db.balance == -credit_request.amount
        assert account_from_db.balance == response.balance

    @allure.title("Ошибка получения кредита сверх допустимого лимита")
    @allure.tag("contract-mismatch")
    @allure.description(
        "Известное расхождение: Swagger описывает статус 422, "
        "но backend сейчас возвращает статус 400."
    )
    @pytest.mark.contract_mismatch(reason="Swagger: 422; backend: 400")
    def test_request_credit_over_limit(
        self,
        db_session: Session,
        api_manager: ApiManager,
        credit_user_request: CreateUserRequest,
        credit_account: CreateAccountResponse
    ):
        credit_request = CreditRequest(
            accountId=credit_account.id,
            amount=15001.0,
            termMonths=12
        )

        api_manager.user_steps.request_credit_over_limit(
            credit_user_request,
            credit_request
        )

        credit_from_db = CreditCrudDb.get_credit_by_account_id(db_session, credit_account.id)
        account_from_db = AccountCrudDb.get_account_by_id(db_session, credit_account.id)
        assert credit_from_db is None, "Кредит сверх лимита появился в БД"
        assert account_from_db is not None, "Счёт не найден в БД"
        assert account_from_db.balance == credit_account.balance
