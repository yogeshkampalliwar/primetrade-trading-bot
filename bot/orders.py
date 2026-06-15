import logging
logger = logging.getLogger(__name__)

def place_market_order(client, symbol, side, quantity):
    params = {"symbol":symbol,"side":side,"type":"MARKET","quantity":quantity}
    logger.info(f"MARKET {side} {quantity} {symbol}")
    return client.post("/fapi/v1/order", params)

def place_limit_order(client, symbol, side, quantity, price):
    params = {"symbol":symbol,"side":side,"type":"LIMIT","quantity":quantity,"price":price,"timeInForce":"GTC"}
    logger.info(f"LIMIT {side} {quantity} {symbol} @ {price}")
    return client.post("/fapi/v1/order", params)
