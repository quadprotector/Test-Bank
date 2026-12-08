import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.random_data import RandomData
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_second_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_user_credit_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserCreditRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_account(api_manager, create_user_request):
    return api_manager.user_steps.create_account(create_user_request)

@pytest.fixture
def create_account_credit(api_manager, create_user_credit_request):
    return api_manager.user_steps.create_account(create_user_credit_request)

@pytest.fixture
def create_credit(api_manager, create_user_credit_request, create_account_credit):
    amount = RandomData.get_credit_amount()
    mounth = RandomData.get_mounth()
    credit_account_request = CreditAccountRequest(accountId=create_account_credit.id, amount=amount, termMonths=mounth)
    return api_manager.user_steps.credit_account(create_user_credit_request, credit_account_request)

@pytest.fixture
def create_deposit(api_manager, create_user_request, create_account):
    amount = RandomData.get_amount()
    deposit_account_request = DepositAccountRequest(accountId=create_account.id, amount=amount)
    return api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

@pytest.fixture
def create_recipient_account(api_manager, create_second_user_request):
    return api_manager.user_steps.create_account(create_second_user_request)


