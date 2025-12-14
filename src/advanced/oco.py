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
def validate_oco_inputs(symbol, side, quantity, stop_loss_price, take_profit_price):
    if side not in ['BUY', 'SELL']: return False
    try:
        quantity = float(quantity); sl_price = float(stop_loss_price); tp_price = float(take_profit_price)
        if quantity <= 0 or sl_price <= 0 or tp_price <= 0: return False
    except ValueError: return False
    # Logic Check
    if (side == 'BUY' and sl_price >= tp_price) or (side == 'SELL' and sl_price <= tp_price): 
        logger.error("Logic Error: Stop Loss and Take Profit prices are set illogically.")
        return False
    logger.info("OCO Inputs validated successfully.")
    return True

# --- OCO STRATEGY PLACEMENT (Simulation) ---
def place_oco_strategy(symbol, side, quantity, stop_loss_price, take_profit_price):
    if not validate_oco_inputs(symbol, side, quantity, stop_loss_price, take_profit_price): return
    exit_side = 'SELL' if side == 'BUY' else 'BUY'
    
    # 1. PLACE MARKET ENTRY ORDER
    try:
        entry_order = client.new_order(symbol=symbol, side=side, type='MARKET', quantity=quantity)
        logger.info(f"1/3 Market ENTRY Order Placed. Order ID: {entry_order.get('orderId')}")
    except ClientError as e:
        logger.error(f"FATAL: Failed to place Market Entry. OCO stopped. Error: {e.error_message}"); return

    # 2. PLACE STOP LOSS ORDER (STOP_MARKET)
    try:
        client.new_order(symbol=symbol, side=exit_side, type='STOP_MARKET', quantity=quantity, 
                         stopPrice=stop_loss_price, closePosition=True)
        logger.info(f"2/3 Stop Loss Order Placed (STOP_MARKET) @ {stop_loss_price}.")
    except ClientError as e: logger.error(f"WARNING: Failed to place Stop Loss. Error: {e.error_message}")

    # 3. PLACE TAKE PROFIT ORDER (TAKE_PROFIT_MARKET)
    try:
        client.new_order(symbol=symbol, side=exit_side, type='TAKE_PROFIT_MARKET', quantity=quantity, 
                         stopPrice=take_profit_price, closePosition=True)
        logger.info(f"3/3 Take Profit Order Placed (TAKE_PROFIT_MARKET) @ {take_profit_price}.")
    except ClientError as e: logger.error(f"WARNING: Failed to place Take Profit. Error: {e.error_message}")
        
    logger.warning("OCO SIMULATION COMPLETE. CRITICAL: The bot needs logic to cancel the other order when one is filled.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simulate an OCO strategy (Market Entry + SL + TP) on Binance Futures.")
    parser.add_argument("symbol", type=str); parser.add_argument("side", type=str)
    parser.add_argument("quantity", type=float); parser.add_argument("stop_loss_price", type=float)
    parser.add_argument("take_profit_price", type=float)
    args = parser.parse_args()
    place_oco_strategy(args.symbol.upper(), args.side.upper(), args.quantity, args.stop_loss_price, args.take_profit_price)