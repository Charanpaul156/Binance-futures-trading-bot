from __future__ import annotations

import os

from binance.client import Client
from dotenv import load_dotenv

from bot.logging_config import setup_logger

load_dotenv()

logger = setup_logger()


class BinanceClient:
    def __init__(self) -> None:
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API credentials not found in .env")

        self.client = Client(api_key, api_secret)

        # Binance Futures Testnet
        # Keep compatibility with python-binance: override base URL used by FUTURES endpoints.
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Binance Futures client initialized.")

    def get_client(self) -> Client:
        return self.client

