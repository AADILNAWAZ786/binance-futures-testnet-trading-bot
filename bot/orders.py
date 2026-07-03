import time

from binance.enums import (
    SIDE_BUY,
    SIDE_SELL,
    ORDER_TYPE_MARKET,
    ORDER_TYPE_LIMIT,
    TIME_IN_FORCE_GTC,
)
from binance.exceptions import (
    BinanceAPIException,
    BinanceRequestException,
)

from bot.client import BinanceClient
from bot.logging_config import get_logger

logger = get_logger()


class OrderManager:
    """
    Handles Binance Futures Testnet order placement.
    """

    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_market_order(self, symbol, side, quantity):
        """
        Place a MARKET order.
        """

        logger.info(
            f"MARKET Order Request | "
            f"Symbol={symbol} | "
            f"Side={side} | "
            f"Quantity={quantity}"
        )

        try:

            response = self.client.futures_create_order(
                symbol=symbol,
                side=SIDE_BUY if side == "BUY" else SIDE_SELL,
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
                newOrderRespType="RESULT",
            )

            # Wait briefly before querying order details
            time.sleep(1)

            try:
                order = self.client.futures_get_order(
                    symbol=symbol,
                    orderId=response["orderId"],
                )
                response["avgPrice"] = order.get("avgPrice", "N/A")

            except BinanceAPIException:
                response["avgPrice"] = response.get("avgPrice", "N/A")

            logger.info(
                "Market Order Success | "
                f"OrderID={response.get('orderId')} | "
                f"Symbol={response.get('symbol')} | "
                f"Side={response.get('side')} | "
                f"Status={response.get('status')} | "
                f"ExecutedQty={response.get('executedQty')} | "
                f"AvgPrice={response.get('avgPrice')}"
            )

            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.message}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            logger.exception(e)
            raise

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price,
    ):
        """
        Place a LIMIT order.
        """

        logger.info(
            f"LIMIT Order Request | "
            f"Symbol={symbol} | "
            f"Side={side} | "
            f"Quantity={quantity} | "
            f"Price={price}"
        )

        try:

            response = self.client.futures_create_order(
                symbol=symbol,
                side=SIDE_BUY if side == "BUY" else SIDE_SELL,
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC,
                newOrderRespType="RESULT",
            )

            # Wait briefly before querying order details
            time.sleep(1)

            try:
                order = self.client.futures_get_order(
                    symbol=symbol,
                    orderId=response["orderId"],
                )
                response["avgPrice"] = order.get("avgPrice", "N/A")

            except BinanceAPIException:
                response["avgPrice"] = response.get("avgPrice", "N/A")

            logger.info(
                "Limit Order Success | "
                f"OrderID={response.get('orderId')} | "
                f"Symbol={response.get('symbol')} | "
                f"Side={response.get('side')} | "
                f"Status={response.get('status')} | "
                f"Price={response.get('price')} | "
                f"ExecutedQty={response.get('executedQty')} | "
                f"AvgPrice={response.get('avgPrice')}"
            )

            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.message}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            logger.exception(e)
            raise

    @staticmethod
    def print_order_summary(response):
        """
        Print formatted order response.
        """

        print("\n" + "=" * 60)
        print("ORDER RESPONSE")
        print("=" * 60)

        print(f"Order ID      : {response.get('orderId')}")
        print(f"Symbol        : {response.get('symbol')}")
        print(f"Status        : {response.get('status')}")
        print(f"Side          : {response.get('side')}")
        print(f"Type          : {response.get('type')}")
        print(f"Quantity      : {response.get('origQty')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Price         : {response.get('price')}")
        print(f"Average Price : {response.get('avgPrice')}")

        print("=" * 60)
        print("✓ Order processed successfully.")
        print("=" * 60)