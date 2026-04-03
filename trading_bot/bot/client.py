import logging
from binance.client import Client
from binance.enums import *

class BinanceClient:
    def __init__(self, api_key, api_secret, base_url="https://testnet.binancefuture.com"):
        self.client = Client(api_key, api_secret, testnet=True)
        self.client.API_URL = base_url

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        try:
            if order_type == ORDER_TYPE_MARKET:
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=ORDER_TYPE_MARKET,
                    quantity=quantity
                )

            elif order_type == ORDER_TYPE_LIMIT:
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=ORDER_TYPE_LIMIT,
                    timeInForce=TIME_IN_FORCE_GTC,
                    quantity=quantity,
                    price=price
                )

            elif order_type == "STOP_LIMIT":
                if stop_price is None:
                    raise ValueError("Stop price is required for STOP_LIMIT orders")
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="STOP_MARKET",   # Binance uses STOP_MARKET for stop triggers
                    stopPrice=stop_price,
                    quantity=quantity
                )

            else:
                raise ValueError("Unsupported order type")

            logging.info(f"Order placed: {order}")
            return order

        except Exception as e:
            logging.error(f"Error placing order: {e}")
            raise
