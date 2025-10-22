"""
News Scraper Module
Fetches news from various Indian financial news sources
"""
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import config
from newsapi import NewsApiClient


class NewsScraper:
    def __init__(self):
        self.news_api_key = config.NEWS_API_KEY
        self.newsapi = None
        if self.news_api_key:
            try:
                self.newsapi = NewsApiClient(api_key=self.news_api_key)
            except:
                pass
    
    def get_stock_name_variations(self, symbol):
        """
        Get different variations of stock name for better search
        """
        # Remove exchange suffix
        clean_symbol = symbol.replace('.NS', '').replace('.BO', '')
        
        # Common company name mappings
        name_map = {
            'TATASTEEL': ['Tata Steel', 'TATASTEEL'],
            'RELIANCE': ['Reliance Industries', 'RIL'],
            'INFY': ['Infosys', 'INFY'],
            'TCS': ['Tata Consultancy Services', 'TCS'],
            'HDFCBANK': ['HDFC Bank', 'HDFCBANK'],
            'ICICIBANK': ['ICICI Bank', 'ICICIBANK'],
            'SBIN': ['State Bank of India', 'SBI'],
            'BHARTIARTL': ['Bharti Airtel', 'Airtel'],
            'ITC': ['ITC Limited', 'ITC'],
            'WIPRO': ['Wipro', 'WIPRO']
        }
        
        return name_map.get(clean_symbol, [clean_symbol])
    
    def fetch_news_from_api(self, stock_symbol, days=7):
        """
        Fetch news using NewsAPI
        """
        if not self.newsapi:
            return []
        
        articles = []
        search_terms = self.get_stock_name_variations(stock_symbol)
        
        try:
            for term in search_terms:
                from_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
                
                response = self.newsapi.get_everything(
                    q=term,
                    from_param=from_date,
                    language='en',
                    sort_by='relevancy',
                    page_size=20
                )
                
                if response['status'] == 'ok':
                    for article in response['articles']:
                        articles.append({
                            'title': article['title'],
                            'description': article['description'],
                            'url': article['url'],
                            'source': article['source']['name'],
                            'published_at': article['publishedAt'],
                            'content': article.get('content', '')
                        })
        except Exception as e:
            print(f"Error fetching news from API: {str(e)}")
        
        return articles
    
    def scrape_moneycontrol(self, stock_symbol):
        """
        Scrape news from Moneycontrol
        """
        articles = []
        clean_symbol = stock_symbol.replace('.NS', '').replace('.BO', '')
        
        try:
            # Moneycontrol news URL (this is a simplified example)
            url = f"https://www.moneycontrol.com/news/tags/{clean_symbol.lower()}.html"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find news articles (structure may vary)
                news_items = soup.find_all('li', class_='clearfix')[:10]
                
                for item in news_items:
                    try:
                        title_tag = item.find('h2') or item.find('a')
                        if title_tag:
                            title = title_tag.get_text(strip=True)
                            link = title_tag.get('href', '')
                            
                            articles.append({
                                'title': title,
                                'url': link,
                                'source': 'Moneycontrol',
                                'published_at': datetime.now().isoformat()
                            })
                    except:
                        continue
        except Exception as e:
            print(f"Error scraping Moneycontrol: {str(e)}")
        
        return articles
    
    def scrape_economic_times(self, stock_symbol):
        """
        Scrape news from Economic Times
        """
        articles = []
        clean_symbol = stock_symbol.replace('.NS', '').replace('.BO', '')
        
        try:
            # Economic Times search URL
            search_term = '+'.join(self.get_stock_name_variations(stock_symbol))
            url = f"https://economictimes.indiatimes.com/topic/{clean_symbol.lower()}"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find news articles
                news_items = soup.find_all('div', class_='eachStory')[:10]
                
                for item in news_items:
                    try:
                        title_tag = item.find('h3') or item.find('a')
                        if title_tag:
                            title = title_tag.get_text(strip=True)
                            link = title_tag.get('href', '')
                            
                            if not link.startswith('http'):
                                link = 'https://economictimes.indiatimes.com' + link
                            
                            articles.append({
                                'title': title,
                                'url': link,
                                'source': 'Economic Times',
                                'published_at': datetime.now().isoformat()
                            })
                    except:
                        continue
        except Exception as e:
            print(f"Error scraping Economic Times: {str(e)}")
        
        return articles
    
    def get_all_news(self, stock_symbol, days=7):
        """
        Aggregate news from all sources
        """
        all_articles = []
        
        # Fetch from NewsAPI if available
        if self.newsapi:
            api_articles = self.fetch_news_from_api(stock_symbol, days)
            all_articles.extend(api_articles)
        
        # Scrape from Indian sources
        mc_articles = self.scrape_moneycontrol(stock_symbol)
        all_articles.extend(mc_articles)
        
        et_articles = self.scrape_economic_times(stock_symbol)
        all_articles.extend(et_articles)
        
        # Remove duplicates based on title
        seen_titles = set()
        unique_articles = []
        
        for article in all_articles:
            title = article.get('title', '').lower()
            if title and title not in seen_titles:
                seen_titles.add(title)
                unique_articles.append(article)
        
        return unique_articles
    
    def get_twitter_posts(self, stock_symbol, limit=50):
        """
        Get Twitter/X posts about a stock
        Note: This is a placeholder. In production, use Twitter API or snscrape
        """
        # This would require Twitter API credentials or web scraping
        # For now, returning empty list
        # In production, implement using tweepy or snscrape
        
        tweets = []
        clean_symbol = stock_symbol.replace('.NS', '').replace('.BO', '')
        
        # Placeholder for Twitter integration
        # You would use tweepy or snscrape here
        
        return tweets
    
    def get_investor_insights(self, stock_symbol):
        """
        Scrape investor insights from forums and expert analysis sites
        """
        insights = []
        
        # This would scrape from:
        # - Screener.in comments
        # - ValuePickr forum
        # - Reddit r/IndianStockMarket
        # - Investing.com comments
        
        # Placeholder for now
        return insights
    
    def calculate_news_score(self, articles, sentiment_analyzer):
        """
        Calculate news quality and sentiment score
        """
        if not articles:
            return {
                'score': 50,
                'article_count': 0,
                'sentiment': 'NEUTRAL'
            }
        
        # Analyze sentiment of all articles
        from utils.sentiment_analysis import SentimentAnalyzer
        
        analyzer = SentimentAnalyzer()
        sentiment_result = analyzer.analyze_news_sentiment(articles)
        
        # Factor in news volume (more news = more interest)
        volume_score = min(100, len(articles) * 5)
        
        # Combined score
        news_score = (sentiment_result['score'] * 0.7) + (volume_score * 0.3)
        
        return {
            'score': news_score,
            'article_count': len(articles),
            'sentiment': sentiment_result['sentiment'],
            'sentiment_details': sentiment_result
        }
