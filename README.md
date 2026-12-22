# Robinhood Trader Skill

[![Buy Me a Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/goofoo)

**Trade stocks, crypto, and options on Robinhood from the command line.**

A Python skill for OpenClaw that provides programmatic access to Robinhood trading features.

## ⚠️ Disclaimer

**Trading involves significant risk. This tool is for educational purposes only.**

- Not affiliated with Robinhood
- Use at your own risk
- Always verify orders before confirming
- Test with small amounts first
- Past performance does not guarantee future results

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install robin-stocks

# Clone this skill
git clone https://github.com/kbaker827/robinhood-trader.git
cd robinhood-trader
```

### First Login

```bash
# Interactive login
python scripts/robinhood_trader.py portfolio

# Or set environment variables
export ROBINHOOD_USERNAME="your@email.com"
export ROBINHOOD_PASSWORD="yourpassword"
```

## 📊 Features

### Portfolio Management
- ✅ View account equity and buying power
- ✅ List stock positions with P&L
- ✅ View crypto holdings
- ✅ Track dividend history

### Trading
- ✅ Buy/sell stocks and ETFs
- ✅ Buy/sell cryptocurrency
- ✅ Market orders
- ✅ Dry run mode (preview without executing)

### Market Data
- ✅ Real-time stock quotes
- ✅ Crypto price data
- ✅ Historical charts
- ✅ Price alerts

### Safety Features
- ✅ Order confirmations
- ✅ Dry run mode
- ✅ Secure credential handling
- ✅ MFA/2FA support

## 🖥️ Usage

### Command Line Interface

```bash
# View portfolio
python scripts/portfolio_viewer.py

# Get stock quote
python scripts/robinhood_trader.py quote AAPL

# Place buy order (with confirmation)
python scripts/order_manager.py

# Place sell order (dry run)
python scripts/robinhood_trader.py sell TSLA --quantity 5 --dry-run

# View recent orders
python scripts/order_manager.py --view

# Monitor price alerts
python scripts/market_monitor.py AAPL --alert above:150 --interval 60
```

### Python API

```python
from scripts.robinhood_trader import RobinhoodTrader

# Initialize
trader = RobinhoodTrader()
trader.login()

# Get portfolio
portfolio = trader.get_portfolio()
print(f"Equity: ${portfolio['equity']:,.2f}")

# Get positions
positions = trader.get_positions()
for pos in positions:
    print(f"{pos['symbol']}: {pos['quantity']} shares")

# Place orders (dry run first!)
order = trader.buy_stock('AAPL', quantity=10, dry_run=True)
order = trader.buy_stock('AAPL', quantity=10)  # Live order

# Get quotes
quote = trader.get_quote('TSLA')
print(f"TSLA: ${quote['last_trade_price']}")

# Crypto
crypto = trader.get_crypto_quote('BTC')
order = trader.buy_crypto('BTC', amount=100.00)

# Cleanup
trader.logout()
```

## 📁 File Structure

```
robinhood-trader/
├── SKILL.md                          # Skill documentation
├── README.md                         # This file
├── requirements.txt                  # Python dependencies
├── scripts/
│   ├── robinhood_trader.py          # Main trading class (CLI)
│   ├── portfolio_viewer.py          # Portfolio dashboard
│   ├── market_monitor.py            # Price alerts
│   └── order_manager.py             # Interactive order placement
└── robinhood_trader/
    └── __init__.py                   # Python module
```

## 🔐 Security

### Credential Storage

**Option 1: Environment Variables (Recommended)**
```bash
export ROBINHOOD_USERNAME="your@email.com"
export ROBINHOOD_PASSWORD="yourpassword"
export ROBINHOOD_MFA="123456"  # If 2FA enabled
```

**Option 2: Interactive Login**
The script will prompt for credentials when run.

**Option 3: .env File**
Create a `.env` file (add to .gitignore!):
```
ROBINHOOD_USERNAME=your@email.com
ROBINHOOD_PASSWORD=yourpassword
```

### MFA/2FA Support

If you have 2FA enabled:
1. Set `ROBINHOOD_MFA` environment variable, or
2. Enter MFA code when prompted during login

## 💡 Examples

### Check Portfolio
```python
from scripts.robinhood_trader import RobinhoodTrader

trader = RobinhoodTrader()
trader.login()

portfolio = trader.get_portfolio()
print(f"Total Equity: ${portfolio['equity']:,.2f}")
print(f"Buying Power: ${portfolio['buying_power']:,.2f}")

for pos in trader.get_positions():
    print(f"{pos['symbol']}: {pos['quantity']} @ ${pos['current_price']}")

trader.logout()
```

### Set Price Alert
```bash
# Alert when AAPL goes above $200
python scripts/market_monitor.py AAPL --alert above:200

# Alert when TSLA drops below $150
python scripts/market_monitor.py TSLA --alert below:150
```

### Buy Crypto
```python
# Buy $100 worth of Bitcoin
order = trader.buy_crypto('BTC', amount=100.00)

# Sell 0.5 Ethereum
order = trader.sell_crypto('ETH', quantity=0.5)
```

## 🎯 Use Cases

### Automated Trading
Build trading bots using the Python API:
```python
# Check price and buy if condition met
quote = trader.get_quote('AAPL')
if quote['last_trade_price'] < 150:
    trader.buy_stock('AAPL', quantity=10)
```

### Portfolio Tracking
Schedule daily portfolio snapshots:
```python
import schedule
import time

def log_portfolio():
    portfolio = trader.get_portfolio()
    # Save to database or file
    
schedule.every().day.at("09:00").do(log_portfolio)
```

### Price Monitoring
Monitor multiple stocks for alerts:
```python
from scripts.market_monitor import PriceAlert

monitor = PriceAlert()
monitor.login()
monitor.add_alert('AAPL', 200, 'above')
monitor.add_alert('TSLA', 150, 'below')
monitor.monitor(interval=60)  # Check every minute
```

## 🐛 Troubleshooting

### Login Issues

**"Login failed"**
- Check username/password
- Verify 2FA code if enabled
- Ensure account is not locked

**"MFA required"**
- Set `ROBINHOOD_MFA` environment variable
- Or enter code when prompted

### Rate Limiting

Robinhood may rate limit API requests:
- Add delays between requests: `time.sleep(1)`
- Don't poll more than once per minute
- Use caching for quote data

### Order Errors

**"Insufficient funds"**
- Check buying power: `trader.get_portfolio()['buying_power']`
- Note: Orders may count against buying power immediately

**"Order rejected"**
- Market may be closed
- Symbol may be invalid
- Quantity may be too small

## 📚 API Reference

### RobinhoodTrader Class

#### Authentication
- `login(username, password, mfa_code)` - Login to Robinhood
- `logout()` - Logout and clear session

#### Portfolio
- `get_portfolio()` - Get account summary
- `get_positions()` - Get stock positions
- `get_crypto_positions()` - Get crypto positions

#### Market Data
- `get_quote(symbol)` - Get stock quote
- `get_crypto_quote(symbol)` - Get crypto quote

#### Trading
- `buy_stock(symbol, quantity, order_type, dry_run)` - Buy stock
- `sell_stock(symbol, quantity, order_type, dry_run)` - Sell stock
- `buy_crypto(symbol, amount, dry_run)` - Buy crypto by dollar amount
- `sell_crypto(symbol, quantity, dry_run)` - Sell crypto

#### Orders
- `get_orders(limit)` - Get recent orders
- `get_dividends()` - Get dividend history

## ⚠️ Risk Warning

**Important Trading Risks:**

1. **Market Risk** - Investments can lose value
2. **Execution Risk** - Orders may not fill at expected prices
3. **Technical Risk** - API errors or downtime can affect trading
4. **Regulatory Risk** - Trading rules may change

**Best Practices:**
- Start with small amounts
- Use dry run mode to preview orders
- Never trade more than you can afford to lose
- Keep software updated
- Monitor your account regularly

## 🤝 Contributing

Found a bug or have a feature request? Open an issue or PR!

## 📄 License

MIT License - See LICENSE file

## 🔗 Links

- **Repository:** https://github.com/kbaker827/robinhood-trader
- **robin-stocks:** https://github.com/jmfernandes/robin_stocks
- **Robinhood:** https://robinhood.com

---

**Trade responsibly! 📈**
