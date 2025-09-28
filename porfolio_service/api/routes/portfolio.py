from fastapi import APIRouter, HTTPException
from loguru import logger

from ...app_state import portfolio_service
from ..schemas.request import PortfolioBalanceRequest
from ..schemas.response import PortfolioBalanceResponse

router = APIRouter()


@router.post("/portfolio-balance/")
async def portfolio_balance(
    payload: PortfolioBalanceRequest,
) -> PortfolioBalanceResponse:
    try:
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
