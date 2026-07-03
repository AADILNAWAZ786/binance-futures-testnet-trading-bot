import click

from bot.orders import OrderManager
from bot.validators import validate_order


@click.command()
@click.option(
    "--symbol",
    required=True,
    help="Trading Symbol (Example: BTCUSDT)",
)
@click.option(
    "--side",
    required=True,
    type=click.Choice(["BUY", "SELL"], case_sensitive=False),
    help="Order side",
)
@click.option(
    "--type",
    "order_type",
    required=True,
    type=click.Choice(["MARKET", "LIMIT"], case_sensitive=False),
    help="Order type",
)
@click.option(
    "--quantity",
    required=True,
    type=float,
    help="Order quantity",
)
@click.option(
    "--price",
    required=False,
    type=float,
    help="Required only for LIMIT orders",
)
def main(symbol, side, order_type, quantity, price):
    """
    Binance Futures Testnet Trading Bot
    """

    try:

        order = validate_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print("\n" + "=" * 60)
        print("ORDER REQUEST")
        print("=" * 60)

        print(f"Symbol       : {order['symbol']}")
        print(f"Side         : {order['side']}")
        print(f"Order Type   : {order['type']}")
        print(f"Quantity     : {order['quantity']}")

        if order["price"] is not None:
            print(f"Price        : {order['price']}")

        print("=" * 60)

        manager = OrderManager()

        if order["type"] == "MARKET":

            response = manager.place_market_order(
                symbol=order["symbol"],
                side=order["side"],
                quantity=order["quantity"],
            )

        else:

            response = manager.place_limit_order(
                symbol=order["symbol"],
                side=order["side"],
                quantity=order["quantity"],
                price=order["price"],
            )

        manager.print_order_summary(response)

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")

    except Exception as e:
        print("\n" + "=" * 60)
        print("ORDER FAILED")
        print("=" * 60)
        print(f"Reason : {e}")
        print("=" * 60)


if __name__ == "__main__":
    main()