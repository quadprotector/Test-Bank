import pytest

from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.db.crud.account_crud import AccountCrudDb as Account

class TestCreditRequest:
    def test_credit_request(self, db_session: Session, api_manager: ApiManager, create_user_credit_request):
        amount = 5000
        account_response = api_manager.user_steps.create_account(create_user_credit_request)

        assert account_response.balance == 0

        account_from_db = Account.get_account_by_id(db_session, account_response.id)
        assert account_from_db.id == account_response.id, 'Аккаунт не создан, ID аккаунта отсутствует в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

        credit_account_request = CreditAccountRequest(accountId=account_response.id,amount=amount, termMonths=12)
        credit_account_response = api_manager.user_steps.credit_account(create_user_credit_request, credit_account_request)

        credit_from_db = Credit.get_credit_by_id(db_session, credit_account_response.creditId)
        assert credit_from_db is not None, 'Кредит не найден в БД'

        assert credit_account_response.balance == amount