import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction

class TestTransferAccount:
    def test_transfer_account(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_second_user_request):
        amount = 5000

        from_account = api_manager.user_steps.create_account(create_user_request)
        assert from_account.balance == 0

        account_from_db = Account.get_account_by_id(db_session, from_account.id)
        assert account_from_db.id == from_account.id, 'Аккаунт не создан, ID аккаунта отсутствует в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

        deposit_account_request = DepositAccountRequest(accountId=from_account.id, amount=amount)
        deposit_response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)
        assert deposit_response.balance == amount

        account_from_db = Account.get_account_by_number(db_session, str(from_account.number))
        assert account_from_db is not None, 'Аккаунт с таким номером не найден в БД'
        assert account_from_db.id == from_account.id

        to_account = api_manager.user_steps.create_account(create_second_user_request)
        assert to_account.balance == 0

        account_from_db = Account.get_account_by_id(db_session, to_account.id)
        assert account_from_db.id == to_account.id, 'Аккаунт не создан, ID аккаунта отсутствует в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

        transfer_account_request = TransferAccountRequest(fromAccountId=from_account.id, toAccountId=to_account.id, amount=5000)
        transfer_response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)
        assert transfer_response.fromAccountIdBalance == 0

        transaction_from_db = Transaction.get_transaction_by_accounts(db_session, from_account.id, to_account.id)
        assert transaction_from_db is not None, 'Транзакция перевода не найдена в БД'
        assert transaction_from_db.amount == amount