from src.main.api.requests.requester import Requester

from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse

import requests

class DepositAccountRequester(Requester):
    def post(self, deposit_account_request: DepositAccountRequest) -> DepositAccountResponse:
        url=f"{self.base_url}/account/deposit"
        response = requests.post(
            url=url,
            json=deposit_account_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        return DepositAccountResponse(**response.json())