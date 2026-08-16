import pytest

from Test_bank.src.mane.api.generators.test_data_generator import TestDataGenerator
from Test_bank.src.mane.api.models.credit_request import CreditRequest


@pytest.fixture
def active_credit(api_manager, credit_user_request, credit_account):
    credit_data = TestDataGenerator.credit_data()
    credit_request = CreditRequest(
        accountId=credit_account.id,
        amount=credit_data.amount,
        termMonths=credit_data.term_months
    )
    return api_manager.user_steps.request_credit(
        credit_user_request,
        credit_request
    )
