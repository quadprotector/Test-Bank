from src.main.api.models.base_model import BaseModel

class CreditAccountResponse(BaseModel):
    id: int # В сваггере указано accountId, но сервер возвращает id
    amount: float | int
    termMonths: int
    balance: float | int
    creditId: int