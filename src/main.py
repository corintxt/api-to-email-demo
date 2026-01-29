#!/usr/bin/env python3
"""
API to Email Demo - Main Orchestrator

This is a simplified demo that fetches cryptocurrency prices from CoinDesk API
and sends them via email. No API keys required and no cloud dependencies.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Import our modules
from fetcher import fetch_crypto_prices, process_crypto_data
from notifier import send_email_notification

# Load environment variables from parent directory
load_dotenv(Path(__file__).parent.parent / ".env")

# Configuration
CRYPTO_INSTRUMENTS = os.getenv("CRYPTO_INSTRUMENTS", "BTC-USD,ETH-USD")  # Comma-separated instruments

# Email configuration
MAILGUN_API_KEY = os.getenv("MAILGUN_API_KEY")
MAILGUN_DOMAIN = os.getenv("MAILGUN_DOMAIN")
NOTIFICATION_EMAIL = os.getenv("NOTIFICATION_EMAIL")


def run():
    """Main execution function"""
    print("Email to API – Cryptocurrency Price Notifier")

    if not all([MAILGUN_API_KEY, MAILGUN_DOMAIN, NOTIFICATION_EMAIL]):
        print("ERROR: Missing MAILGUN_API_KEY, MAILGUN_DOMAIN, or NOTIFICATION_EMAIL")
        return 1

    try:
        instruments_list = [inst.strip() for inst in CRYPTO_INSTRUMENTS.split(",") if inst.strip()]
        print(f"Fetching prices for: {', '.join(instruments_list)}")
        raw_data, timestamp = fetch_crypto_prices(instruments=instruments_list)

        if not raw_data:
            print("No data returned from API")
            send_email_notification(
                [], timestamp,
                MAILGUN_API_KEY, MAILGUN_DOMAIN, NOTIFICATION_EMAIL,
                enabled=True
            )
            return 0

        print("Processing price data...")
        processed_prices = process_crypto_data(raw_data)

        if not processed_prices:
            print("No prices after processing")
            return 0

        print(f"Sending email to {NOTIFICATION_EMAIL}...")
        success = send_email_notification(
            processed_prices,
            timestamp,
            MAILGUN_API_KEY,
            MAILGUN_DOMAIN,
            NOTIFICATION_EMAIL,
            enabled=True
        )

        if success:
            print(f"Email sent to {NOTIFICATION_EMAIL} with {len(processed_prices)} prices")
            return 0
        else:
            print("Email notification failed")
            return 1

    except Exception as e:
        print(f"Error: {str(e)}")
        return 1


if __name__ == "__main__":
    exit_code = run()
    sys.exit(exit_code)
