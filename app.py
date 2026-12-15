# ─────────────────────────────────────────────
#   D E S H R A J - Save Restricted Content Bot
#   Telegram  : @Deshraj_0fficial
#   Owner     : @Deshraj_0fficial
#   Made By D E S H R A J
# ─────────────────────────────────────────────

from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return '⚡ DESHRAJ Your Bot Is Alive!'


if __name__ == "__main__":
    app.run()

# D E S H R A J | @Deshraj_0fficial | Owner @Deshraj_0fficial | Made By DESHRAJ 
