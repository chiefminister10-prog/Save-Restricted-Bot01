# ─────────────────────────────────────────────
#   KMJ TIPS - Save Restricted Content Bot
#   Telegram  : @kmjtrick
#   Owner     : @ZB_EXPLOIT
#   Made By Kmj Tips
# ─────────────────────────────────────────────

from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN, STRING_SESSION, LOGIN_SYSTEM

# NOTE: userbot ko yaha start nahi kiya jata - wo KMJTips/start.py me
# get_userbot() se pehli request par lazily start hota hai. Module-level
# start() plugin loading ke waqt running loop ke andar kabhi await nahi
# hota tha, jisse session mode me downloads fail hote the.
if STRING_SESSION is not None and LOGIN_SYSTEM == False:
    KMJUser = Client("KMJTips", api_id=API_ID, api_hash=API_HASH, session_string=STRING_SESSION)
else:
    KMJUser = None

class Bot(Client):

    def __init__(self):
        super().__init__(
            "kmjtips bot",
            api_id=API_ID,
            api_hash=API_HASH,
            bot_token=BOT_TOKEN,
            plugins=dict(root="KMJTips"),
            workers=150,
            sleep_threshold=5
        )

    async def start(self):
        await super().start()
        print('⚡ KMJ Tips Bot Started - Powered By @kmjtrick')

    async def stop(self, *args):
        await super().stop()
        print('KMJ Tips Bot Stopped')

if __name__ == "__main__":
    bot = Bot()
    bot.run()

# KMJ TIPS | @kmjtrick | Owner @ZB_EXPLOIT | Made By Kmj Tips
