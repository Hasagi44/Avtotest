import pytest


@pytest.fixture
def created_account(api_manager, create_user_request):
    return api_manager.user_steps.create_account(create_user_request)


@pytest.fixture
def created_accounts(api_manager, create_user_request):
    return [
        api_manager.user_steps.create_account(create_user_request),
        api_manager.user_steps.create_account(create_user_request)
    ]


@pytest.fixture
def credit_account(api_manager, credit_user_request):
    return api_manager.user_steps.create_account(credit_user_request)
