# Buda.com Software Engineer Test

A portfolio balance calculation service built with FastAPI that calculates the total value of cryptocurrency portfolios in various fiat currencies.


## NOTE

API is deployed in free tier Render so it will take about a minute to start and be usable
on the provided domain. After first use it will have no delays, for about 15 minutes until its
inactive again.


## Prerequisites

- Python 3.13 or higher
- [uv](https://docs.astral.sh/uv/getting-started/installation/) package manager

## Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/stgomassa/buda-test.git
   cd buda-test
   ```

2. Install dependencies:
   ```bash
   make install
   ```

3. Create .env file with Buda API URL as variable `BUDA_API_URL`

4. Start the development server:
   ```bash
   make run-dev
   ```

The server will be available at `http://localhost:8000` with API documentation at `http://localhost:8000/docs`.

## Available Commands

| Command | Description |
|---------|-------------|
| `make install` | Install all dependencies using uv |
| `make run-dev` | Start development server with auto-reload |
| `make run-start` | Start production server |
| `make test` | Run all tests |
| `make clean` | Clean up generated files |
| `make help` | Show available commands |

## API Usage

### Portfolio Balance Endpoint

**POST** `/portfolio-balance/`

Calculate the total balance of a cryptocurrency portfolio in a specified fiat currency.

#### Request Body

```json
{
  "portfolio": {
    "BTC": 0.5,
    "ETH": 2.0,
    "USDT": 1000
  },
  "fiat_currency": "CLP"
}
```

#### Response

```json
{
  "total_balance": 45000000.50,
  "fiat_currency": "CLP",
}
```

## Testing

Run the test suite to verify the service functionality:

```bash
make test
```

The tests include:
- Portfolio balance calculation with multiple cryptocurrencies
- Empty portfolio handling
- Invalid fiat currency validation


## Production Deployment

For production deployment, use:

```bash
make run-start
```