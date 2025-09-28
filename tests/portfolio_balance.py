import requests


def test_portfolio_balance():
    payload = {
        "portfolio": {"BTC": 0.5, "ETH": 2.0, "USDT": 1000},
        "fiat_currency": "CLP",
    }
    response = requests.post("http://localhost:8000/portfolio-balance/", json=payload)

    print(response.json())


def test_portfolio_balance_empty_portfolio():
    payload = {"portfolio": {}, "fiat_currency": "COP"}
    response = requests.post("http://localhost:8000/portfolio-balance/", json=payload)

    print(response.json())


def test_portfolio_invalid_fiat_currency():
    payload = {"portfolio": {}, "fiat_currency": "USD"}
    response = requests.post("http://localhost:8000/portfolio-balance/", json=payload)

    print(response.json())

if __name__ == "__main__":
    test_portfolio_balance()
    test_portfolio_balance_empty_portfolio()
    test_portfolio_invalid_fiat_currency()