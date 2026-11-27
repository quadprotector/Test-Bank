import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account

class TestDepositAccount:
        def test_deposit_account(self, db_session: Session ,api_manager: ApiManager, create_user_request: CreateUserRequest):
            amount = 5000
            account = api_manager.user_steps.create_account(create_user_request)
            assert account.balance == 0

            account_from_db = Account.get_account_by_id(db_session, account.id)
            assert account_from_db.id == account.id, 'Аккаунт не создан, ID аккаунта отсутствует в БД'
            assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'


            deposit_account_request = DepositAccountRequest(accountId=account.id, amount = amount)
            response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

            assert response.balance == amount

            account_from_db = Account.get_account_by_number(db_session, str(account.number))
            assert account_from_db is not None, 'Аккаунт с таким номером не найден в БД'
            assert account_from_db.id == account.id

            db_session.refresh(account_from_db)
            assert account_from_db.balance == amount, 'Баланс в БД не совпадает с суммой депозита'