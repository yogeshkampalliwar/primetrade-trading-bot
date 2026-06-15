# Binance Futures Testnet Trading Bot

## Setup
pip install -r requirements.txt
export BINANCE_TESTNET_API_KEY="your_key"
export BINANCE_TESTNET_SECRET_KEY="your_secret"

## Usage
Market BUY:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit SELL:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000

## Author
Yogesh Kampalliwar
