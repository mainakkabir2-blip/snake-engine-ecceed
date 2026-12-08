# ═══════════════════════════════════════════════════════════════════
#  config.py — SNAKE ENGINE BOT (Python)
# ═══════════════════════════════════════════════════════════════════

import os
from urllib.parse import quote


def _env(name: str, default: str = "") -> str:
    """Read a setting from the environment (Render -> Environment), else use default."""
    value = os.environ.get(name)
    return value if value not in (None, "") else default


def _env_id_list(name: str, default: str) -> list:
    raw = _env(name, default)
    return [int(part.strip()) for part in raw.split(",") if part.strip().lstrip("-").isdigit()]


BOT_TOKEN      = _env("BOT_TOKEN")                                  # REQUIRED — Render -> Environment
ADMIN_ID       = int(_env("ADMIN_ID", "0"))                         # Primary admin (auto-backups, alerts)
ADMIN_IDS      = _env_id_list("ADMIN_IDS", _env("ADMIN_ID", "0"))   # Every admin (comma separated)
ADMIN_USERNAME    = _env("ADMIN_USERNAME", "snakeengine")   # shown as @handle in support messages
ADMIN_PIN         = _env("ADMIN_PIN", "change-this-pin")            # Web panel PIN
PANEL_PIN         = _env("PANEL_PIN", ADMIN_PIN)                    # phpweb.php PIN

# ── Bot & Admin Panel Branding ─────────────────────────────────────
BOT_NAME           = _env("BOT_NAME", "Snake Engine")        # Bot display name (bot messages + admin panel)
ADMIN_PANEL_NAME   = _env("ADMIN_PANEL_NAME", "Admin Console")  # Admin panel subtitle / tagline
# Built-in brand mark (crowned snake crest on transparent) — override with PANEL_LOGO_URL.
_LOGO_DATA_URI = (
    "data:image/png;base64,"
    "iVBORw0KGgoAAAANSUhEUgAAAQAAAAEACAMAAABrrFhUAAACQFBMVEUeYBwhaSEfjx1i1R8gmB4gIR+Z2lzX7qdg"
    "qiUedBwblRqn1Z5joVzI9mIiiyGZqprh5dxEVS1aaFuj4x8xTEklPEKHnWNzzlMvViMzzDN7fYBQrlD///92/wAA"
    "qlUA/2p7mIYiHh88oUFjY2O8u8G91sP//wB+y4KCqjbAvsEAVVV/AABAPz1I2kiAfn7Av78AAAADAg0Ntgj6+/gJ"
    "RTcMqA0MFhIKmxALOTGm+RANJxEltiQVwhAnqCYsxgojtxkQNxKW9Q9R1goSRxYMKCdy5QsWVhgXZxkmmCYXdhkU"
    "iBew/CoA/wAjqBwmiCUAfgDo6OgRR0InJyeH6ww0NzTW19W1trVWV1ZHR0fIyMgmxCV2d3YjlxyJiImWl5cdtiJo"
    "aGhHyw1m2w0EVQSnp6ckeCMYpyIaliIlpyQjiBzr9tWT9isPGyMvly/Q6s40fDRTtU8biSIlmCUWZSILUyklmiY6"
    "vTqt2aoVOBU50QZU/1QkdxwmmCc5/zkAqgAnaSaO6CswSCYlhyQYeSInZhsmhycmlSZ1xHAqaCsmpSYrRxtNtS59"
    "/32NyYup6DMZSRgnhiclhiSQ1TEEOwQaVxoqqiooOBqV1JMOFw8ZWBkdZRwcxCFKZidMdylNqUpwlzFsu2y24rPC"
    "/jAhlx5miC9t2Cpw5ikMBQ4SFxEVRRYsVxtLiCmy+E0UJxMhKxop1CmLuDba8tUXOhYldyUjdiRNljFKpi+Qxzaz"
    "6EnG5bkadhsceBwclRkneyYkeiMkiSSTVE0VAAAAwHRSTlMhWaP/0BP///+aG////13/////////////Bf8EAQID"
    "Av///wL//wH///8DAv8H//8A//7///3//v////z++/78//////////78/v7/Afr+Av/////////////+//z///z/"
    "//8E//78/tL/////Bv8J//7Q//+wBP8u/wP/kAQD////rv7/jnH/CrD//wL//01Obf8HUQb//yprb/7/////////"
    "zP///yURLv///yv/Bv//SXCU//////91i9Etrc5FAuE+AAAtnElEQVR42u19h38Tx9a25AY2PSHl5vb73nvf8rXx"
    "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"
)
ADMIN_PANEL_LOGO_URL = _env("PANEL_LOGO_URL", _LOGO_DATA_URI)  # Admin panel logo

# ── Intro / Welcome ────────────────────────────────────────────────
# Intro video and welcome message are now set dynamically via admin
# commands (/setvideo, /setwelcome) and stored in data/intro_video.json
# and data/intro_welcome.json. No hardcoded tutorial link needed.

# ── Telegram Channel for Bot Data Backup (set channel_id or leave empty to use admin) ──
BACKUP_CHANNEL_ID      = None        # Private channel ID for bot data backup (e.g., -100123456789)
BACKUP_INTERVAL_SECONDS = 3600    # Send backup zip every 300 seconds (5 minutes)
BOT_STATUS_ENABLED    = True        # Bot ON/OFF status

ADMIN_PORT     = int(_env("PORT", "3000"))   # Render sets PORT itself; 3000 locally

# ── PayTM Payment API ──────────────────────────────────────────────
# ── PayTM auto-deposit API: paytm.anujbots.xyz ──────────────────────
#   /qr.php      -> {"success": true, "order_id": "ORD_..", "qr_url": "https://..png"}
#   /verify.php  -> {"status": "TXN_SUCCESS", "amount": "1.00", "paytm_reference": ".."}
# verify.php needs your PayTM merchant KEY, so it is read from the environment
# only. Never put it in GitHub - it can be used against your merchant account.
API_MID             = _env("API_MID")             # PayTM merchant id
UPI_ID              = _env("UPI_ID")              # the UPI id that receives money
PAYTM_MERCHANT_KEY  = _env("PAYTM_MERCHANT_KEY")  # PayTM secret key (needed to verify)
PAYTM_API_BASE      = _env("PAYTM_API_BASE", "https://paytm.anujbots.xyz").rstrip("/")
PAYTM_MERCHANT_NAME = _env("PAYTM_MERCHANT_NAME", BOT_NAME)

QR_API_URL     = _env("QR_API_URL",
                      f"{PAYTM_API_BASE}/qr.php?upi={quote(UPI_ID)}&name={quote(PAYTM_MERCHANT_NAME)}"
                      if UPI_ID else "")
VERIFY_API_URL = _env("VERIFY_API_URL",
                      f"{PAYTM_API_BASE}/verify.php?merchantid={quote(API_MID)}&merchantkey={quote(PAYTM_MERCHANT_KEY)}"
                      if API_MID and PAYTM_MERCHANT_KEY else "")

# Automatic PayTM payment worker settings (India)
PAYMENT_QR_EXPIRY_SECONDS = max(60, int(_env("PAYMENT_QR_EXPIRY_SECONDS", "300")))
PAYMENT_CHECK_INTERVAL_SECONDS = max(1, int(_env("PAYMENT_CHECK_INTERVAL_SECONDS", "2")))
PAYMENT_HTTP_TIMEOUT_SECONDS = max(2.0, float(_env("PAYMENT_HTTP_TIMEOUT_SECONDS", "8")))
PAYMENT_MAX_AMOUNT = float(_env("PAYMENT_MAX_AMOUNT", "100000"))

# ── Auto-Promo Threshold ───────────────────────────────────────────
PROMO_THRESHOLD = 5000   # ₹ total spend to trigger promo request

# ── Day plans (internal_id -> display label) ──────────────────────
DAY_PLANS = {"1": "1", "3": "3", "7": "7", "15": "15", "30": "30"}

# ── Games ──────────────────────────────────────────────────────────
# NOTE: FREE FIRE removed. 8 BALL POOL is included but hidden by default
# (see POOL_8BALL_ENABLED below). Enable it from the admin panel Settings page.
GAMES = ["CARROM", "8 BALL POOL"]

# ── 8 Ball Pool Toggle ─────────────────────────────────────────────
# When False, the 8 BALL POOL game button is hidden from the bot keyboard
# and users cannot purchase 8 BALL POOL keys.  Set to True (or toggle from
# the admin panel → Settings) to show/enable it.
POOL_8BALL_ENABLED = False

# ── Purchase mode (single mode only) ──────────────────────────────
MODES = ["Normal"]

# ── Default Pricing (INDIA / INR)  {plan: {days: {game: price}}} ─────────
# These prices are in INR (₹). Used by India users.
DEFAULT_PRICES = {
    "Normal": {
        "bronze":  {"1":{"CARROM":100,"8 BALL POOL":0,},"3":{"CARROM":200,"8 BALL POOL":0,},"7":{"CARROM":320,"8 BALL POOL":0,},"15":{"CARROM":600,"8 BALL POOL":0,},"30":{"CARROM":800,"8 BALL POOL":0,}},
        "silver":  {"1":{"CARROM": 95,"8 BALL POOL":0,},"3":{"CARROM":190,"8 BALL POOL":0,},"7":{"CARROM":300,"8 BALL POOL":0,},"15":{"CARROM":570,"8 BALL POOL":0,},"30":{"CARROM":760,"8 BALL POOL":0,}},
        "gold":    {"1":{"CARROM": 90,"8 BALL POOL":0,},"3":{"CARROM":180,"8 BALL POOL":0,},"7":{"CARROM":280,"8 BALL POOL":0,},"15":{"CARROM":540,"8 BALL POOL":0,},"30":{"CARROM":720,"8 BALL POOL":0,}},
        "diamond": {"1":{"CARROM": 85,"8 BALL POOL":0,},"3":{"CARROM":170,"8 BALL POOL":0,},"7":{"CARROM":260,"8 BALL POOL":0,},"15":{"CARROM":510,"8 BALL POOL":0,},"30":{"CARROM":680,"8 BALL POOL":0,}},
        "vip":     {"1":{"CARROM": 75,"8 BALL POOL":0,},"3":{"CARROM":150,"8 BALL POOL":0,},"7":{"CARROM":230,"8 BALL POOL":0,},"15":{"CARROM":450,"8 BALL POOL":0,},"30":{"CARROM":600,"8 BALL POOL":0,}},
    },
}

# ── Default Pricing (BANGLADESH / BDT)  {plan: {days: {game: price}}} ──────
# Separate, independent price table in BDT (৳). Admin can edit from panel.
# These are display-only defaults; saved to prices_bd.json at runtime.
DEFAULT_PRICES_BD = {
    "Normal": {
        "bronze":  {"1":{"CARROM":30,"8 BALL POOL":0,},"3":{"CARROM":60,"8 BALL POOL":0,},"7":{"CARROM":100,"8 BALL POOL":0,},"15":{"CARROM":180,"8 BALL POOL":0,},"30":{"CARROM":250,"8 BALL POOL":0,}},
        "silver":  {"1":{"CARROM":28,"8 BALL POOL":0,},"3":{"CARROM":55,"8 BALL POOL":0,},"7":{"CARROM":90,"8 BALL POOL":0,},"15":{"CARROM":160,"8 BALL POOL":0,},"30":{"CARROM":230,"8 BALL POOL":0,}},
        "gold":    {"1":{"CARROM":26,"8 BALL POOL":0,},"3":{"CARROM":50,"8 BALL POOL":0,},"7":{"CARROM":85,"8 BALL POOL":0,},"15":{"CARROM":150,"8 BALL POOL":0,},"30":{"CARROM":210,"8 BALL POOL":0,}},
        "diamond": {"1":{"CARROM":24,"8 BALL POOL":0,},"3":{"CARROM":45,"8 BALL POOL":0,},"7":{"CARROM":75,"8 BALL POOL":0,},"15":{"CARROM":135,"8 BALL POOL":0,},"30":{"CARROM":190,"8 BALL POOL":0,}},
        "vip":     {"1":{"CARROM":20,"8 BALL POOL":0,},"3":{"CARROM":40,"8 BALL POOL":0,},"7":{"CARROM":65,"8 BALL POOL":0,},"15":{"CARROM":120,"8 BALL POOL":0,},"30":{"CARROM":170,"8 BALL POOL":0,}},
    },
}

# ═══════════════════════════════════════════════════════════════════
#  COUNTRY CONFIGURATION — Multi-country support (India + Bangladesh)
# ═══════════════════════════════════════════════════════════════════
# Each country has its own currency symbol, payment method, and price file.
# Users pick their country on first /start; it's stored in their user record.
DEFAULT_COUNTRY = "IN"   # fallback if somehow unset

COUNTRIES = {
    "IN": {
        "code":        "IN",
        "name":        "India",
        "flag":        "🇮🇳",
        "currency":    "INR",
        "symbol":      "₹",
        "payment":     "UPI (PayTM Auto)",
        "prices_file": "prices.json",          # uses DEFAULT_PRICES
        "prices_key":  "IN",
    },
    "BD": {
        "code":        "BD",
        "name":        "Bangladesh",
        "flag":        "🇧🇩",
        "currency":    "BDT",
        "symbol":      "৳",
        "payment":     "bKash / Nagad (Manual)",
        "prices_file": "prices_bd.json",        # uses DEFAULT_PRICES_BD
        "prices_key":  "BD",
    },
}

# ── Bangladesh Manual Payment Numbers ───────────────────────────────────────
# Shown to BD users when they tap Add Funds. They send a screenshot after paying.
BKASH_NUMBER   = "01530071470"   # bKash number
NAGAD_NUMBER   = "01530071470"   # Nagad number
BKASH_TYPE     = "Personal"      # Personal / Merchant
NAGAD_TYPE     = "Personal"      # Personal / Merchant

# ── Live Currency Rates (admin-panel editable) ────────────────────────────────
# These are the DEFAULT rates. The admin panel can override them at runtime
# by writing to data/settings.json under the "rates" key.  The bot re-reads
# that file on every call to get_rates() so changes take effect immediately.
#   1 BDT ≈ ₹0.77 INR  (RATE_BDT_TO_INR)
#   1 INR ≈ ৳1.29 BDT  (RATE_INR_TO_BDT)
# When admin manually credits a BD user, they enter BDT and it's converted
# using ADMIN_BDT_TO_INR_RATE (how many BDT = ₹1, i.e. ~1.30).
RATE_INR_TO_BDT       = 1.29
RATE_BDT_TO_INR       = 0.77
ADMIN_BDT_TO_INR_RATE = 1.30   # BDT per ₹1, used when admin credits BD users

DEFAULT_UI_CONFIG = {"display_days": {"1": "1", "3": "3", "7": "7", "15": "15", "30": "30"}}

# ── BD Screenshot Approval: admin message keyboard callback prefix ──────────
# When a BD user sends a payment screenshot, the bot forwards it to the admin
# with inline Accept/Reject buttons. These prefixes are matched in bot.py.
BD_SS_ACCEPT  = "bdss_accept_"    # + record_id
BD_SS_REJECT  = "bdss_reject_"    # + record_id

# ── Default Button Colors (main keyboard buttons) ──────────────────
# style values: "primary" (blue), "success" (green), "danger" (red), "defeat" (grey)
DEFAULT_BUTTON_COLORS = {
    "buy_1":  "primary",   # Buy 1 Day
    "buy_3":  "primary",   # Buy 3 Day
    "buy_7":  "success",   # Buy 7 Day
    "buy_15": "success",   # Buy 15 Day
    "buy_30": "danger",    # Buy 30 Day
    "add_funds":     "primary",  # Add Funds
    "balance":       "primary",  # Balance
    "get_files":      "danger",   # Get Files
    "stock":         "danger",   # Stock
    "my_purchases":  "danger",   # My Purchases
    "support":       "success",  # Support
}

# ── Default Button Emoji IDs (custom premium emoji per keyboard button) ──
# Each value is a Telegram custom emoji ID string.
# Set to "" (empty) to show no custom emoji on that button.
# Admin panel → Button Colors page lets you change these at runtime.
DEFAULT_BUTTON_EMOJIS = {
    "buy_1":         "6010270937876797046",   # key
    "buy_3":         "6010270937876797046",   # key
    "buy_7":         "6010270937876797046",   # key
    "buy_15":        "6010270937876797046",   # key
    "buy_30":        "6010270937876797046",   # key
    "add_funds":     "6179183793945974209",   # add / plus
    "balance":       "6010592910100141348",   # balance / wallet
    "get_files":      "6154221701719660181",   # file / folder
    "my_purchases":  "6010486661199172320",   # history / chart
    "support":       "6154631793787015439",   # megaphone / support
    "stock":         "5193119316362404475",   # stock / box
}

# ═══════════════════════════════════════════════════════════════════
#  PREMIUM EMOJIS — Telegram custom emoji IDs (used by bot.py)
# ═══════════════════════════════════════════════════════════════════
PREMIUM_EMOJIS = {
    "crown": "6010403703905850569", "star": "6010545532315899289",
    "fire": "6010104739822310292", "check": "6267225207560214192",
    "cross": "5210952531676504517", "gift": "6154314868150243661",
    "tada": "6240085923397114865", "megaphone": "6154631793787015439",
    "point_right": "6010132648519799470", "point_left": "6010132648519799470",
    "chart": "6010486661199172320", "gear": "6010365092149858918",
    "eyes": "5210956306952758910", "forbidden": "5260293700088511294",
    "clock": "6267229004311303657", "medal": "6154668507167461992",
    "diamond": "6152311210072085345", "rocket": "6010104739822310292",
    "alert": "6010395333014592220", "pin": "6154635564768300782",
    "thumbsup": "5337080053119336309", "balance": "6010592910100141348",
    "wallet": "6010254256223819273", "vip": "6154611916678369390",
    "bronze": "6265004494719816749", "silver": "5447203607294265305",
    "gold": "5453902265922376865", "carrom": "6154306875216106278",
    "pool": "6154680857434911101", "freefire": "6154244782873907170",
    "key": "6010270937876797046", "menu": "6010165951696213151",
    "back": "6010132648519799470", "confirm": "6267225207560214192",
    "cancel": "5210952531676504517", "add": "6010272028798489865",
    "search": "5231012545799666522", "refresh": "5375338737028841420",
    "settings": "6010365092149858918", "user": "6010482465016123577",
    "support": "6154631793787015439", "stock": "5193119316362404475",
    "purchase": "6154668949549092628", "history": "6010486661199172320",
    "cart": "6154203907670151815", "game": "6154202232632906098",
    "carrom_game": "6312244221533232166",
    "pool_game": "6273610402295192079",
    "freefire_game": "6221756527691173256",
    "warning": "6010395333014592220", "info": "6010395333014592220",
    "lock": "5260293700088511294", "online": "6267225207560214192",
    "offline": "5210952531676504517", "video": "6010545532315899289",
    "link": "6010132648519799470", "folder": "6154221701719660181",
    "upi": "6010254256223819273", "calendar": "6267229004311303657",
    "lightbulb": "6010545532315899289", "question": "6010395333014592220",
    "point_down": "6010132648519799470",
    "kuro": "6298302482812511500",
}

# Default fallback emoji ID (used when a key is not found in PREMIUM_EMOJIS)
DEFAULT_EMOJI_ID = "6010545532315899289"

# ── Default Button Normal (Unicode) Emojis ─────────────────────────
# A normal Unicode emoji shown BEFORE the button label text when enabled.
# Leave empty ("") to show no normal emoji on that button by default.
# Admin panel → Normal Emojis page lets you change these at runtime.
DEFAULT_BUTTON_NORMAL_EMOJIS = {
    "buy_1":         "",
    "buy_3":         "",
    "buy_7":         "",
    "buy_15":        "",
    "buy_30":        "",
    "add_funds":     "➕",
    "balance":       "💰",
    "get_files":     "📁",
    "stock":         "📦",
    "my_purchases":  "📜",
    "support":       "🎧",
}

# ── Default Button Normal Emoji Enable/Disable ─────────────────────
# When True, the normal emoji for that button is shown. When False it is hidden.
DEFAULT_BUTTON_NORMAL_EMOJI_ENABLED = {
    "buy_1":         False,
    "buy_3":         False,
    "buy_7":         False,
    "buy_15":        False,
    "buy_30":        False,
    "add_funds":     False,
    "balance":       False,
    "get_files":     False,
    "stock":         False,
    "my_purchases":  False,
    "support":       False,
}


