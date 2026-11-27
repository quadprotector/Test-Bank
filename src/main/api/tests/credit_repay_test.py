import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest

from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit

class TestCreditRepay:
    def test_credit_repay(self, db_session: Session, api_manager: ApiManager, create_user_credit_request):
        amount = 5000
        account_response = api_manager.user_steps.create_account(create_user_credit_request)
        assert account_response.balance == 0

        account_from_db = Account.get_account_by_id(db_session, account_response.id)
        assert account_from_db.id == account_response.id, 'Аккаунт не создан, ID аккаунта отсутствует в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

        credit_account_request = CreditAccountRequest(accountId=account_response.id, amount=amount, termMonths=12)
        credit_account_response = api_manager.user_steps.credit_account(create_user_credit_request, credit_account_request)

        credit_from_db = Credit.get_credit_by_id(db_session, credit_account_response.creditId)
        assert credit_from_db is not None, 'Кредит не найден в БД'

        assert credit_account_response.balance == amount

        deposit_account_request = DepositAccountRequest(accountId=account_response.id, amount=amount)
        deposit_account_response = api_manager.user_steps.deposit_account(create_user_credit_request, deposit_account_request)

        assert deposit_account_response.balance == 10000

        account_from_db = Account.get_account_by_number(db_session, str(account_response.number))
        assert account_from_db is not None, 'Аккаунт с таким номером не найден в БД'
        assert account_from_db.id == account_response.id

        db_session.refresh(account_from_db)
        assert account_from_db.balance == 10000, 'Баланс в БД не совпадает с суммой депозита'

        credit_repay_request = CreditRepayRequest(creditId=credit_account_response.creditId, accountId=account_response.id, amount=amount)
        credit_repay_response = api_manager.user_steps.credit_account_repay(create_user_credit_request, credit_repay_request)

        assert credit_repay_response.creditId == credit_account_response.creditId