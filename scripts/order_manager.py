#!/usr/bin/env python3
"""
Order Manager - Place and manage orders
"""

import sys
from robinhood_trader import RobinhoodTrader


class Colors:
    """ANSI color codes"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BOLD = '\033[1m'
    END = '\033[0m'


def confirm_order(side, symbol, quantity, price=None):
    """Ask user to confirm order"""
    price_str = f" @ ${price:.2f}" if price else ""
    print(f"\n{Colors.BOLD}Order Summary:{Colors.END}")
    print(f"   Action:   {Colors.BOLD}{side.upper()}{Colors.END}")
    print(f"   Symbol:   {symbol.upper()}")
    print(f"   Quantity: {quantity}")
    if price:
        print(f"   Price:    ${price:.2f}")
        print(f"   Total:    ${quantity * price:.2f}")
    
    confirm = input(f"\n{Colors.YELLOW}Confirm order? (yes/no): {Colors.END}").lower()
    return confirm in ['yes', 'y']


def place_order():
    """Interactive order placement"""
    trader = RobinhoodTrader()
    
    if not trader.login():
        print("❌ Login failed")
        return 1
        
    try:
        print("\n" + "="*60)
        print("📈 ROBINHOOD ORDER MANAGER")
        print("="*60)
        
        # Get order type
        print("\nOrder Type:")
        print("  1. Buy Stock")
        print("  2. Sell Stock")
        print("  3. Buy Crypto")
        print("  4. Sell Crypto")
        print("  5. Preview Only (Dry Run)")
        
        choice = input("\nSelect (1-5): ").strip()
        
        if choice not in ['1', '2', '3', '4', '5']:
            print("❌ Invalid choice")
            return 1
            
        is_crypto = choice in ['3', '4']
        is_buy = choice in ['1', '3']
        dry_run = choice == '5'
        
        # Get symbol
        symbol = input("Symbol (e.g., AAPL or BTC): ").strip().upper()
        
        if not symbol:
            print("❌ Symbol required")
            return 1
            
        # Get quantity/amount
        if is_crypto and is_buy:
            amount = float(input("Dollar amount to buy: $"))
            quantity = None
        else:
            quantity = float(input("Quantity: "))
            amount = None
            
        # Get current price for preview
        if is_crypto:
            quote = trader.get_crypto_quote(symbol)
            current_price = quote['mark_price']
        else:
            quote = trader.get_quote(symbol)
            current_price = quote['last_trade_price']
            
        side = 'buy' if is_buy else 'sell'
        
        # Show preview
        print(f"\n{Colors.BLUE}Current Price: ${current_price:.2f}{Colors.END}")
        
        if quantity:
            estimated_value = quantity * current_price
            print(f"{Colors.BLUE}Estimated {'Cost' if is_buy else 'Value'}: ${estimated_value:.2f}{Colors.END}")
            
        # Confirm
        if not dry_run and not confirm_order(side, symbol, quantity or amount, current_price):
            print("❌ Order cancelled")
            return 0
            
        # Place order
        if dry_run:
            print(f"\n{Colors.YELLOW}[DRY RUN] Order preview only{Colors.END}")
            if is_crypto and is_buy:
                order = trader.buy_crypto(symbol, amount, dry_run=True)
            elif is_crypto:
                order = trader.sell_crypto(symbol, quantity, dry_run=True)
            elif is_buy:
                order = trader.buy_stock(symbol, quantity, dry_run=True)
            else:
                order = trader.sell_stock(symbol, quantity, dry_run=True)
        else:
            print(f"\n{Colors.YELLOW}Placing order...{Colors.END}")
            
            if is_crypto and is_buy:
                order = trader.buy_crypto(symbol, amount)
            elif is_crypto:
                order = trader.sell_crypto(symbol, quantity)
            elif is_buy:
                order = trader.buy_stock(symbol, quantity)
            else:
                order = trader.sell_stock(symbol, quantity)
                
            print(f"\n{Colors.GREEN}✅ Order placed successfully!{Colors.END}")
            print(f"   Order ID: {order.get('id', 'N/A')}")
            
    except Exception as e:
        print(f"\n{Colors.RED}❌ Error: {e}{Colors.END}")
        return 1
    finally:
        trader.logout()
        
    return 0


def view_orders():
    """View recent orders"""
    trader = RobinhoodTrader()
    
    if not trader.login():
        return 1
        
    try:
        print("\n" + "="*60)
        print("📜 RECENT ORDERS")
        print("="*60)
        
        orders = trader.get_orders(limit=20)
        
        if not orders:
            print("\nNo recent orders")
            return 0
            
        print(f"\n{'Time':<20} {'Side':<6} {'Symbol':<8} {'Qty':>10} {'Status':<12}")
        print("-" * 60)
        
        for order in orders:
            time = order.get('created_at', 'Unknown')[:19].replace('T', ' ')
            side = order.get('side', 'Unknown')
            symbol = order.get('symbol', 'Unknown')
            qty = order.get('quantity', 0)
            status = order.get('state', 'Unknown')
            
            print(f"{time:<20} {side:<6} {symbol:<8} {float(qty):>10.4f} {status:<12}")
            
    finally:
        trader.logout()


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Order Manager')
    parser.add_argument('--view', action='store_true', help='View recent orders')
    
    args = parser.parse_args()
    
    if args.view:
        sys.exit(view_orders())
    else:
        sys.exit(place_order())
