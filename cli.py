#!/usr/bin/env python3
import argparse, os, sys, logging
from bot.client import BinanceTestnetClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.logging_config import setup_logging

logger = logging.getLogger(__name__)

def main():
    setup_logging()
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)
    args = parser.parse_args()
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price) if args.price else None
    except ValueError as e:
        print(f"❌ Error: {e}"); sys.exit(1)
    if order_type == "LIMIT" and not price:
        print("❌ --price required for LIMIT"); sys.exit(1)
    api_key = os.getenv("BINANCE_TESTNET_API_KEY","")
    secret = os.getenv("BINANCE_TESTNET_SECRET_KEY","")
    if not api_key or not secret:
        print("❌ Set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_SECRET_KEY"); sys.exit(1)
    client = BinanceTestnetClient(api_key, secret)
    print(f"\n{'='*40}\nORDER: {side} {quantity} {symbol} {order_type}\n{'='*40}")
    result = place_market_order(client,symbol,side,quantity) if order_type=="MARKET" else place_limit_order(client,symbol,side,quantity,price)
    if "orderId" in result:
        print(f"✅ OrderId:{result['orderId']} Status:{result['status']} Qty:{result.get('executedQty')}")
    else:
        print(f"❌ {result.get('msg','Error')}")

if __name__ == "__main__":
    main()
