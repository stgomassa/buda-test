from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import app_state
from .api.routes import portfolio
from .services.portfolio_service import PortfolioService


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Startup logic
    app_state.portfolio_service = PortfolioService()

    yield
    # Shutdown logic


app = FastAPI(title="Buda Test", lifespan=lifespan)

app.include_router(portfolio.router)


@app.get("/")
async def root():
    return {"message": "Buda Test"}


# For local development
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
