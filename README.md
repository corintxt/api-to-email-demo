# API to Email Demo

A simple project to fetch data from an API (cryptocurrency prices) and send to a user via email. Only 220 lines of code across 3 scripts.

## Architecture

This app has three files in the `src/` folder, each with a clear job:

```
src/
├── main.py      →  Orchestrator: loads config, calls the other modules
├── fetcher.py   →  Gets data from the CoinDesk API
└── notifier.py  →  Sends an HTML email via Mailgun
```

**The flow:**
1. `main.py` reads your config and calls `fetcher.py`
2. `fetcher.py` hits the CoinDesk API and returns price data
3. `main.py` passes that data to `notifier.py`
4. `notifier.py` builds an HTML email and sends it via Mailgun

## Quick Start

1. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install requests python-dotenv
   ```

3. **Create a `.env` file** with your Mailgun credentials (based on `.env.template`):
   ```
   CRYPTO_INSTRUMENTS=BTC-USD,ETH-USD
   MAILGUN_API_KEY=your_api_key
   MAILGUN_DOMAIN=your_domain.mailgun.org
   NOTIFICATION_EMAIL=you@example.com
   ```

4. **Run it**
   ```bash
   python src/main.py
   ```

You'll see output like:
```
Email to API – Cryptocurrency Price Notifier
Fetching prices for: BTC-USD, ETH-USD
Calling CoinDesk API...
API call successful
Processing price data...
Sending email to you@example.com...
Building email content...
Sending via Mailgun...
Email sent to you@example.com with 2 prices
```

## The Code

### main.py
The entry point. Loads environment variables, validates config, and coordinates the workflow.

### fetcher.py
Two functions:
- `fetch_crypto_prices()` - Calls the CoinDesk API
- `process_crypto_data()` - Extracts symbol, price, and direction (UP/DOWN)

### notifier.py
- `send_email_notification()` - Builds HTML and sends via Mailgun

## Adding More Cryptocurrencies

Edit `CRYPTO_INSTRUMENTS` in your `.env`:
```
CRYPTO_INSTRUMENTS=BTC-USD,ETH-USD,SOL-USD,DOGE-USD
```

## Requirements

- Python 3.9+
- [Free Mailgun account](https://signup.mailgun.com/new/signup?plan_name=dev_free) (for sending emails)
- No API key needed for price data (CoinDesk is public)
