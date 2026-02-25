#!/usr/bin/env python3
"""
Robinhood Trader - Main trading interface
"""

import os
import json
from datetime import datetime
from typing import Optional, Dict, List, Union

# Try to import robin_stocks
try:
    import robin_stocks.robinhood as rh
except ImportError:
    print("Error: robin-stocks not installed.")
    print("Install with: pip install robin-stocks")
    raise


class RobinhoodTrader:
    """Main Robinhood trading class"""
    
    def __init__(self):
        self.logged_in = False
        
    def login(self, username: Optional[str] = None, 
              password: Optional[str] = None,
              mfa_code: Optional[str] = None) -> bool:
        """
        Login to Robinhood
        
        Args:
            username: Robinhood username/email (or env ROBINHOOD_USERNAME)
            password: Robinhood password (or env ROBINHOOD_PASSWORD)
            mfa_code: MFA code if 2FA enabled (or env ROBINHOOD_MFA)
            
        Returns:
            True if login successful
        """
        # Get credentials from environment or parameters
        username = username or os.environ.get('ROBINHOOD_USERNAME')
        password = password or os.environ.get('ROBINHOOD_PASSWORD')
        mfa_code = mfa_code or os.environ.get('ROBINHOOD_MFA')
        
        if not username or not password:
            # Interactive login
            import getpass
            username = input("Robinhood username: ")
            password = getpass.getpass("Robinhood password: ")
            
        try:
            login = rh.login(username, password, mfa_code=mfa_code)
            self.logged_in = True
            print("✅ Login successful")
            return True
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return False
            
    def logout(self):
        """Logout from Robinhood"""
        rh.logout()
        self.logged_in = False
        print("👋 Logged out")
        
    def get_portfolio(self) -> Dict:
        """Get portfolio summary"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        account = rh.load_account_profile()
        
        return {
            'equity': float(account.get('equity', 0)),
            'buying_power': float(account.get('buying_power', 0)),
            'cash': float(account.get('cash', 0)),
            'withdrawable_cash': float(account.get('cash_available_for_withdrawal', 0)),
            'unsettled_cash': float(account.get('unsettled_debit', 0))
        }
        
    def get_positions(self) -> List[Dict]:
        """Get all stock positions"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        positions = rh.get_open_stock_positions()
        result = []
        
        for pos in positions:
            # Get stock info
            stock_info = rh.get_stock_quote_by_id(pos['instrument'])
            
            result.append({
                'symbol': stock_info['symbol'],
                'quantity': float(pos['quantity']),
                'average_buy_price': float(pos['average_buy_price']),
                'current_price': float(stock_info['last_trade_price']),
                'equity': float(pos['quantity']) * float(stock_info['last_trade_price']),
                'instrument_url': pos['instrument']
            })
            
        return result
        
    def get_crypto_positions(self) -> List[Dict]:
        """Get all crypto positions"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        positions = rh.get_crypto_positions()
        result = []
        
        for pos in positions:
            if float(pos['quantity']) > 0:
                result.append({
                    'currency_code': pos['currency']['code'],
                    'quantity': float(pos['quantity']),
                    'average_buy_price': float(pos['cost_bases'][0]['direct_cost_basis']) if pos['cost_bases'] else 0
                })
                
        return result
        
    def get_quote(self, symbol: str) -> Dict:
        """Get stock quote"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        quote = rh.get_stock_quote_by_symbol(symbol)
        
        return {
            'symbol': symbol,
            'last_trade_price': float(quote['last_trade_price']),
            'previous_close': float(quote['previous_close']),
            'change': float(quote['last_trade_price']) - float(quote['previous_close']),
            'change_percent': ((float(quote['last_trade_price']) - float(quote['previous_close'])) / float(quote['previous_close'])) * 100,
            'ask_price': float(quote['ask_price']),
            'bid_price': float(quote['bid_price'])
        }
        
    def get_crypto_quote(self, symbol: str) -> Dict:
        """Get crypto quote"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        quote = rh.get_crypto_quote(symbol)
        
        return {
            'symbol': symbol,
            'mark_price': float(quote['mark_price']),
            'bid_price': float(quote['bid_price']),
            'ask_price': float(quote['ask_price']),
            'high_price': float(quote['high_price']),
            'low_price': float(quote['low_price'])
        }
        
    def buy_stock(self, symbol: str, quantity: float, 
                  order_type: str = 'market',
                  dry_run: bool = False) -> Dict:
        """
        Buy stock
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL')
            quantity: Number of shares
            order_type: 'market' or 'limit'
            dry_run: If True, don't actually place order
        """
        if not self.logged_in:
            raise Exception("Not logged in")
            
        if dry_run:
            quote = self.get_quote(symbol)
            cost = quantity * quote['last_trade_price']
            print(f"[DRY RUN] Would buy {quantity} shares of {symbol} @ ${quote['last_trade_price']} = ${cost:.2f}")
            return {'dry_run': True, 'symbol': symbol, 'quantity': quantity, 'estimated_cost': cost}
            
        if order_type == 'market':
            order = rh.order_buy_market(symbol, quantity)
        else:
            raise NotImplementedError("Limit orders not yet implemented")
            
        return order
        
    def sell_stock(self, symbol: str, quantity: float,
                   order_type: str = 'market',
                   dry_run: bool = False) -> Dict:
        """Sell stock"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        if dry_run:
            quote = self.get_quote(symbol)
            value = quantity * quote['last_trade_price']
            print(f"[DRY RUN] Would sell {quantity} shares of {symbol} @ ${quote['last_trade_price']} = ${value:.2f}")
            return {'dry_run': True, 'symbol': symbol, 'quantity': quantity, 'estimated_value': value}
            
        if order_type == 'market':
            order = rh.order_sell_market(symbol, quantity)
        else:
            raise NotImplementedError("Limit orders not yet implemented")
            
        return order
        
    def buy_crypto(self, symbol: str, amount: float,
                   dry_run: bool = False) -> Dict:
        """
        Buy crypto by dollar amount
        
        Args:
            symbol: Crypto symbol (e.g., 'BTC', 'ETH')
            amount: Dollar amount to buy
        """
        if not self.logged_in:
            raise Exception("Not logged in")
            
        if dry_run:
            print(f"[DRY RUN] Would buy ${amount} of {symbol}")
            return {'dry_run': True, 'symbol': symbol, 'amount': amount}
            
        order = rh.order_buy_crypto_by_price(symbol, amount)
        return order
        
    def sell_crypto(self, symbol: str, quantity: float,
                    dry_run: bool = False) -> Dict:
        """Sell crypto by quantity"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        if dry_run:
            quote = self.get_crypto_quote(symbol)
            value = quantity * quote['mark_price']
            print(f"[DRY RUN] Would sell {quantity} {symbol} @ ${quote['mark_price']} = ${value:.2f}")
            return {'dry_run': True, 'symbol': symbol, 'quantity': quantity, 'estimated_value': value}
            
        order = rh.order_sell_crypto_by_quantity(symbol, quantity)
        return order
        
    def get_orders(self, limit: int = 10) -> List[Dict]:
        """Get recent orders"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        orders = rh.get_all_stock_orders()
        return orders[:limit]
        
    def get_dividends(self) -> List[Dict]:
        """Get dividend history"""
        if not self.logged_in:
            raise Exception("Not logged in")
            
        return rh.get_dividends()


def main():
    """CLI interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Robinhood Trader')
    parser.add_argument('command', choices=['portfolio', 'quote', 'buy', 'sell', 'orders', 'crypto'])
    parser.add_argument('symbol', nargs='?', help='Stock/crypto symbol')
    parser.add_argument('--quantity', type=float, help='Quantity to buy/sell')
    parser.add_argument('--amount', type=float, help='Dollar amount for crypto')
    parser.add_argument('--dry-run', action='store_true', help='Preview without executing')
    
    args = parser.parse_args()
    
    trader = RobinhoodTrader()
    
    if not trader.login():
        return 1
        
    try:
        if args.command == 'portfolio':
            portfolio = trader.get_portfolio()
            print(f"\n💰 Portfolio Summary")
            print(f"   Equity: ${portfolio['equity']:,.2f}")
            print(f"   Buying Power: ${portfolio['buying_power']:,.2f}")
            print(f"   Cash: ${portfolio['cash']:,.2f}")
            
            print(f"\n📈 Positions:")
            positions = trader.get_positions()
            for pos in positions:
                print(f"   {pos['symbol']}: {pos['quantity']} shares @ ${pos['current_price']:.2f}")
                
        elif args.command == 'quote':
            if not args.symbol:
                print("Error: Symbol required")
                return 1
            quote = trader.get_quote(args.symbol.upper())
            print(f"\n📊 {quote['symbol']}: ${quote['last_trade_price']:.2f}")
            print(f"   Change: ${quote['change']:.2f} ({quote['change_percent']:.2f}%)")
            
        elif args.command == 'buy':
            if not args.symbol or not args.quantity:
                print("Error: Symbol and quantity required")
                return 1
            order = trader.buy_stock(args.symbol.upper(), args.quantity, dry_run=args.dry_run)
            print(f"Order: {order}")
            
        elif args.command == 'sell':
            if not args.symbol or not args.quantity:
                print("Error: Symbol and quantity required")
                return 1
            order = trader.sell_stock(args.symbol.upper(), args.quantity, dry_run=args.dry_run)
            print(f"Order: {order}")
            
        elif args.command == 'orders':
            orders = trader.get_orders()
            print(f"\n📜 Recent Orders:")
            for order in orders[:5]:
                print(f"   {order.get('side')} {order.get('quantity')} {order.get('symbol')} - {order.get('state')}")
                
    finally:
        trader.logout()


if __name__ == '__main__':
    main()
