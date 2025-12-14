import argparse
import os
import sys
from binance.um_futures import UMFutures
from binance.error import ClientError
from ..utils.logger import setup_logger # Adjusted path for 'advanced' folder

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
def validate_stop_limit_inputs(symbol, side, quantity, stop_price, limit_price):
    if side not in ['BUY', 'SELL']: return False
    try:
        quantity = float(quantity); stop_price = float(stop_price); limit_price = float(limit_price)
        if quantity <= 0 or stop_price <= 0 or limit_price <= 0: 
            logger.error("Validation Error: Quantity, Stop Price, and Limit Price must be positive.")
            return False
    except ValueError: 
        logger.error("Validation Error: One of the inputs is not a valid number.")
        return False
    logger.info("Stop-Limit Inputs validated successfully.")
    return True

# --- ORDER PLACEMENT ---
def place_stop_limit_order(symbol, side, quantity, stop_price, limit_price):
    if not validate_stop_limit_inputs(symbol, side, quantity, stop_price, limit_price): return

    try:
        # A Stop-Limit on Futures is created using type='LIMIT' and defining 'stopPrice'
        order_params = {
            'symbol': symbol, 'side': side, 'type': 'LIMIT', 'timeInForce': 'GTC',
            'quantity': quantity, 'price': limit_price, 'stopPrice': stop_price
        }
        response = client.new_order(**order_params)
        logger.info(f"Stop-Limit Placed. Order ID: {response.get('orderId')}, Stop: {stop_price}, Limit: {limit_price}")
    except ClientError as e:
        logger.error(f"Binance API Error: Code {e.status_code}, Msg: {e.error_message}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}", exc_info=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place a Stop-Limit Order on Binance Futures.")
    parser.add_argument("symbol", type=str); parser.add_argument("side", type=str)
    parser.add_argument("quantity", type=float); parser.add_argument("stop_price", type=float)
    parser.add_argument("limit_price", type=float)
    args = parser.parse_args()
    place_stop_limit_order(args.symbol.upper(), args.side.upper(), args.quantity, args.stop_price, args.limit_price)