# Binance Futures Trading Bot (Testnet)

A production-quality Python CLI application designed for placing Market and Limit orders on the Binance Futures Testnet (USDT-M). This project demonstrates structured code, robust logging, and comprehensive error handling suitable for a professional trading environment.

## Features

- **Order Types**: Supports `MARKET` and `LIMIT` orders.
- **Side Support**: Supports both `BUY` and `SELL` sides.
- **Enhanced CLI**: Built with `Typer` and `Rich` for a premium terminal experience.
- **Bonus Feature**: Dynamic `balance` command to track your USDT wallet and margin in real-time.
- **Robust Logging**: Dual-stream logging to both the console and `trading_bot.log`.
- **Validation**: Strict input validation for symbols, quantities, and prices.

## Project Structure

```text
trading_bot/
├── bot/
│   ├── client.py        # API client + Balance fetching
│   ├── orders.py        # Order execution logic
│   ├── validators.py    # Input validation
│   └── logging_config.py# Logging setup
├── cli.py               # CLI entry point (place, balance)
├── requirements.txt     # Locked dependencies
├── .env.example         # Template for API keys
└── README.md            # Documentation
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher.
- A Binance Futures Testnet account. You can create one at [testnet.binancefuture.com](https://testnet.binancefuture.com).

### 2. Installation
Clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configuration
Copy the `.env.example` file to a new file named `.env` and fill in your Testnet API credentials:

```bash
cp .env.example .env
```

Edit the `.env` file:
```text
BINANCE_API_KEY=your_actual_testnet_api_key
BINANCE_API_SECRET=your_actual_testnet_api_secret
```

## Usage Examples

### Placing a Market Order
```bash
python cli.py place --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Placing a Limit Order
```bash
python cli.py place --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 65000
```

### Viewing Account Balance (Bonus)
```bash
python cli.py balance
```

## Error Handling
The bot includes comprehensive exception handling for:
- Invalid CLI inputs and parameters.
- Connectivity issues with the Binance API.
- API errors (e.g., insufficient balance, invalid symbol).
- Network timeouts.

## Logging
All activities are logged to `trading_bot.log`. A successful order log entry looks like this:
`2026-04-14 21:00:00 | trading_bot.orders | INFO | Order Successful! [ID: 123456] [Status: FILLED] [Executed Qty: 0.001] [Avg Price: 65000.0]`

## Assumptions & Design Decisions
- **Testnet Focus**: The bot is hardcoded to use the Binance Futures Testnet URL for safety.
- **Validation**: Symbols must end with "USDT" as it is designed for USDT-M Futures.
- **Time in Force**: LIMIT and STOP_LIMIT orders use `GTC` (Good Till Cancelled) by default.