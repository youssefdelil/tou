import os
import tweepy
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

class TwitterScraper:
    def __init__(self):
        """تهيئة Twitter API"""
        api_key = os.getenv('TWITTER_API_KEY')
        api_secret = os.getenv('TWITTER_API_SECRET')
        access_token = os.getenv('TWITTER_ACCESS_TOKEN')
        access_secret = os.getenv('TWITTER_ACCESS_SECRET')
        bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
        
        if not all([api_key, api_secret, access_token, access_secret]):
            raise ValueError("يرجى إضافة بيانات Twitter API في ملف .env")
        
        # تهيئة API v1.1 للبحث الأساسي
        auth = tweepy.OAuthHandler(api_key, api_secret)
        auth.set_access_token(access_token, access_secret)
        self.api = tweepy.API(auth, wait_on_rate_limit=True)
        
        # تهيئة API v2 للبحث المتقدم
        if bearer_token:
            self.client = tweepy.Client(bearer_token=bearer_token)
        else:
            self.client = None
    
    def search_trump_macron_jokes(self, max_tweets=50):
        """البحث عن تغريدات مضحكة عن ترامب وماكرون"""
        try:
            tweets_data = []
            
            # استعلامات البحث
            queries = [
                "Trump Macron funny OR joke OR humor",
                "ترامب ماكرون نكتة OR مضحك",
                "Trump Macron meme",
                "(Trump OR Macron) comedy"
            ]
            
            for query in queries:
                try:
                    if self.client:
                        # استخدام API v2
                        tweets = self.client.search_recent_tweets(
                            query=query,
                            max_results=min(max_tweets // len(queries), 100),
                            tweet_fields=['created_at', 'public_metrics', 'lang']
                        )
                        
                        if tweets.data:
                            for tweet in tweets.data:
                                tweets_data.append({
                                    'text': tweet.text,
                                    'created_at': tweet.created_at,
                                    'metrics': tweet.public_metrics,
                                    'lang': tweet.lang
                                })
                    else:
                        # استخدام API v1.1
                        tweets = self.api.search_tweets(
                            q=query,
                            count=max_tweets // len(queries),
                            lang='en',
                            result_type='popular'
                        )
                        
                        for tweet in tweets:
                            tweets_data.append({
                                'text': tweet.text,
                                'created_at': tweet.created_at,
                                'metrics': {
                                    'retweet_count': tweet.retweet_count,
                                    'favorite_count': tweet.favorite_count
                                },
                                'lang': 'en'
                            })
                except Exception as e:
                    print(f"خطأ في البحث عن '{query}': {str(e)}")
                    continue
            
            # ترتيب حسب الشعبية
            tweets_data.sort(
                key=lambda x: x['metrics'].get('retweet_count', 0) + 
                             x['metrics'].get('favorite_count', 0),
                reverse=True
            )
            
            return tweets_data[:max_tweets]
        
        except Exception as e:
            print(f"خطأ في البحث: {str(e)}")
            return []
    
    def format_tweets_for_analysis(self, tweets_data):
        """تنسيق التغريدات للتحليل"""
        formatted = []
        for i, tweet in enumerate(tweets_data, 1):
            formatted.append(f"""
تغريدة {i}:
النص: {tweet['text']}
التاريخ: {tweet['created_at']}
إعادة التغريد: {tweet['metrics'].get('retweet_count', 0)}
الإعجابات: {tweet['metrics'].get('favorite_count', 0)}
---
""")
        return "\n".join(formatted)
