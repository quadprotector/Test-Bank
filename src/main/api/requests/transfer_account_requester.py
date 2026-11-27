import requests

from src.main.api.models.transfer_account_response import TransferAccountResponse
from src.main.api.requests.requester import Requester

from src.main.api.models.transfer_account_request import TransferAccountRequest

class TransferAccountRequester(Requester):
    def post(self, transfer_account_request: TransferAccountRequest) -> TransferAccountResponse:
        url=f"{self.base_url}/account/transfer"
        response = requests.post(
            url=url,
            json=transfer_account_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        return TransferAccountResponse(**response.json())

