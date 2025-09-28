from typing import Dict
import json

import requests
from loguru import logger

from ..settings import Settings


class PortfolioService:
    def __init__(self):
        self.settings = Settings()

    def calculate_portfolio_balance(self, payload: Dict) -> float:
        logger.info(
            "Calculating portfolio balance for \n{}",
            json.dumps(payload.__dict__, indent=2),
        )
        portfolio_balance = 0

        try:
            all_tickers_response = self._request_all_ticker()

            tickers_map = self._create_ticker_map(all_tickers_response)

            for currency, currency_amount in payload.portfolio.items():
                full_ticker = f"{currency}-{payload.fiat_currency}"
                ticker_price = tickers_map[full_ticker]
                portfolio_balance += currency_amount * ticker_price

            balance_response = {
                "total_balance": portfolio_balance,
                "fiat_currency": payload.fiat_currency,
            }
            logger.info("Balance response \n{}", json.dumps(balance_response, indent=2))
            return balance_response
        except Exception as e:
            logger.error(
                f"An unexpected error occurred calculating portfolio balance {e}",
                exc_info=True,
            )
            raise e

    def _create_ticker_map(
        self, all_tickers_response: Dict[str, str]
    ) -> Dict[str, float]:
        tickers_map = {}
        for ticker in all_tickers_response["tickers"]:
            tickers_map[ticker["market_id"]] = float(ticker["last_price"][0])
        return tickers_map

    def _request_all_ticker(self) -> Dict[str, str]:
        url = f"{self.settings.buda_api_url}/tickers"
        response = requests.get(url)
        return response.json()
