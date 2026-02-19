import argparse, logging
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logging

def main():
    setup_logging()
    p = argparse.ArgumentParser()
    p.add_argument("--symbol", required=True)
    p.add_argument("--side", required=True)
    p.add_argument("--type", required=True)
    p.add_argument("--quantity", type=float, required=True)
    p.add_argument("--price", type=float)
    a = p.parse_args()

    validate_order(a.symbol, a.side, a.type, a.quantity, a.price)
    client = BinanceFuturesClient()
    order = place_order(client, a.symbol, a.side, a.type, a.quantity, a.price)
    print(order)

if __name__ == "__main__":
    main()
