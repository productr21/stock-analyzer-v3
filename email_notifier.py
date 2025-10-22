"""
Email Notification System for Stock Analysis
Sends email alerts before market opens based on wishlist analysis
"""

import smtplib
import schedule
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, time as dt_time
from typing import Dict, List
import pandas as pd
import pytz


# Market opening times (local time)
MARKET_TIMINGS = {
    'India': {
        'timezone': 'Asia/Kolkata',
        'open_time': dt_time(9, 15),  # 9:15 AM IST
        'close_time': dt_time(15, 30),  # 3:30 PM IST
        'notification_time': dt_time(8, 30),  # Send at 8:30 AM (45 min before)
        'days': [0, 1, 2, 3, 4],  # Monday to Friday
    },
    'US': {
        'timezone': 'America/New_York',
        'open_time': dt_time(9, 30),  # 9:30 AM EST
        'close_time': dt_time(16, 0),  # 4:00 PM EST
        'notification_time': dt_time(8, 45),  # Send at 8:45 AM (45 min before)
        'days': [0, 1, 2, 3, 4],  # Monday to Friday
    },
    'Hong Kong': {
        'timezone': 'Asia/Hong_Kong',
        'open_time': dt_time(9, 30),  # 9:30 AM HKT
        'close_time': dt_time(16, 0),  # 4:00 PM HKT
        'notification_time': dt_time(8, 45),  # Send at 8:45 AM
        'days': [0, 1, 2, 3, 4],  # Monday to Friday
    }
}


class EmailNotifier:
    """Handle email notifications for stock analysis"""
    
    def __init__(self, smtp_server: str = "smtp.gmail.com", smtp_port: int = 587):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = None
        self.sender_password = None
    
    def configure(self, sender_email: str, sender_password: str):
        """Configure email credentials"""
        self.sender_email = sender_email
        self.sender_password = sender_password
    
    def is_market_open(self, market: str) -> bool:
        """Check if market is currently open"""
        if market not in MARKET_TIMINGS:
            return False
        
        timing = MARKET_TIMINGS[market]
        tz = pytz.timezone(timing['timezone'])
        now = datetime.now(tz)
        
        # Check if today is a trading day
        if now.weekday() not in timing['days']:
            return False
        
        # Check if within trading hours
        current_time = now.time()
        return timing['open_time'] <= current_time <= timing['close_time']
    
    def should_send_notification(self, market: str) -> bool:
        """Check if we should send notification now"""
        if market not in MARKET_TIMINGS:
            return False
        
        timing = MARKET_TIMINGS[market]
        tz = pytz.timezone(timing['timezone'])
        now = datetime.now(tz)
        
        # Check if today is a trading day
        if now.weekday() not in timing['days']:
            return False
        
        # Check if it's notification time (within 5 minutes)
        current_time = now.time()
        notification_time = timing['notification_time']
        
        # Convert to minutes for comparison
        current_minutes = current_time.hour * 60 + current_time.minute
        notification_minutes = notification_time.hour * 60 + notification_time.minute
        
        # Within 5 minutes of notification time
        return abs(current_minutes - notification_minutes) <= 5
    
    def format_analysis_email(self, wishlist_name: str, results_df: pd.DataFrame, 
                             market: str) -> str:
        """Format analysis results into HTML email"""
        
        html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; }}
                h2 {{ color: #1f77b4; }}
                table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
                th {{ background-color: #1f77b4; color: white; padding: 10px; text-align: left; }}
                td {{ padding: 8px; border-bottom: 1px solid #ddd; }}
                .buy {{ color: #00ff00; font-weight: bold; }}
                .sell {{ color: #ff0000; font-weight: bold; }}
                .hold {{ color: #ffa500; font-weight: bold; }}
                .footer {{ margin-top: 30px; font-size: 12px; color: #666; }}
            </style>
        </head>
        <body>
            <h2>📈 Stock Analysis Alert: {wishlist_name}</h2>
            <p><strong>Market:</strong> {market}</p>
            <p><strong>Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>Stocks Analyzed:</strong> {len(results_df)}</p>
            
            <h3>Top Opportunities</h3>
            <table>
                <tr>
                    <th>Symbol</th>
                    <th>Company</th>
                    <th>Price</th>
                    <th>Score</th>
                    <th>Recommendation</th>
                    <th>Expected Return</th>
                    <th>Target 1</th>
                    <th>Target 2</th>
                    <th>Target 3</th>
                    <th>Stop Loss</th>
                </tr>
        """
        
        for _, row in results_df.iterrows():
            rec_class = row['recommendation'].lower()
            html += f"""
                <tr>
                    <td><strong>{row['symbol']}</strong></td>
                    <td>{row.get('name', row['symbol'])}</td>
                    <td>₹{row['price']:.2f}</td>
                    <td>{row['total_score']:.1f}/100</td>
                    <td class="{rec_class}">{row['recommendation']}</td>
                    <td>{row['expected_return_min']:.2f}% - {row['expected_return_max']:.2f}%</td>
                    <td>₹{row['target_1']:.2f}</td>
                    <td>₹{row['target_2']:.2f}</td>
                    <td>₹{row['target_3']:.2f}</td>
                    <td>₹{row['stop_loss']:.2f}</td>
                </tr>
            """
        
        html += """
            </table>
            
            <div class="footer">
                <p><strong>Disclaimer:</strong> This is an automated analysis for educational purposes only. 
                Not financial advice. Always do your own research and consult with financial advisors.</p>
                <p>To unsubscribe from these alerts, please update your wishlist settings.</p>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def send_email(self, recipient_email: str, subject: str, html_content: str) -> bool:
        """Send email notification"""
        if not self.sender_email or not self.sender_password:
            print("❌ Email not configured. Please set sender email and password.")
            return False
        
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.sender_email
            message["To"] = recipient_email
            
            # Add HTML content
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.sendmail(self.sender_email, recipient_email, message.as_string())
            
            print(f"✅ Email sent to {recipient_email}")
            return True
            
        except Exception as e:
            print(f"❌ Error sending email: {e}")
            return False
    
    def send_wishlist_alert(self, wishlist_name: str, results_df: pd.DataFrame,
                           recipient_email: str, market: str) -> bool:
        """Send wishlist analysis alert"""
        
        # Check if market is closed (don't send if market is closed)
        if self.is_market_open(market):
            print(f"⚠️ Market is currently open. Notification not sent.")
            return False
        
        subject = f"📈 Stock Alert: {wishlist_name} - {market} Market"
        html_content = self.format_analysis_email(wishlist_name, results_df, market)
        
        return self.send_email(recipient_email, subject, html_content)


class NotificationScheduler:
    """Schedule and manage email notifications"""
    
    def __init__(self, wishlist_manager, analyzer, notifier):
        self.wishlist_manager = wishlist_manager
        self.analyzer = analyzer
        self.notifier = notifier
    
    def process_wishlist(self, wishlist_id: str, subscription: Dict):
        """Process a wishlist and send notification if needed"""
        
        market = subscription['market']
        
        # Check if we should send notification
        if not self.notifier.should_send_notification(market):
            return
        
        # Load wishlist
        wishlist = self.wishlist_manager.load_wishlist(wishlist_id)
        if not wishlist:
            return
        
        print(f"📊 Processing wishlist: {wishlist['name']}")
        
        # Get stock list
        from stock_universe import STOCK_LISTS, add_custom_stocks
        
        base_tickers = STOCK_LISTS.get(wishlist['market'], [])
        if wishlist['custom_stocks']:
            tickers = add_custom_stocks(base_tickers, wishlist['custom_stocks'])
        else:
            tickers = base_tickers
        
        # Analyze stocks
        results_df = self.analyzer.analyze_market(
            tickers,
            limit=20,
            min_return=wishlist['min_return']
        )
        
        if not results_df.empty:
            # Send email
            self.notifier.send_wishlist_alert(
                wishlist['name'],
                results_df,
                subscription['email'],
                market
            )
    
    def run_scheduler(self):
        """Run the notification scheduler"""
        
        def check_and_send():
            """Check all subscriptions and send if needed"""
            subscriptions = self.wishlist_manager.get_all_subscriptions()
            
            for wishlist_id, subscription in subscriptions.items():
                try:
                    self.process_wishlist(wishlist_id, subscription)
                except Exception as e:
                    print(f"Error processing wishlist {wishlist_id}: {e}")
        
        # Schedule checks every 5 minutes
        schedule.every(5).minutes.do(check_and_send)
        
        print("🔔 Notification scheduler started...")
        print("Press Ctrl+C to stop")
        
        while True:
            schedule.run_pending()
            time.sleep(60)


def get_market_status(market: str) -> Dict:
    """Get current market status"""
    if market not in MARKET_TIMINGS:
        return {'error': 'Unknown market'}
    
    timing = MARKET_TIMINGS[market]
    tz = pytz.timezone(timing['timezone'])
    now = datetime.now(tz)
    
    is_trading_day = now.weekday() in timing['days']
    current_time = now.time()
    is_open = timing['open_time'] <= current_time <= timing['close_time'] if is_trading_day else False
    
    return {
        'market': market,
        'timezone': timing['timezone'],
        'current_time': now.strftime('%Y-%m-%d %H:%M:%S %Z'),
        'is_trading_day': is_trading_day,
        'is_open': is_open,
        'open_time': timing['open_time'].strftime('%H:%M'),
        'close_time': timing['close_time'].strftime('%H:%M'),
        'notification_time': timing['notification_time'].strftime('%H:%M'),
    }
