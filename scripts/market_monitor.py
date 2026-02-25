#!/usr/bin/env python3
"""
Market Monitor - Price alerts and monitoring
"""

import time
import sys
from robinhood_trader import RobinhoodTrader


class PriceAlert:
    """Simple price alert system"""
    
    def __init__(self):
        self.alerts = []
        self.trader = None
        
    def login(self):
        """Login to Robinhood"""
        self.trader = RobinhoodTrader()
        return self.trader.login()
        
    def add_alert(self, symbol: str, price: float, condition: str = 'above'):
        """
        Add price alert
        
        Args:
            symbol: Stock symbol
            price: Target price
            condition: 'above' or 'below'
        """
        self.alerts.append({
            'symbol': symbol.upper(),
            'target_price': price,
            'condition': condition,
            'triggered': False
        })
        print(f"✅ Alert set: {symbol} {condition} ${price}")
        
    def check_alerts(self):
        """Check all alerts"""
        for alert in self.alerts:
            if alert['triggered']:
                continue
                
            try:
                quote = self.trader.get_quote(alert['symbol'])
                current_price = quote['last_trade_price']
                
                triggered = False
                if alert['condition'] == 'above' and current_price >= alert['target_price']:
                    triggered = True
                elif alert['condition'] == 'below' and current_price <= alert['target_price']:
                    triggered = True
                    
                if triggered:
                    alert['triggered'] = True
                    print(f"\n🔔 ALERT TRIGGERED!")
                    print(f"   {alert['symbol']} is {alert['condition']} ${alert['target_price']}")
                    print(f"   Current price: ${current_price:.2f}")
                    
            except Exception as e:
                print(f"Error checking {alert['symbol']}: {e}")
                
    def monitor(self, interval: int = 60):
        """
        Monitor alerts continuously
        
        Args:
            interval: Check interval in seconds
        """
        print(f"📊 Monitoring {len(self.alerts)} alerts...")
        print(f"   Checking every {interval} seconds (Ctrl+C to stop)")
        print()
        
        try:
            while True:
                self.check_alerts()
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\n👋 Stopping monitor")


def main():
    """CLI interface for market monitor"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Market Monitor & Price Alerts')
    parser.add_argument('symbol', nargs='?', help='Stock symbol to monitor')
    parser.add_argument('--alert', help='Set price alert (e.g., "above:150" or "below:100")')
    parser.add_argument('--interval', type=int, default=60, help='Check interval in seconds')
    
    args = parser.parse_args()
    
    monitor = PriceAlert()
    
    if not monitor.login():
        return 1
        
    try:
        if args.alert and args.symbol:
            # Parse alert condition
            condition, price = args.alert.split(':')
            monitor.add_alert(args.symbol.upper(), float(price), condition)
            monitor.monitor(args.interval)
        elif args.symbol:
            # Just show current price
            quote = monitor.trader.get_quote(args.symbol.upper())
            print(f"\n📊 {quote['symbol']}: ${quote['last_trade_price']:.2f}")
            print(f"   Change: ${quote['change']:.2f} ({quote['change_percent']:.2f}%)")
            print(f"   Bid: ${quote['bid_price']:.2f} | Ask: ${quote['ask_price']:.2f}")
        else:
            print("Usage: python market_monitor.py AAPL --alert above:150")
            
    finally:
        if monitor.trader:
            monitor.trader.logout()


if __name__ == '__main__':
    main()
