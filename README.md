# Binance Futures Trading Bot

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI interface
- Input validation
- Logging
- Error handling
- Binance Futures Testnet

## Installation

```bash
git clone <repository>

cd trading_bot

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
```

## Run MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

## Project Structure

```text
trading_bot/
├── bot/
├── logs/
├── cli.py
├── README.md
├── requirements.txt
└── .env
```