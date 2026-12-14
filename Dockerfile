# ─────────────────────────────────────────────
#   KMJ TIPS - Save Restricted Content Bot
#   Telegram  : @kmjtrick
#   Owner     : @ZB_EXPLOIT
#   Made By Kmj Tips
# ─────────────────────────────────────────────

FROM python:3.10.8-slim-buster
WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip3 install -r requirements.txt

COPY . .

CMD gunicorn app:app & python3 bot.py

# KMJ TIPS | @kmjtrick | Owner @ZB_EXPLOIT | Made By Kmj Tips
