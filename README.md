# Binance Futures Testnet Trading Bot

This is a simplified Python CLI application that allows users to place Market, Limit, and Stop Market orders on the Binance Futures Testnet (USDT-M).

## Features
- **Orders**: Place `MARKET`, `LIMIT`, and `STOP_MARKET` orders.
- **Enhanced CLI**: Built with `Typer` and `Rich` for interactive prompts, colored output, and table summaries.
- **Logging**: Comprehensive logging of API requests, responses, and errors to `trading_bot.log`.
- **Validation**: Strict input validation before sending API requests.

## Setup Instructions

1. **Clone or Extract the Repository**
2. **Install Requirements**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment Variables**
   - Copy the `.env.example` file to a new file named `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and fill in your Binance Futures Testnet API Key and Secret. You can generate these at [Binance Futures Testnet](https://testnet.binancefuture.com/).

## How to Run Examples

You can run the bot interactively or by passing arguments directly.

### View Help
```bash
python cli.py --help
```

### Interactive Mode
If you run without arguments, the CLI will prompt you for the required fields:
```bash
python cli.py
```

### Example: Market Order
Place a Market Buy order for 0.01 BTC:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Example: Limit Order
Place a Limit Sell order for 0.01 BTC at $100,000:
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 100000
```

### Example: Stop Market Order
Place a Stop Market Buy order for 0.01 BTC with a trigger price of $105,000:
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.01 --price 105000
```

### Display the UI 
streamlit run app.py


## Assumptions
- The user has created an account on the Binance Futures Testnet and funded it with testnet USDT.
- Time in force for LIMIT orders is set to `GTC` (Good Till Canceled) by default in `orders.py`.
- The bot defaults to `https://testnet.binancefuture.com/fapi` endpoints via `python-binance`.
