#!/usr/bin/env python3
"""Fetches cryptocurrency prices from CoinDesk API."""

import requests
from datetime import datetime

COINDESK_API_URL = "https://data-api.coindesk.com/index/cc/v1/latest/tick"


def fetch_crypto_prices(instruments=None):
    """Fetch cryptocurrency prices from CoinDesk API."""
    if instruments is None:
        instruments = ["BTC-USD", "ETH-USD"]

    instruments_str = ",".join(instruments)

    params = {
        "market": "cadli",
        "instruments": instruments_str,
        "apply_mapping": "true"
    }

    headers = {"Content-type": "application/json; charset=UTF-8"}

    try:
        print("Calling CoinDesk API...")
        response = requests.get(COINDESK_API_URL, params=params, headers=headers, timeout=30)

        if response.status_code == 200:
            print("API call successful")
            return response.json(), datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            print(f"API error: {response.status_code}")
            return {}, datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    except Exception as e:
        print(f"Error fetching prices: {e}")
        return {}, datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def process_crypto_data(raw_data):
    """Process raw API response into simplified price data."""
    if not raw_data:
        return []

    processed = []
    data_entries = raw_data.get("Data", {})

    for instrument, data in data_entries.items():
        symbol = instrument.split("-")[0] if "-" in instrument else instrument
        value = data.get("VALUE")
        value_flag = data.get("VALUE_FLAG", "")
        timestamp = data.get("VALUE_LAST_UPDATE_TS")

        if timestamp:
            try:
                formatted_time = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
            except:
                formatted_time = str(timestamp)
        else:
            formatted_time = "N/A"

        processed.append({
            "symbol": symbol,
            "formatted_value": f"${value:,.2f}" if value else "N/A",
            "value_flag": value_flag,
            "timestamp": formatted_time
        })

    processed.sort(key=lambda x: x["symbol"])
    return processed
