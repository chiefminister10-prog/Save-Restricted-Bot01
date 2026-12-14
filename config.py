# ─────────────────────────────────────────────
#   KMJ TIPS - Save Restricted Content Bot
#   Telegram  : @kmjtrick
#   Owner     : @ZB_EXPLOIT
#   Made By Kmj Tips
# ─────────────────────────────────────────────

import os

def _env_bool(name, default=True):
    """Safely read a boolean env var.
    FIX: bool("False") was True in the old code, so LOGIN_SYSTEM=False
    or ERROR_MESSAGE=False could never actually be turned off."""
    val = os.environ.get(name)
    if val is None or str(val).strip() == "":
        return bool(default)
    return str(val).strip().lower() in ("1", "true", "yes", "on")

# Login feature, if you want then True , if you don't want then False
LOGIN_SYSTEM = _env_bool('LOGIN_SYSTEM', True) # True or False

if LOGIN_SYSTEM == False:
    # if login system is False then fill your tg account session below
    STRING_SESSION = os.environ.get("STRING_SESSION", "").strip() or None
else:
    STRING_SESSION = None

# Bot token @Botfather
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

# Your API ID from my.telegram.org
try:
    API_ID = int(os.environ.get("API_ID", "0"))
except ValueError:
    raise SystemExit("FATAL: API_ID environment variable must be a number (from my.telegram.org)")

# Your API Hash from my.telegram.org
API_HASH = os.environ.get("API_HASH", "")

# Your Owner / Admin Id For Broadcast (apni Telegram numeric id yaha do)
try:
    ADMINS = int(os.environ.get("ADMINS", "0"))
except ValueError:
    raise SystemExit("FATAL: ADMINS environment variable must be your Telegram numeric user id")

# Your Channel Id In Which Bot Upload Downloaded Video/File/Message etc.
# And Make Your Bot Admin In this channel with full rights.
# if you don't want to upload in channel then leave it blank don't fill anything.
CHANNEL_ID = os.environ.get("CHANNEL_ID", "")

# Your Mongodb Database Url
# Warning - Give Db uri in deploy server environment variable, don't give in repo.
DB_URI = os.environ.get("DB_URI", "") # Warning - Give Db uri in deploy server environment variable, don't give in repo.
DB_NAME = os.environ.get("DB_NAME", "kmjtipsbot")

# Increase time as much as possible to avoid floodwait, spamming and tg account ban issues.
WAITING_TIME = int(os.environ.get("WAITING_TIME", "10")) # time in seconds

# If You Want Error Message In Your Personal Message Then Turn It True Else If You Don't Want Then Flase
ERROR_MESSAGE = _env_bool('ERROR_MESSAGE', True)
