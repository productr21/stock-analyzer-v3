"""
Wishlist Manager for Stock Analysis
Handles saving, loading, and managing user wishlists
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import pandas as pd


class WishlistManager:
    """Manage user wishlists for stock analysis"""
    
    def __init__(self, storage_dir: str = "wishlists"):
        self.storage_dir = storage_dir
        os.makedirs(storage_dir, exist_ok=True)
        self.wishlists_file = os.path.join(storage_dir, "wishlists.json")
        self.subscriptions_file = os.path.join(storage_dir, "subscriptions.json")
        
        # Initialize files if they don't exist
        if not os.path.exists(self.wishlists_file):
            self._save_json(self.wishlists_file, {})
        if not os.path.exists(self.subscriptions_file):
            self._save_json(self.subscriptions_file, {})
    
    def _save_json(self, filepath: str, data: dict):
        """Save data to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _load_json(self, filepath: str) -> dict:
        """Load data from JSON file"""
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except:
            return {}
    
    def save_wishlist(self, name: str, market: str, min_return: float, 
                     custom_stocks: List[str], description: str = "") -> bool:
        """Save a new wishlist"""
        try:
            wishlists = self._load_json(self.wishlists_file)
            
            wishlist_id = name.lower().replace(" ", "_")
            
            wishlists[wishlist_id] = {
                'name': name,
                'market': market,
                'min_return': min_return,
                'custom_stocks': custom_stocks,
                'description': description,
                'created_at': datetime.now().isoformat(),
                'last_used': datetime.now().isoformat()
            }
            
            self._save_json(self.wishlists_file, wishlists)
            return True
        except Exception as e:
            print(f"Error saving wishlist: {e}")
            return False
    
    def load_wishlist(self, wishlist_id: str) -> Optional[Dict]:
        """Load a wishlist by ID"""
        wishlists = self._load_json(self.wishlists_file)
        wishlist = wishlists.get(wishlist_id)
        
        if wishlist:
            # Update last used time
            wishlist['last_used'] = datetime.now().isoformat()
            wishlists[wishlist_id] = wishlist
            self._save_json(self.wishlists_file, wishlists)
        
        return wishlist
    
    def get_all_wishlists(self) -> Dict:
        """Get all saved wishlists"""
        return self._load_json(self.wishlists_file)
    
    def delete_wishlist(self, wishlist_id: str) -> bool:
        """Delete a wishlist"""
        try:
            wishlists = self._load_json(self.wishlists_file)
            if wishlist_id in wishlists:
                del wishlists[wishlist_id]
                self._save_json(self.wishlists_file, wishlists)
                
                # Also remove subscription if exists
                self.unsubscribe(wishlist_id)
                return True
            return False
        except Exception as e:
            print(f"Error deleting wishlist: {e}")
            return False
    
    def subscribe(self, wishlist_id: str, email: str, market: str) -> bool:
        """Subscribe to email notifications for a wishlist"""
        try:
            subscriptions = self._load_json(self.subscriptions_file)
            
            subscriptions[wishlist_id] = {
                'email': email,
                'market': market,
                'subscribed_at': datetime.now().isoformat(),
                'active': True
            }
            
            self._save_json(self.subscriptions_file, subscriptions)
            return True
        except Exception as e:
            print(f"Error subscribing: {e}")
            return False
    
    def unsubscribe(self, wishlist_id: str) -> bool:
        """Unsubscribe from email notifications"""
        try:
            subscriptions = self._load_json(self.subscriptions_file)
            if wishlist_id in subscriptions:
                subscriptions[wishlist_id]['active'] = False
                self._save_json(self.subscriptions_file, subscriptions)
            return True
        except Exception as e:
            print(f"Error unsubscribing: {e}")
            return False
    
    def get_subscription(self, wishlist_id: str) -> Optional[Dict]:
        """Get subscription details for a wishlist"""
        subscriptions = self._load_json(self.subscriptions_file)
        return subscriptions.get(wishlist_id)
    
    def get_all_subscriptions(self) -> Dict:
        """Get all active subscriptions"""
        subscriptions = self._load_json(self.subscriptions_file)
        return {k: v for k, v in subscriptions.items() if v.get('active', False)}
    
    def export_wishlist(self, wishlist_id: str, results_df: pd.DataFrame, 
                       output_dir: str = "exports") -> Optional[str]:
        """Export wishlist results to CSV"""
        try:
            os.makedirs(output_dir, exist_ok=True)
            
            wishlist = self.load_wishlist(wishlist_id)
            if not wishlist:
                return None
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{wishlist['name'].replace(' ', '_')}_{timestamp}.csv"
            filepath = os.path.join(output_dir, filename)
            
            results_df.to_csv(filepath, index=False)
            return filepath
        except Exception as e:
            print(f"Error exporting wishlist: {e}")
            return None


class StockValidator:
    """Validate and suggest stock tickers"""
    
    def __init__(self):
        self.stock_names = self._load_stock_names()
    
    def _load_stock_names(self) -> Dict[str, str]:
        """Load common stock names and tickers"""
        # Common stock names to ticker mapping
        return {
            # India - Popular names
            'reliance': 'RELIANCE.NS',
            'reliance industries': 'RELIANCE.NS',
            'tcs': 'TCS.NS',
            'tata consultancy': 'TCS.NS',
            'tata consultancy services': 'TCS.NS',
            'hdfc bank': 'HDFCBANK.NS',
            'hdfc': 'HDFCBANK.NS',
            'infosys': 'INFY.NS',
            'infy': 'INFY.NS',
            'icici bank': 'ICICIBANK.NS',
            'icici': 'ICICIBANK.NS',
            'sbi': 'SBIN.NS',
            'state bank': 'SBIN.NS',
            'state bank of india': 'SBIN.NS',
            'itc': 'ITC.NS',
            'bharti airtel': 'BHARTIARTL.NS',
            'airtel': 'BHARTIARTL.NS',
            'wipro': 'WIPRO.NS',
            'hcl tech': 'HCLTECH.NS',
            'hcl': 'HCLTECH.NS',
            'maruti': 'MARUTI.NS',
            'maruti suzuki': 'MARUTI.NS',
            'asian paints': 'ASIANPAINT.NS',
            'titan': 'TITAN.NS',
            'bajaj finance': 'BAJFINANCE.NS',
            'kotak bank': 'KOTAKBANK.NS',
            'kotak': 'KOTAKBANK.NS',
            'axis bank': 'AXISBANK.NS',
            'axis': 'AXISBANK.NS',
            'larsen toubro': 'LT.NS',
            'lt': 'LT.NS',
            'l&t': 'LT.NS',
            'hindustan unilever': 'HINDUNILVR.NS',
            'hul': 'HINDUNILVR.NS',
            'sun pharma': 'SUNPHARMA.NS',
            'adani ports': 'ADANIPORTS.NS',
            'tata steel': 'TATASTEEL.NS',
            'tata motors': 'TATAMOTORS.NS',
            'irctc': 'IRCTC.NS',
            'indian railway': 'IRCTC.NS',
            'zomato': 'ZOMATO.NS',
            'paytm': 'PAYTM.NS',
            'nykaa': 'NYKAA.NS',
            
            # US - Popular names
            'apple': 'AAPL',
            'microsoft': 'MSFT',
            'google': 'GOOGL',
            'alphabet': 'GOOGL',
            'amazon': 'AMZN',
            'nvidia': 'NVDA',
            'meta': 'META',
            'facebook': 'META',
            'tesla': 'TSLA',
            'netflix': 'NFLX',
            'intel': 'INTC',
            'amd': 'AMD',
            'salesforce': 'CRM',
            'adobe': 'ADBE',
            'cisco': 'CSCO',
            'jpmorgan': 'JPM',
            'jp morgan': 'JPM',
            'johnson johnson': 'JNJ',
            'visa': 'V',
            'mastercard': 'MA',
            'walmart': 'WMT',
            'disney': 'DIS',
        }
    
    def validate_ticker(self, ticker: str) -> tuple[bool, str, str]:
        """
        Validate a stock ticker
        Returns: (is_valid, ticker, message)
        """
        import yfinance as yf
        
        ticker = ticker.strip().upper()
        
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            
            # Check if we got valid data
            if 'symbol' in info or 'longName' in info:
                company_name = info.get('longName', info.get('shortName', ticker))
                return True, ticker, f"✅ Found: {company_name}"
            else:
                return False, ticker, f"❌ Invalid ticker: {ticker}"
        except:
            return False, ticker, f"❌ Could not validate: {ticker}"
    
    def suggest_ticker(self, stock_name: str) -> Optional[str]:
        """Suggest ticker from stock name"""
        stock_name_lower = stock_name.lower().strip()
        
        # Direct match
        if stock_name_lower in self.stock_names:
            return self.stock_names[stock_name_lower]
        
        # Partial match
        for name, ticker in self.stock_names.items():
            if stock_name_lower in name or name in stock_name_lower:
                return ticker
        
        return None
    
    def search_stock(self, query: str) -> List[tuple[str, str]]:
        """Search for stocks matching query"""
        query_lower = query.lower().strip()
        results = []
        
        for name, ticker in self.stock_names.items():
            if query_lower in name or query_lower in ticker.lower():
                results.append((name.title(), ticker))
        
        return results[:10]  # Return top 10 matches
