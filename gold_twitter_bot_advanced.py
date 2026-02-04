"""
Daily Gold Price Twitter Bot - Advanced Version
Posts the current gold price daily at 00:01
With fallback APIs and better error handling
"""

import requests
from datetime import datetime
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_gold_price_metals_api():
    """Fetch gold price from metals-api.com"""
    api_key = os.getenv('METALS_API_KEY')
    if not api_key:
        return None
    
    url = f'https://metals-api.com/api/latest?access_key={api_key}&base=USD&symbols=XAU'
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        if data.get('success'):
            rate_per_gram = data['rates']['XAU']
            price_per_ounce = (1 / rate_per_gram) * 31.1035
            return round(price_per_ounce, 2)
    except Exception as e:
        print(f"Error with metals-api.com: {e}")
    
    return None

def get_gold_price_goldapi():
    """Fetch gold price from goldapi.io (fallback)"""
    api_key = os.getenv('GOLD_API_KEY')
    if not api_key:
        return None
    
    url = 'https://www.goldapi.io/api/XAU/USD'
    headers = {
        'x-access-token': api_key,
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        
        if 'price' in data:
            return round(data['price'], 2)
    except Exception as e:
        print(f"Error with goldapi.io: {e}")
    
    return None

def get_gold_price_metalpriceapi():
    """Fetch gold price from metalpriceapi.com (second fallback)"""
    api_key = os.getenv('METALPRICE_API_KEY')
    if not api_key:
        return None
    
    url = f'https://api.metalpriceapi.com/v1/latest?api_key={api_key}&base=USD&currencies=XAU'
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        if data.get('success') and 'rates' in data:
            rate_per_gram = data['rates']['XAU']
            price_per_ounce = (1 / rate_per_gram) * 31.1035
            return round(price_per_ounce, 2)
    except Exception as e:
        print(f"Error with metalpriceapi.com: {e}")
    
    return None

def get_gold_price():
    """
    Fetch current gold price with fallback options
    Tries multiple APIs until one succeeds
    """
    print("Attempting to fetch gold price...")
    
    # Try primary API
    price = get_gold_price_metals_api()
    if price:
        print(f"✓ Got price from metals-api.com: ${price:,.2f}")
        return price
    
    # Try first fallback
    price = get_gold_price_goldapi()
    if price:
        print(f"✓ Got price from goldapi.io: ${price:,.2f}")
        return price
    
    # Try second fallback
    price = get_gold_price_metalpriceapi()
    if price:
        print(f"✓ Got price from metalpriceapi.com: ${price:,.2f}")
        return price
    
    print("✗ Failed to fetch gold price from all APIs")
    return None

def post_tweet(price):
    """
    Post tweet with gold price using tweepy
    """
    try:
        import tweepy
    except ImportError:
        print("Error: tweepy not installed. Run: pip install tweepy")
        return False
    
    # Get Twitter API credentials
    api_key = os.getenv('TWITTER_API_KEY')
    api_secret = os.getenv('TWITTER_API_SECRET')
    access_token = os.getenv('TWITTER_ACCESS_TOKEN')
    access_token_secret = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')
    
    # Validate credentials
    if not all([api_key, api_secret, access_token, access_token_secret]):
        print("Error: Missing Twitter API credentials")
        print("Please set: TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET")
        return False
    
    try:
        # Authenticate
        client = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )
        
        # Create tweet text
        today = datetime.now().strftime("%B %d, %Y")
        tweet_text = f"The price of gold today on {today} is ${price:,.2f}."
        
        # Post tweet
        response = client.create_tweet(text=tweet_text)
        print(f"✓ Tweet posted successfully!")
        print(f"  Tweet ID: {response.data['id']}")
        print(f"  Content: {tweet_text}")
        return True
        
    except tweepy.TweepyException as e:
        print(f"✗ Twitter API error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error posting tweet: {e}")
        return False

def main():
    """Main function to run the bot"""
    print("=" * 60)
    print(f"🥇 Gold Price Twitter Bot")
    print(f"Running at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Get current gold price
    price = get_gold_price()
    
    if not price:
        print("\n❌ Failed to retrieve gold price from all sources")
        print("Please check your API keys and internet connection")
        sys.exit(1)
    
    print(f"\n💰 Current gold price: ${price:,.2f} per troy ounce")
    
    # Post to Twitter
    print("\n📤 Attempting to post tweet...")
    success = post_tweet(price)
    
    if success:
        print("\n✅ Bot completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Failed to post tweet")
        sys.exit(1)

if __name__ == "__main__":
    main()
