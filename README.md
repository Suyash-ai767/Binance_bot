# Suyash - Binance Futures Order Bot

## 🤖 Project Objective
[cite_start]A CLI-based Python bot for Binance USDT-M Futures supporting core and advanced order types with robust logging and validation[cite: 60, 62].

## 🛠️ Setup & Dependencies
The project requires the `python-binance` library.

1.  **Install Dependencies:**
    ```bash
    pip install python-binance
    ```

2.  **API Key Setup (Crucial for Security)**
    **NEVER** hardcode your API keys. Set them as environment variables.
    * **macOS/Linux:**
        ```bash
        export BINANCE_API_KEY="your_public_key"
        export BINANCE_SECRET_KEY="your_secret_key"
        ```
    * **Windows (PowerShell):**
        ```bash
        $env:BINANCE_API_KEY="your_public_key"
        $env:BINANCE_SECRET_KEY="your_secret_key"
        ```
    * **Permissions:** Ensure your key has **Enable Futures** and **Enable Reading** permissions enabled, and **Enable Withdrawals** disabled.

## 🏃 How to Run the Bot (Reproducibility)

All commands are run from the project root directory (`[your_name]_binance_bot/`).

### I. Core Orders (Mandatory - 50% Weight)

| Order | File | Usage Example |
| :--- | :--- | :--- |
| **Market** | `src/market_orders.py` | `python src/market_orders.py BTCUSDT BUY 0.001` |
| **Limit** | `src/limit_orders.py` | `python src/limit_orders.py ETHUSDT SELL 3500 0.01` |

### II. Advanced Orders (Bonus - 30% Weight)

| Strategy | File | Usage Example |
| :--- | :--- | :--- |
| **Stop-Limit** | `src/advanced/stop_limit.py` | `python src/advanced/stop_limit.py BTCUSDT SELL 0.001 30000.00 29950.00` (Sell 0.001 BTC if price hits 30,000, placing a limit order at 29,950) |
| **OCO Strategy** | `src/advanced/oco.py` | `python src/advanced/oco.py BTCUSDT BUY 0.001 30000.00 35000.00` (Market buy 0.001 BTC, set SL @ 30k and TP @ 35k) |
| **TWAP** | `src/advanced/twap.py` | *(Implementation Pending)* |

## 📝 Logging & Errors
[cite_start]All actions, errors, and order placements are logged to the structured file: `bot.log`[cite: 88, 74].