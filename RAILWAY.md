# Deploying on Railway

[Railway](https://railway.com/) is a platform for deploying web apps, servers and databases in the cloud.

The instructions below explain how to deploy the API-to-email application and trigger it at set times every day.

## Steps

1. **Push your code to GitHub**

2. **Create a Railway account** at [railway.app](https://railway.app)

3. **Create a new project**
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository

4. **Add environment variables**

   Go to your service → Variables → Add these:
   ```
   MAILGUN_API_KEY=your_api_key
   MAILGUN_DOMAIN=your_domain.mailgun.org
   NOTIFICATION_EMAIL=you@example.com
   CRYPTO_INSTRUMENTS=BTC-USD,ETH-USD
   ```

5. **Set the start command**

   Go to Settings → Deploy → Custom Start Command:
   ```
   python src/main.py
   ```

6. **Enable cron scheduling**

   Go to Settings → Cron Schedule and set your schedule:
   - `0 9 * * *` = Daily at 9:00 AM UTC
   - `0 */6 * * *` = Every 6 hours
   - `0 9,18 * * *` = Twice daily (9 AM and 6 PM UTC)

7. **Deploy**

   Railway will automatically deploy when you push to GitHub.

8. **Stopping the project**

   To pause scheduled runs: Go to Settings → Cron Schedule → clear the schedule field.

   To stop completely: Go to Settings → Delete Service.

## Cost

Railway's free tier includes $5/month of usage. This script runs for a few seconds, so daily runs will stay well within the free tier.

## Logs

View logs in the Railway dashboard under Deployments → View Logs.
