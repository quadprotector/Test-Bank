import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.generators.random_data import RandomData

class TestDepositAccount:
        def test_deposit_account(self, db_session: Session ,api_manager: ApiManager, create_user_request: CreateUserRequest, create_account: CreateAccountResponse):
            amount = RandomData.get_amount()
            deposit_account_request = DepositAccountRequest(accountId=create_account.id, amount = amount)
            response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

            assert response.balance == amount, f'Баланс в ответе API {response.balance}, ожидали {amount}'

            account_from_db = Account.get_account_by_number(db_session, str(create_account.number))
            assert account_from_db is not None, 'Аккаунт с таким номером не найден в БД'

            db_session.refresh(account_from_db)
            assert account_from_db.balance == amount, f'Баланс в БД {account_from_db.balance}, ожидали {amount}'