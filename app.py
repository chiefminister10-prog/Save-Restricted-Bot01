# ─────────────────────────────────────────────
#   KMJ TIPS - Save Restricted Content Bot
#   Telegram  : @kmjtrick
#   Owner     : @ZB_EXPLOIT
#   Made By Kmj Tips
# ─────────────────────────────────────────────

from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return '⚡ KMJ Tips Bot Is Alive!'


if __name__ == "__main__":
    app.run()

# KMJ TIPS | @kmjtrick | Owner @ZB_EXPLOIT | Made By Kmj Tips
