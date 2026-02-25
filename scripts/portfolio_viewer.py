#!/usr/bin/env python3
"""
Portfolio Viewer - Display Robinhood portfolio dashboard
"""

import sys
from datetime import datetime
from robinhood_trader import RobinhoodTrader


class Colors:
    """ANSI color codes"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def format_currency(amount):
    """Format as currency"""
    return f"${amount:,.2f}"


def print_header(text):
    """Print section header"""
    print(f"\n{Colors.BOLD}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{text}{Colors.END}")
    print(f"{Colors.BOLD}{'='*60}{Colors.END}")


def view_portfolio():
    """Display portfolio dashboard"""
    trader = RobinhoodTrader()
    
    if not trader.login():
        print("❌ Login failed")
        return 1
        
    try:
        print_header("💰 PORTFOLIO SUMMARY")
        
        # Account info
        portfolio = trader.get_portfolio()
        print(f"\nAccount Value:     {Colors.BOLD}{format_currency(portfolio['equity'])}{Colors.END}")
        print(f"Buying Power:      {format_currency(portfolio['buying_power'])}")
        print(f"Cash:              {format_currency(portfolio['cash'])}")
        print(f"Withdrawable:      {format_currency(portfolio['withdrawable_cash'])}")
        
        # Stock positions
        print_header("📈 STOCK POSITIONS")
        positions = trader.get_positions()
        
        if not positions:
            print("No stock positions")
        else:
            print(f"\n{'Symbol':<10} {'Shares':>10} {'Avg Price':>12} {'Current':>12} {'Value':>15} {'P&L':>12}")
            print("-" * 75)
            
            total_value = 0
            total_cost = 0
            
            for pos in positions:
                symbol = pos['symbol']
                shares = pos['quantity']
                avg_price = pos['average_buy_price']
                current = pos['current_price']
                value = pos['equity']
                cost = shares * avg_price
                pnl = value - cost
                pnl_pct = (pnl / cost * 100) if cost > 0 else 0
                
                total_value += value
                total_cost += cost
                
                pnl_color = Colors.GREEN if pnl >= 0 else Colors.RED
                
                print(f"{symbol:<10} {shares:>10.2f} ${avg_price:>11.2f} ${current:>11.2f} ${value:>14,.2f} {pnl_color}{pnl:>+11,.2f}{Colors.END}")
                
            print("-" * 75)
            total_pnl = total_value - total_cost
            total_pnl_color = Colors.GREEN if total_pnl >= 0 else Colors.RED
            print(f"{'TOTAL':<10} {'':>10} {'':>12} {'':>12} ${total_value:>14,.2f} {total_pnl_color}{total_pnl:>+11,.2f}{Colors.END}")
            
        # Crypto positions
        print_header("🪙 CRYPTO POSITIONS")
        crypto_positions = trader.get_crypto_positions()
        
        if not crypto_positions:
            print("No crypto positions")
        else:
            print(f"\n{'Currency':<10} {'Quantity':>15} {'Avg Price':>12}")
            print("-" * 40)
            
            for pos in crypto_positions:
                print(f"{pos['currency_code']:<10} {pos['quantity']:>15.6f} ${pos['average_buy_price']:>11.2f}")
                
        # Recent dividends
        print_header("💵 RECENT DIVIDENDS")
        dividends = trader.get_dividends()
        
        if dividends:
            for div in dividends[:5]:
                amount = float(div.get('amount', 0))
                print(f"   {div.get('instrument', 'Unknown')}: ${amount:.2f}")
        else:
            print("No recent dividends")
            
    finally:
        trader.logout()


if __name__ == '__main__':
    sys.exit(view_portfolio())
