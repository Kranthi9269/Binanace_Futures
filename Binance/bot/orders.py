import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    logging.info(f"Order Request | {symbol} {side} {order_type}")
    try:
        if order_type == "MARKET":
            return client.client.futures_create_order(
                symbol=symbol, side=side, type="MARKET", quantity=quantity
            )
        return client.client.futures_create_order(
            symbol=symbol, side=side, type="LIMIT",
            quantity=quantity, price=price, timeInForce="GTC"
        )
    except Exception as e:
        logging.error(e)
        raise
