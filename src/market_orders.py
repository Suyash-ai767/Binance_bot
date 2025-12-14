import argparse
import os
import sys
from binance.um_futures import UMFutures
from binance.error import ClientError
from .utils.logger import setup_logger 

logger = setup_logger()

# --- SECURITY & SETUP ---
# Fetch keys securely from environment variables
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
def validate_inputs(symbol, side, quantity):
    if side not in ['BUY', 'SELL']:
        logger.error(f"Validation Error: Invalid side '{side}'.")
        return False
    try:
        quantity = float(quantity)
        if quantity <= 0:
            logger.error(f"Validation Error: Quantity must be positive, got {quantity}.")
            return False
    except ValueError:
        logger.error(f"Validation Error: Quantity is not a valid number.")
        return False
    logger.info(f"Inputs validated successfully: {symbol}, {side}, {quantity}")
    return True

# --- ORDER PLACEMENT ---
def place_market_order(symbol, side, quantity):
    if not validate_inputs(symbol, side, quantity): 
        logger.error(f"Market order NOT placed for {symbol}/{side}/{quantity}.")
        return

    try:
        order_params = {
            'symbol': symbol, 'side': side, 'type': 'MARKET', 'quantity': quantity
        }
        response = client.new_order(**order_params)
        logger.info(f"Market Order Placed Successfully. Order ID: {response.get('orderId')}, Status: FILLED")
    except ClientError as e:
        logger.error(f"Binance API Error: Code {e.status_code}, Msg: {e.error_message}")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}", exc_info=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place a Market Order on Binance Futures.")
    parser.add_argument("symbol", type=str, help="Trading pair (e.g., BTCUSDT).")
    parser.add_argument("side", type=str, help="Order side (BUY or SELL).")
    parser.add_argument("quantity", type=float, help="Order quantity.")
    args = parser.parse_args()
    place_market_order(args.symbol.upper(), args.side.upper(), args.quantity)