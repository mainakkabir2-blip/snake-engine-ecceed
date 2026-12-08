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
ADMIN_USERNAME    = _env("ADMIN_USERNAME", "snake_engine")   # shown as @handle in support messages
ADMIN_PIN         = _env("ADMIN_PIN", "change-this-pin")            # Web panel PIN
PANEL_PIN         = _env("PANEL_PIN", ADMIN_PIN)                    # phpweb.php PIN

# ── Bot & Admin Panel Branding ─────────────────────────────────────
BOT_NAME           = _env("BOT_NAME", "Snake Engine")        # Bot display name (bot messages + admin panel)
ADMIN_PANEL_NAME   = _env("ADMIN_PANEL_NAME", "Admin Console")  # Admin panel subtitle / tagline
# Built-in brand mark (crowned green snake emblem on transparent) — override with PANEL_LOGO_URL.
_LOGO_DATA_URI = (
    "data:image/png;base64,"
    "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"
    "8OM+AAAAAElFTkSuQmCC"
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


