import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .client import TradingClient

logger = logging.getLogger("trading_bot.orders")

class OrderManager:
    """
    Handles order execution logic using the TradingClient.
    """
    def __init__(self, trading_client: TradingClient):
        self.tc = trading_client

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
        """
        Generic order placement method that routes to specific Binance calls.
        """
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"
            
            elif order_type == "STOP_LIMIT":
                params["type"] = "STOP"  # Binance Futures STOP is the equivalent of Stop-Limit
                params["price"] = price
                params["stopPrice"] = stop_price
                params["timeInForce"] = "GTC"
            
            elif order_type == "STOP_MARKET":
                params["type"] = "STOP_MARKET"
                params["stopPrice"] = stop_price

            logger.info("Sending %s %s order for %s (Qty: %s)...", side, order_type, symbol, quantity)
            
            response = self.tc.client.futures_create_order(**params)
            
            self._log_response(response)
            return response

        except BinanceAPIException as e:
            logger.error("Binance API Error: Code: %s, Message: %s", e.code, e.message)
            raise
        except BinanceRequestException as e:
            logger.error("Binance Request Error: %s", str(e))
            raise
        except Exception as e:
            logger.exception("Unexpected error placing order: %s", str(e))
            raise

    def _log_response(self, response: dict):
        """
        Logs and returns a formatted summary of the order response.
        """
        order_id = response.get("orderId")
        status = response.get("status")
        executed_qty = response.get("executedQty")
        avg_price = response.get("avgPrice", "N/A")

        logger.info(
            "Order Successful! [ID: %s] [Status: %s] [Executed Qty: %s] [Avg Price: %s]",
            order_id, status, executed_qty, avg_price
        )
