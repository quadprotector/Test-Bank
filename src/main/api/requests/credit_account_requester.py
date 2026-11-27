from src.main.api.requests.requester import Requester

from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_account_response import CreditAccountResponse

import requests


class CreditAccountRequester(Requester):
    def post(self, credit_account_request: CreditAccountRequest) -> CreditAccountResponse:
        url=f"{self.base_url}/credit/request"
        response = requests.post(
            url=url,
            json=credit_account_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        return CreditAccountResponse(**response.json())