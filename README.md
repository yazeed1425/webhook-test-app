# Webhook Test App

Minimal project for testing the **Dev Team Tracker** Discord bot.

## Setup webhook (do this first)

1. Make sure these are running in the parent project:
   ```powershell
   python run_api.py          # Terminal 1
   ngrok http 127.0.0.1:8000  # Terminal 2
   ```
2. Copy the ngrok HTTPS URL from Terminal 2.
3. In **this repo** → Settings → Webhooks → Add webhook:
   - **Payload URL:** `https://<ngrok-url>/webhooks/github`
   - **Content type:** `application/json`
   - **Secret:** must match `GITHUB_WEBHOOK_SECRET` in `.env`
   - **Events:** `push` and `pull_request`
4. Click **Redeliver** on the ping event — expect **200**, not 502.

## Discord

```
/register_github yazeed1425
```

## Trigger a test

```powershell
echo "webhook test" >> TEST.md
git add TEST.md
git commit -m "test: verify webhook delivery"
git push
```

Then check GitHub → Webhooks → Recent Deliveries (green = success).

## What this repo contains

A tiny inventory API with realistic commit history to generate meaningful AI summaries.
