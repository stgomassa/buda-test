from pydantic import BaseModel


class PortfolioBalanceResponse(BaseModel):
    total_balance: float
    fiat_currency: str
