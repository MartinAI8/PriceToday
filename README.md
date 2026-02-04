# 🥇 Gold Price Twitter Bot

Automated Twitter bot that posts the current gold price daily at 00:01.

**Twitter Account**: [@GoldPriceToday](https://twitter.com/GoldPriceToday)

## 📊 Tweet Format

```
The price of gold today on February 04, 2026 is $2,850.45.
```

## 🚀 Features

- ✅ Fetches real-time gold prices from multiple APIs
- ✅ Automatic fallback to alternative APIs if primary fails
- ✅ Posts daily at 00:01 (configurable)
- ✅ Comprehensive error handling and logging
- ✅ Free to run with GitHub Actions
- ✅ Easy to set up and maintain

## 🔧 Setup

### Prerequisites

1. **Twitter Developer Account** with API access
2. **Gold Price API Key** (choose one):
   - [Metals-API.com](https://metals-api.com) - 50 requests/month free
   - [GoldAPI.io](https://www.goldapi.io) - 100 requests/month free
   - [MetalPriceAPI.com](https://metalpriceapi.com) - Free tier available

### Quick Start (GitHub Actions)

1. **Fork this repository**

2. **Set up Repository Secrets**
   
   Go to: `Settings` → `Secrets and variables` → `Actions` → `New repository secret`
   
   Add the following secrets:
   
   ```
   METALS_API_KEY          # Your Metals-API key
   TWITTER_API_KEY         # Twitter API Key
   TWITTER_API_SECRET      # Twitter API Secret
   TWITTER_ACCESS_TOKEN    # Twitter Access Token
   TWITTER_ACCESS_TOKEN_SECRET  # Twitter Access Token Secret
   ```
   
   Optional (for fallback APIs):
   ```
   GOLD_API_KEY           # GoldAPI.io key (fallback)
   METALPRICE_API_KEY     # MetalPriceAPI key (second fallback)
   ```

3. **Enable GitHub Actions**
   
   Go to the `Actions` tab and enable workflows if prompted.

4. **Test the workflow**
   
   - Go to `Actions` → `Daily Gold Price Tweet`
   - Click `Run workflow` → `Run workflow`
   - Check the logs to see if it worked!

5. **Done!** 
   
   The bot will now run automatically every day at 00:01 UTC.

## 📅 Scheduling

The bot runs daily at **00:01 UTC** by default.

**Convert to your timezone:**
- 00:01 UTC = 01:01 CET (winter) / 02:01 CEST (summer)
- 00:01 UTC = 16:01 PST (previous day) / 17:01 PDT (previous day)

To change the schedule, edit `.github/workflows/daily_gold_price.yml`:

```yaml
schedule:
  - cron: '1 0 * * *'  # Format: minute hour day month weekday
```

Cron examples:
```
'1 0 * * *'   # 00:01 UTC daily
'0 12 * * *'  # 12:00 UTC daily
'30 6 * * 1'  # 06:30 UTC every Monday
```

## 🖥️ Local Testing

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/gold-price-bot.git
cd gold-price-bot

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env with your API keys
nano .env
```

### Run the bot

```bash
python gold_twitter_bot_advanced.py
```

Expected output:
```
============================================================
🥇 Gold Price Twitter Bot
Running at: 2026-02-04 15:30:00
============================================================
Attempting to fetch gold price...
✓ Got price from metals-api.com: $2,850.45

💰 Current gold price: $2,850.45 per troy ounce

📤 Attempting to post tweet...
✓ Tweet posted successfully!
  Tweet ID: 1234567890
  Content: The price of gold today on February 04, 2026 is $2,850.45.

✅ Bot completed successfully!
```

## 📝 Configuration

### Environment Variables

Create a `.env` file with the following:

```bash
# Gold Price APIs (at least one required)
METALS_API_KEY=your_metals_api_key_here
GOLD_API_KEY=your_gold_api_key_here          # Optional fallback
METALPRICE_API_KEY=your_metalprice_key_here  # Optional fallback

# Twitter API (all required)
TWITTER_API_KEY=your_twitter_api_key
TWITTER_API_SECRET=your_twitter_api_secret
TWITTER_ACCESS_TOKEN=your_access_token
TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret
```

## 🔍 Troubleshooting

### Tweet not posting?

1. **Check Twitter API permissions**
   - Your app must have "Read and Write" permissions
   - Regenerate Access Tokens after changing permissions

2. **Verify credentials**
   - All 4 Twitter credentials must be set correctly
   - No extra spaces or quotes in environment variables

3. **Check API rate limits**
   - Twitter Free tier: 1,500 tweets/month (more than enough)

### Gold price not fetching?

1. **Check API key**
   - Ensure your API key is valid and active
   - Check if you've exceeded monthly request limit

2. **Try alternative APIs**
   - The bot automatically tries multiple APIs
   - You can add keys for fallback APIs

3. **Test API manually**
   ```bash
   curl "https://metals-api.com/api/latest?access_key=YOUR_KEY&base=USD&symbols=XAU"
   ```

### GitHub Actions not running?

1. **Enable workflows**
   - Go to Actions tab and enable workflows

2. **Check workflow syntax**
   - YAML files are sensitive to indentation
   - Validate with a YAML linter

3. **Verify secrets**
   - All required secrets must be set in repository settings

## 📊 Monitoring

### GitHub Actions

Check execution logs:
1. Go to the `Actions` tab
2. Click on the latest workflow run
3. Expand steps to see detailed logs

### Cost

- **GitHub Actions**: Free (2,000 minutes/month for private repos, unlimited for public)
- **APIs**: Free tier is sufficient (30-31 requests/month)
- **Twitter API**: Free (v2 API)

**Total cost: $0/month** ✅

## 🎨 Customization

### Add hashtags

Edit `gold_twitter_bot_advanced.py`, line ~125:

```python
tweet_text = f"The price of gold today on {today} is ${price:,.2f}. #Gold #GoldPrice #Investing"
```

### Change date format

```python
# Current: "February 04, 2026"
today = datetime.now().strftime("%B %d, %Y")

# Alternative formats:
today = datetime.now().strftime("%d/%m/%Y")     # "04/02/2026"
today = datetime.now().strftime("%Y-%m-%d")     # "2026-02-04"
today = datetime.now().strftime("%d %b %Y")     # "04 Feb 2026"
```

### Add price change indicator

Track previous day's price and show difference:

```python
# Calculate change
change = current_price - previous_price
symbol = "↑" if change > 0 else "↓"
tweet_text = f"The price of gold today on {today} is ${price:,.2f}. ({symbol} ${abs(change):.2f})"
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

MIT License - feel free to use this bot for your own projects!

## ⚠️ Disclaimer

This bot provides gold price information for educational purposes only. Prices are fetched from third-party APIs and may not reflect real-time market prices. Not financial advice.

## 📧 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review the setup instructions
3. Open an issue on GitHub
4. Check API documentation for your providers

---

**Made with ❤️ for gold enthusiasts**
