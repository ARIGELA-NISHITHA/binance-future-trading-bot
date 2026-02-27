from binance.exceptions import BinanceAPIException
from .logging_config import setup_logger

logger = setup_logger()


def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(f"Placing order: {symbol}, {side}, {order_type}, {quantity}, {price}")

        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        else:
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise