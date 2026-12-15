# ─────────────────────────────────────────────
#   DESHRAJ - Save Restricted Content Bot
#   Telegram  : @Deshraj_0fficial
#   Owner     : @Deshraj_0fficial
#   Made By D E S H R A J
# ─────────────────────────────────────────────

from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN, STRING_SESSION, LOGIN_SYSTEM

# NOTE: userbot ko yaha start nahi kiya jata - wo KMJTips/start.py me
# get_userbot() se pehli request par lazily start hota hai. Module-level
# start() plugin loading ke waqt running loop ke andar kabhi await nahi
# hota tha, jisse session mode me downloads fail hote the.
if STRING_SESSION is not None and LOGIN_SYSTEM == False:
    DESHRAJUser = Client("DESHRAJ", api_id=API_ID, api_hash=API_HASH, session_string=STRING_SESSION)
else:
    DESHRAJUser = None

class Bot(Client):

    def __init__(self):
        super().__init__(
            "Deshraj bot",
            api_id=API_ID,
            api_hash=API_HASH,
            bot_token=BOT_TOKEN,
            plugins=dict(root="DESHRAJ"),
            workers=20,
            sleep_threshold=120
        )

    async def start(self):
        await super().start()
        print('⚡ Deshraj Your Bot Started - Powered By @Deshraj_0fficial')

    async def stop(self, *args):
        await super().stop()
        print('Deshraj Your Bot Stopped')

if __name__ == "__main__":
    bot = Bot()
    bot.run()

# DESHRAJ | @Deshraj_0fficial | Owner @Deshraj_0fficial | Made By Deshraj
