from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_account_response import CreditAccountResponse
from src.main.api.models.credit_repay_request import CreditRepayRequest

class TestCreditRepay:
    def test_credit_repay(self, db_session: Session, api_manager: ApiManager, create_user_credit_request: CreateUserCreditRequest,create_account_credit: CreateAccountResponse, create_credit: CreditAccountResponse):
        credit_repay_request = CreditRepayRequest(creditId=create_credit.creditId, accountId=create_account_credit.id, amount=create_credit.amount)
        credit_repay_response = api_manager.user_steps.credit_account_repay(create_user_credit_request, credit_repay_request)

        assert credit_repay_response.creditId == create_credit.creditId, f'ID кредита {credit_repay_response.creditId}, ожидали {create_credit.creditId}'
        assert credit_repay_response.amountDeposited == create_credit.amount, f'Сумма {credit_repay_response.amountDeposited}, ожидали {create_credit.amount}'

        credit_from_db = Credit.get_credit_by_id(db_session, create_credit.creditId)
        assert credit_from_db is not None, f'Кредит {create_credit.creditId} не найден в БД'
        assert credit_from_db.balance == 0, f'Остаток по кредиту в БД {credit_from_db.balance}, ожидали 0'

        account_from_db = Account.get_account_by_id(db_session, create_account_credit.id)
        assert account_from_db.balance == 0, f'Баланс аккаунта в БД {account_from_db.balance}, ожидали 0'