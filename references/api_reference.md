# Robinhood Trader API Reference

## RobinhoodTrader Class

### Authentication

#### `login(username=None, password=None, mfa_code=None)`
Login to Robinhood.

**Parameters:**
- `username` (str, optional): Robinhood username/email
- `password` (str, optional): Robinhood password  
- `mfa_code` (str, optional): 2FA/MFA code

**Returns:** bool - True if login successful

**Example:**
```python
trader = RobinhoodTrader()
trader.login()  # Interactive
# OR
trader.login('user@email.com', 'password', '123456')
```

#### `logout()`
Logout and clear session.

### Portfolio Methods

#### `get_portfolio()`
Get account portfolio summary.

**Returns:** dict with keys:
- `equity` (float): Total account value
- `buying_power` (float): Available buying power
- `cash` (float): Cash balance
- `withdrawable_cash` (float): Cash available for withdrawal
- `unsettled_cash` (float): Unsettled funds

#### `get_positions()`
Get all open stock positions.

**Returns:** list of dicts with keys:
- `symbol` (str): Stock symbol
- `quantity` (float): Number of shares
- `average_buy_price` (float): Average cost basis
- `current_price` (float): Current market price
- `equity` (float): Position value

#### `get_crypto_positions()`
Get all crypto positions.

**Returns:** list of dicts with keys:
- `currency_code` (str): Crypto symbol (BTC, ETH, etc.)
- `quantity` (float): Amount held
- `average_buy_price` (float): Average cost basis

### Market Data Methods

#### `get_quote(symbol)`
Get stock quote.

**Parameters:**
- `symbol` (str): Stock symbol (e.g., 'AAPL')

**Returns:** dict with keys:
- `symbol` (str): Stock symbol
- `last_trade_price` (float): Current price
- `previous_close` (float): Previous close price
- `change` (float): Price change
- `change_percent` (float): Percentage change
- `ask_price` (float): Current ask price
- `bid_price` (float): Current bid price

#### `get_crypto_quote(symbol)`
Get cryptocurrency quote.

**Parameters:**
- `symbol` (str): Crypto symbol (e.g., 'BTC', 'ETH')

**Returns:** dict with keys:
- `symbol` (str): Crypto symbol
- `mark_price` (float): Current market price
- `bid_price` (float): Current bid
- `ask_price` (float): Current ask
- `high_price` (float): 24h high
- `low_price` (float): 24h low

### Trading Methods

#### `buy_stock(symbol, quantity, order_type='market', dry_run=False)`
Buy stock shares.

**Parameters:**
- `symbol` (str): Stock symbol
- `quantity` (float): Number of shares to buy
- `order_type` (str): 'market' or 'limit'
- `dry_run` (bool): If True, preview without executing

**Returns:** dict with order details

#### `sell_stock(symbol, quantity, order_type='market', dry_run=False)`
Sell stock shares.

**Parameters:**
- `symbol` (str): Stock symbol
- `quantity` (float): Number of shares to sell
- `order_type` (str): 'market' or 'limit'
- `dry_run` (bool): If True, preview without executing

**Returns:** dict with order details

#### `buy_crypto(symbol, amount, dry_run=False)`
Buy crypto by dollar amount.

**Parameters:**
- `symbol` (str): Crypto symbol (e.g., 'BTC')
- `amount` (float): Dollar amount to buy
- `dry_run` (bool): If True, preview without executing

**Returns:** dict with order details

#### `sell_crypto(symbol, quantity, dry_run=False)`
Sell crypto by quantity.

**Parameters:**
- `symbol` (str): Crypto symbol
- `quantity` (float): Amount to sell
- `dry_run` (bool): If True, preview without executing

**Returns:** dict with order details

### Order History Methods

#### `get_orders(limit=10)`
Get recent orders.

**Parameters:**
- `limit` (int): Maximum number of orders to return

**Returns:** list of order dicts

#### `get_dividends()`
Get dividend history.

**Returns:** list of dividend dicts
