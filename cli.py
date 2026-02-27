import argparse
import sys
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logger


def main():
    setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side (BUY or SELL)")
    parser.add_argument("--type", required=True, help="Order type (MARKET or LIMIT)")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT)")

    args = parser.parse_args()

    try:
        # Normalize input
        symbol = args.symbol.upper()
        side = args.side.upper()
        order_type = args.type.upper()

        # Validate inputs
        validate_side(side)
        validate_order_type(order_type)

        quantity = validate_quantity(args.quantity)
        price = validate_price(order_type, args.price)

        print("\n=== ORDER REQUEST SUMMARY ===")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")
        if price:
            print(f"Price    : {price}")

        # Create client
        client = BinanceFuturesClient().get_client()

        print("\nPlacing order...")

        # Place order
        order = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print("\n=== ORDER RESPONSE ===")
        print(f"Order ID     : {order.get('orderId')}")
        print(f"Status       : {order.get('status')}")
        print(f"Executed Qty : {order.get('executedQty')}")
        print(f"Avg Price    : {order.get('avgPrice')}")

        print("\n Order placed successfully!")

    except Exception as e:
        print(f"\n Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()