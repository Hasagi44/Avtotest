import pytest

from Test_bank.src.mane.api.models.credit_request import CreditRequest


@pytest.fixture
def active_credit(api_manager, credit_user_request, credit_account):
    credit_request = CreditRequest(
        accountId=credit_account.id,
        amount=5000.0,
        termMonths=12
    )
    return api_manager.user_steps.request_credit(
        credit_user_request,
        credit_request
    )
