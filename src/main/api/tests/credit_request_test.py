import pytest

from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.generators.random_data import RandomData


class TestCreditRequest:
    def test_credit_request(self, db_session: Session, api_manager: ApiManager, create_user_credit_request: CreateUserCreditRequest, create_account_credit: CreateAccountResponse):

        amount = RandomData.get_credit_amount()
        mounth = RandomData.get_mounth()

        account_from_db = Account.get_account_by_id(db_session, create_account_credit.id)
        assert account_from_db.id == create_account_credit.id, 'Аккаунт не создан, ID аккаунта отсутствует в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

        credit_account_request = CreditAccountRequest(accountId=create_account_credit.id,amount=amount, termMonths=mounth)
        credit_account_response = api_manager.user_steps.credit_account(create_user_credit_request, credit_account_request)

        credit_from_db = Credit.get_credit_by_id(db_session, credit_account_response.creditId)
        assert credit_from_db is not None, 'Кредит не найден в БД'
        assert credit_account_response.balance == amount, f'Баланс аккаунта {credit_account_response.balance}, ожидали {amount}'