from Test_bank.src.mane.api.foundation.endpoint import Endpoint
from Test_bank.src.mane.api.foundation.requesters.crud_requester import CrudRequester
from Test_bank.src.mane.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from Test_bank.src.mane.api.models.create_user_request import CreateUserRequest
from Test_bank.src.mane.api.models.credit_request import CreditRequest
from Test_bank.src.mane.api.models.credit_repay_request import CreditRepayRequest
from Test_bank.src.mane.api.models.deposit_request import DepositRequest
from Test_bank.src.mane.api.models.transfer_request import TransferRequest
from Test_bank.src.mane.api.specs.request_specs import RequestSpec

from Test_bank.src.mane.api.specs.response_specs import ResponseSpecs
from Test_bank.src.mane.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpec.auth_heders(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post(None)
        return response

    def deposit_account(self, create_user_request: CreateUserRequest, deposit_request: DepositRequest):
        response = ValidateCrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def deposit_to_nonexistent_account(self, create_user_request: CreateUserRequest, deposit_request: DepositRequest):
        response = CrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_not_found()
        ).post(deposit_request)
        return response

    def transfer_between_accounts(self, create_user_request: CreateUserRequest, transfer_request: TransferRequest):
        response = ValidateCrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def transfer_with_insufficient_funds(
        self,
        create_user_request: CreateUserRequest,
        transfer_request: TransferRequest
    ):
        response = CrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_unprocessable_entity()
        ).post(transfer_request)
        return response

    def request_credit(self, create_user_request: CreateUserRequest, credit_request: CreditRequest):
        response = ValidateCrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def request_credit_over_limit(self, create_user_request: CreateUserRequest, credit_request: CreditRequest):
        response = CrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_bad()
        ).post(credit_request)
        return response

    def repay_credit(self, create_user_request: CreateUserRequest, repay_request: CreditRepayRequest):
        response = ValidateCrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(repay_request)
        return response

    def repay_credit_over_debt(self, create_user_request: CreateUserRequest, repay_request: CreditRepayRequest):
        response = CrudRequester(
            RequestSpec.auth_heders(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_unprocessable_entity()
        ).post(repay_request)
        return response
