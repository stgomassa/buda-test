from fastapi import APIRouter, HTTPException
from loguru import logger

from ...app_state import portfolio_service
from ...constants import AVAILABLE_FIAT_CURRENCIES
from ..schemas.request import PortfolioBalanceRequest
from ..schemas.response import PortfolioBalanceResponse

router = APIRouter()


@router.post("/portfolio-balance/")
async def portfolio_balance(
    payload: PortfolioBalanceRequest,
) -> PortfolioBalanceResponse:
    try:
        payload.fiat_currency = payload.fiat_currency.upper()

        if payload.fiat_currency not in AVAILABLE_FIAT_CURRENCIES:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid target fiat currency. Available fiat currencies are: {AVAILABLE_FIAT_CURRENCIES}",
            )
        portfolio_balance = portfolio_service.calculate_portfolio_balance(payload)

        return portfolio_balance
    except Exception as e:
        logger.error(
            f"An unexpected error occurred during portfolio balance {e}", exc_info=True
        )
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred during the portfolio balance.",
        ) from e
