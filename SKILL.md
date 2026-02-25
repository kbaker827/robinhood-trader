---
name: robinhood-trader
description: Trade stocks, crypto, and options on Robinhood. View portfolio, place orders, check market data, and monitor positions. Use for: buying/selling securities, portfolio tracking, price alerts, dividend history, and account management.
---

# Robinhood Trader

**Trade and monitor your Robinhood portfolio from the command line.**

## Features

- 📈 **Portfolio View** - Positions, equity, buying power
- 💰 **Stock Trading** - Buy/sell stocks and ETFs
- 🪙 **Crypto Trading** - Buy/sell cryptocurrency
- 📊 **Market Data** - Real-time quotes and charts
- 📜 **Order History** - Recent trades and dividends
- 🔔 **Price Alerts** - Get notified of price movements
- 🔐 **Secure Auth** - MFA support, secure credential storage

## Prerequisites

```bash
pip install robin-stocks
```

## Authentication

### First Login (Interactive)

```python
from robinhood_trader import RobinhoodTrader

trader = RobinhoodTrader()
trader.login()  # Prompts for username/password/MFA
```

### Using Environment Variables

```bash
export ROBINHOOD_USERNAME="your@email.com"
export ROBINHOOD_PASSWORD="yourpassword"
export ROBINHOOD_MFA="your_mfa_code"  # Optional
```

## Quick Start

### View Portfolio

```python
from robinhood_trader import RobinhoodTrader

trader = RobinhoodTrader()
trader.login()

# Get portfolio summary
portfolio = trader.get_portfolio()
print(f"Total Equity: ${portfolio['equity']}")
print(f"Buying Power: ${portfolio['buying_power']}")

# Get positions
positions = trader.get_positions()
for pos in positions:
    print(f"{pos['symbol']}: {pos['quantity']} shares @ ${pos['average_buy_price']}")
```

### Place Orders

```python
# Buy stock
order = trader.buy_stock('AAPL', quantity=10)
print(f"Order placed: {order['id']}")

# Sell stock
order = trader.sell_stock('TSLA', quantity=5)

# Buy crypto
order = trader.buy_crypto('BTC', amount=100.00)  # $100 worth

# Sell crypto
order = trader.sell_crypto('ETH', quantity=0.5)
```

### Get Market Data

```python
# Stock quote
quote = trader.get_quote('AAPL')
print(f"AAPL: ${quote['last_trade_price']} ({quote['change_percent']}%)")

# Crypto quote
quote = trader.get_crypto_quote('BTC')
print(f"BTC: ${quote['mark_price']}")

# Historical data
history = trader.get_historical_data('AAPL', interval='day', span='week')
```

## CLI Usage

```bash
# View portfolio
python -m robinhood_trader portfolio

# Buy stock
python -m robinhood_trader buy AAPL --quantity 10

# Sell stock
python -m robinhood_trader sell TSLA --quantity 5

# Get quote
python -m robinhood_trader quote MSFT

# View orders
python -m robinhood_trader orders

# Crypto
python -m robinhood_trader crypto quote BTC
python -m robinhood_trader crypto buy ETH --amount 50
```

## Safety Features

- ✅ **Dry Run Mode** - Preview orders without executing
- ✅ **Order Confirmations** - Confirm before placing trades
- ✅ **Position Limits** - Set max order sizes
- ✅ **Secure Storage** - Credentials stored in keyring

## Disclaimer

⚠️ **Trading involves risk. This tool is for educational purposes.**
- Always verify orders before confirming
- Test with small amounts first
- Not affiliated with Robinhood
- Use at your own risk

## Scripts

- `scripts/robinhood_trader.py` - Main trading class
- `scripts/portfolio_viewer.py` - Portfolio dashboard
- `scripts/market_monitor.py` - Price alerts and monitoring
- `scripts/order_manager.py` - Place and manage orders

## API Reference

See `references/api_reference.md` for full API documentation.
