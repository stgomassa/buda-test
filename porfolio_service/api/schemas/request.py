from typing import Dict
from pydantic import BaseModel


class PortfolioBalanceRequest(BaseModel):
    portfolio: Dict[str, float]
    fiat_currency: str
