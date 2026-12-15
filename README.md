# Snake Engine bot - free Render deploy

Your developer's Telegram shop bot, rebranded to **Snake Engine**, with every secret
moved out of the files and into Render environment variables.

## What changed vs. the original zip

| File | Change |
|---|---|
| `config.py` | `BOT_TOKEN`, `ADMIN_ID`, `ADMIN_IDS`, `ADMIN_PIN`, `PANEL_PIN`, `API_MID`, `UPI_ID`, `QR_API_URL`, `VERIFY_API_URL`, `BOT_NAME`, `ADMIN_USERNAME`, `PANEL_LOGO_URL` all read from environment variables. `BOT_NAME` defaults to `Snake Engine`. `ADMIN_PORT` follows Render's `PORT`. |
| `bot.py` | Stops with a clear message if `BOT_TOKEN` is missing. |
| `admin.py` | Flask session secret is random instead of the hardcoded string. |
| `Dockerfile` | Health check uses `$PORT` instead of a fixed 3000. |
| `render.yaml` | `plan: free`, no paid disk, secrets declared with `sync: false`. |

The shop logic, pricing, emojis and admin pages are unchanged.

## Branding (Snake Engine)

- **Name:** `Snake Engine` (set `BOT_NAME` in Render to change it again).
- **Logo:** the crowned green snake emblem is embedded inside `config.py` as a base64 PNG
  (transparent background), so the panel works with no external image host. A full-size copy
  also sits at `assets/logo.png`. To swap it later, set `PANEL_LOGO_URL` to any public image
  URL, or drop a new base64 data URI into `_LOGO_DATA_URI`.
- **Colours:** panel theme is built from the logo — snake green `#17C60D` (primary),
  `#4ADE3B` (light), `#0A7A03` (deep) on near-black charcoal `#0B100D` / `#131A16` / `#19211B`.
  All of it lives in the CSS variables at the top of `BASE_CSS` in `admin.py`.
  Red stays reserved for destructive actions and errors, amber for promos, violet for VIP accents.

## Environment variables to set in Render -> Environment

| Key | Value |
|---|---|
| `BOT_TOKEN` | your token from @BotFather |
| `ADMIN_ID` | your own numeric Telegram ID (from @userinfobot) |
| `ADMIN_IDS` | same ID, or `111,222` for several admins |
| `ADMIN_PIN` | a new PIN for the web panel |
| `API_MID` | your PayTM merchant MID |
| `UPI_ID` | the UPI ID that must receive customer money |
| `PAYTM_MERCHANT_KEY` | your PayTM secret key - required, the new verify.php needs it |
| `ADMIN_USERNAME` | your Telegram @handle, without the @ (optional) |
| `FLASK_SECRET` | optional; any long random string |

## Local test (optional)

```bash
pip install -r requirements.txt
BOT_TOKEN="123:abc" ADMIN_ID="123" ADMIN_PIN="pin" python start.py
```

## Data on the free plan

`/app/data` is wiped whenever the service restarts or redeploys. The bot zips
that folder and sends it to your admin chat every hour. After a restart, send
that zip back to the bot and use `/newdata` to restore.


## PayTM automatic payment flow (v2 update)

For India users, **Add Funds** creates an open-amount UPI QR (the QR request does
not send a fixed amount). The bot then verifies the returned order automatically
at the configured interval. A successful `TXN_SUCCESS` response credits the
verified amount to the user's INR wallet, records the transaction/order for
duplicate-credit protection, notifies admins, and removes the QR message.
Non-success statuses such as `TXN_FAILURE` are treated as pending until the
local QR expiry. The default local expiry is 5 minutes.

Required Render environment variables:
- `API_MID`
- `UPI_ID`
- `PAYTM_MERCHANT_KEY`
- `BOT_TOKEN`, `ADMIN_ID` (and optional `ADMIN_IDS`)

Optional payment tuning:
- `PAYMENT_QR_EXPIRY_SECONDS` (default `300`)
- `PAYMENT_CHECK_INTERVAL_SECONDS` (default `2`)
- `PAYMENT_HTTP_TIMEOUT_SECONDS` (default `8`)
- `PAYMENT_MAX_AMOUNT` (default `100000`)

Important: this worker verifies while the bot process is running. If the process
restarts while a QR is pending, that in-memory verification worker is not
restored; the customer should create a fresh QR after restart. The local 5-minute
expiry controls the bot's QR display and polling, and does not prove that the
remote payment gateway has revoked its QR.
