from __future__ import annotations

from typing import Any, Optional

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import BinanceClient
from bot.logging_config import setup_logger
from bot.validators import SUPPORTED_SIDES, SUPPORTED_TYPES

logger = setup_logger()


class OrderManager:
    def __init__(self) -> None:
        self.client = BinanceClient().get_client()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> Any:
        """Place a Binance Futures testnet order.

        Keeps existing behavior: supports MARKET and LIMIT, BUY and SELL.
        Returns the raw response from python-binance.
        """

        # Defensive runtime checks (do not replace cli validators, but prevents hidden bugs)
        order_type = order_type.upper()
        side = side.upper()
        if order_type not in SUPPORTED_TYPES:
            raise ValueError("Order type must be MARKET or LIMIT.")
        if side not in SUPPORTED_SIDES:
            raise ValueError("Side must be BUY or SELL.")

        logger.info(
            "REQUEST | Symbol=%s | Side=%s | Type=%s | Qty=%s | Price=%s",
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        try:
            if order_type == "MARKET":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity,
                )

                order_id = response.get("orderId") if isinstance(response, dict) else None
                if order_id:
                    order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
                    logger.info("FINAL RESPONSE | %s", order)
                    return order

                return response

            # LIMIT
            if price is None:
                raise ValueError("LIMIT order requires price.")

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )

            logger.info("SUCCESS | %s", response)
            return response

        except BinanceAPIException as exc:
            logger.error("API ERROR | %s", exc)
            raise
        except BinanceRequestException as exc:
            logger.error("NETWORK ERROR | %s", exc)
            raise
        except Exception as exc:
            logger.error("UNKNOWN ERROR | %s", exc)
            raise

