import argparse
import os
import sys
from binance.um_futures import UMFutures
from binance.error import ClientError
from .utils.logger import setup_logger 

logger = setup_logger()

# --- SECURITY & SETUP ---
API_KEY = os.environ.get('BINANCE_API_KEY')
API_SECRET = os.environ.get('BINANCE_SECRET_KEY')

if not API_KEY or not API_SECRET:
    logger.error("FATAL ERROR: API keys not found in environment variables.")
    sys.exit(1)

# 1. Define the Testnet URL
TESTNET_URL = "https://testnet.binancefuture.com" 

# 2. Initialize the client using the Testnet URL
client = UMFutures(key=API_KEY, secret=API_SECRET, base_url=TESTNET_URL)

# --- VALIDATION ---
def validate_inputs(symbol, side, quantity, price):
    if side not in ['BUY', 'SELL']: return False
    try:
        quantity = float(quantity); price = float(price)
        if quantity <= 0 or price <= 0: 
            logger.error("Validation Error: Quantity and Price must be positive.")
            return False
    except ValueError: 
        logger.error("Validation Error: Quantity or Price is not a valid number.")
        return False
    logger.info(f"Inputs validated successfully: {symbol}, {side}, {quantity} @ {price}")
    return True

# --- ORDER PLACEMENT ---
def place_limit_order(symbol, side, quantity, price):
    if not validate_inputs(symbol, side, quantity, price): 
        logger.error(f"Limit order NOT placed for {symbol}/{side}/{quantity}@{price}.")
        return

    try:
        order_params = {
            'symbol': symbol, 'side': side, 'type': 'LIMIT', 'quantity': quantity, 
            'price': price, 'timeInForce': 'GTC'
        }
        response = client.new_order(**order_params)
        logger.info(f"Limit Order Placed Successfully. Order ID: {response.get('orderId')}, Price: {price}")
    except ClientError as e:
        logger.error(f"Binance API Error: Code {e.status_code}, Msg: {e.error_message}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}", exc_info=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place a Limit Order on Binance Futures.")
    parser.add_argument("symbol", type=str); parser.add_argument("side", type=str)
    parser.add_argument("quantity", type=float); parser.add_argument("price", type=float)
    args = parser.parse_args()
    place_limit_order(args.symbol.upper(), args.side.upper(), args.quantity, args.price)