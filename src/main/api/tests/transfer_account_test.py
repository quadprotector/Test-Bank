import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction

class TestTransferAccount:
    def test_transfer_account(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_deposit: DepositAccountResponse, create_recipient_account, create_account):

        transfer_account_request = TransferAccountRequest(fromAccountId=create_account.id, toAccountId=create_recipient_account.id, amount= create_deposit.balance)
        transfer_response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)
        assert transfer_response.fromAccountIdBalance == 0, f'Баланс {transfer_response.fromAccountIdBalance}, ожидали 0'

        transaction_from_db = Transaction.get_transaction_by_accounts(db_session, create_account.id, create_recipient_account.id)
        assert transaction_from_db is not None, 'Транзакция перевода не найдена в БД'
        assert transaction_from_db.amount == create_deposit.balance, f'Сумма транзакции в БД {transaction_from_db.amount}, ожидали {create_deposit.balance}'