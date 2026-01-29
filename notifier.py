#!/usr/bin/env python3
"""Sends email notifications via Mailgun."""

import requests


def send_email_notification(crypto_prices, timestamp, mailgun_api_key, mailgun_domain, to_email, enabled=True):
    """Send email notification with crypto price summary."""
    if not enabled or not all([mailgun_api_key, mailgun_domain, to_email]):
        return False

    try:
        print("Building email content...")
        subject = f"Crypto Price Report ({timestamp})"
        html_body = _generate_html(crypto_prices, timestamp)

        print("Sending via Mailgun...")
        response = requests.post(
            f"https://api.mailgun.net/v3/{mailgun_domain}/messages",
            auth=("api", mailgun_api_key),
            data={
                "from": f"Crypto Demo <noreply@{mailgun_domain}>",
                "to": to_email,
                "subject": subject,
                "html": html_body
            },
            timeout=30
        )

        return response.status_code == 200

    except Exception:
        return False


def _generate_html(crypto_prices, timestamp):
    """Generate HTML email body."""
    if not crypto_prices:
        return "<p>No crypto price data available.</p>"

    rows = ""
    for p in crypto_prices:
        flag = p.get('value_flag', '')
        color = '#00aa00' if flag == 'UP' else '#cc0000' if flag == 'DOWN' else '#666'
        rows += f"""
        <tr>
            <td><strong>{p.get('symbol', 'N/A')}</strong></td>
            <td style='text-align: right;'>{p.get('formatted_value', 'N/A')}</td>
            <td style='text-align: center; color: {color};'>{flag or '-'}</td>
        </tr>"""

    return f"""
    <html>
    <body>
        <h2>Crypto Price Report</h2>
        <p>Fetched: {timestamp}</p>
        <table border='1' cellpadding='8' style='border-collapse: collapse;'>
            <tr style='background: #f2f2f2;'>
                <th>Symbol</th>
                <th>Price (USD)</th>
                <th>Direction</th>
            </tr>
            {rows}
        </table>
        <p><small>Demo - Data from CoinDesk API</small></p>
    </body>
    </html>
    """
