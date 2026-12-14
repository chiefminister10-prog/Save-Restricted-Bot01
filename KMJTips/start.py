# ─────────────────────────────────────────────
#   KMJ TIPS - Save Restricted Content Bot
#   Telegram  : @kmjtrick
#   Owner     : @ZB_EXPLOIT
#   Made By Kmj Tips
# ─────────────────────────────────────────────

import os
import asyncio
import pyrogram
from pyrogram import Client, filters, enums
from pyrogram.errors import FloodWait, UserIsBlocked, InputUserDeactivated, UserAlreadyParticipant, InviteHashExpired, UsernameNotOccupied
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message
from config import API_ID, API_HASH, ERROR_MESSAGE, LOGIN_SYSTEM, STRING_SESSION, CHANNEL_ID, WAITING_TIME
from database.db import db
from KMJTips.strings import HELP_TXT
from bot import KMJUser

class batch_temp(object):
    IS_BATCH = {}

# FIX: userbot ko ab pehli zaroorat par start kiya jata hai (lazy start).
# Pehle bot.py module-level par .start() call karta tha jo plugin loading ke
# waqt (running event loop ke andar) kabhi await nahi hota tha, isliye
# session wala userbot kabhi start hi nahi hota tha.
_userbot_lock = asyncio.Lock()

async def get_userbot():
    global KMJUser
    if KMJUser is None:
        return None
    async with _userbot_lock:
        if not KMJUser.is_initialized:
            await KMJUser.start()
    return KMJUser


async def downstatus(client, statusfile, message, chat):
    # FIX: file kabhi bani hi nahi to infinite loop me fans jaata tha (task leak).
    waits = 0
    while True:
        if os.path.exists(statusfile):
            break
        await asyncio.sleep(3)
        waits += 1
        if waits > 100:  # ~5 min, phir task khatam
            return

    checks = 0
    while os.path.exists(statusfile):
        with open(statusfile, "r") as downread:
            txt = downread.read()
        try:
            await client.edit_message_text(chat, message.id, f"**Downloaded:** **{txt}**")
            await asyncio.sleep(10)
        except:
            await asyncio.sleep(5)
        checks += 1
        if checks > 720:  # ~2 hour ki max limit, phir task khatam
            return


# upload status
async def upstatus(client, statusfile, message, chat):
    # FIX: yaha bhi infinite loop ki jagah max limit.
    waits = 0
    while True:
        if os.path.exists(statusfile):
            break
        await asyncio.sleep(3)
        waits += 1
        if waits > 100:
            return

    checks = 0
    while os.path.exists(statusfile):
        with open(statusfile, "r") as upread:
            txt = upread.read()
        try:
            await client.edit_message_text(chat, message.id, f"**Uploaded:** **{txt}**")
            await asyncio.sleep(10)
        except:
            await asyncio.sleep(5)
        checks += 1
        if checks > 720:
            return


# progress writer
def progress(current, total, message, type):
    with open(f'{message.id}{type}status.txt', "w") as fileup:
        fileup.write(f"{current * 100 / total:.1f}%")


# start command
@Client.on_message(filters.command(["start"]))
async def send_start(client: Client, message: Message):
    if not await db.is_user_exist(message.from_user.id):
        await db.add_user(message.from_user.id, message.from_user.first_name)
    buttons = [[
        InlineKeyboardButton("👑 Owner", url = "https://t.me/ZB_EXPLOIT")
    ],[
        InlineKeyboardButton('📢 Updates Channel', url='https://t.me/kmjtrick'),
        InlineKeyboardButton('💬 Support', url='https://t.me/kmjtrick')
    ]]
    reply_markup = InlineKeyboardMarkup(buttons)
    await client.send_message(
        chat_id=message.chat.id,
        text=f"<b>👋 Hi {message.from_user.mention}, I am KMJ Tips Save Restricted Bot ⚡</b>\n\n<b>I can send you restricted content by its post link.</b>\n\n<b>For downloading restricted content /login first.</b>\n\n<b>Know how to use bot by - /help</b>",
        reply_markup=reply_markup,
        reply_to_message_id=message.id
    )
    return


# help command
@Client.on_message(filters.command(["help"]))
async def send_help(client: Client, message: Message):
    await client.send_message(
        chat_id=message.chat.id,
        text=f"{HELP_TXT}"
    )

# cancel command
@Client.on_message(filters.command(["cancel"]))
async def send_cancel(client: Client, message: Message):
    batch_temp.IS_BATCH[message.from_user.id] = True
    await client.send_message(
        chat_id=message.chat.id,
        text="**Batch Successfully Cancelled.**"
    )

# invite link se join - dono modes me kaam karta hai (FIX)
async def join_with_invite(client: Client, message: Message):
    if LOGIN_SYSTEM == True:
        # login mode: user ke apne session se join hota hai
        user_data = await db.get_session(message.from_user.id)
        if not user_data:
            await client.send_message(message.chat.id, "**For Joining A Private Chat You Have To /login First.**", reply_to_message_id=message.id)
            return
        api_id = await db.get_api_id(message.from_user.id)
        api_hash = await db.get_api_hash(message.from_user.id)
        if api_id is None or api_hash is None:
            await client.send_message(message.chat.id, "**Please /logout And /login Again To Fix Your Session.**", reply_to_message_id=message.id)
            return
        acc = Client(":memory:", session_string=user_data, api_id=int(api_id), api_hash=api_hash)
        try:
            await acc.connect()
        except Exception:
            await client.send_message(message.chat.id, "**Your Login Session Expired. So /logout First Then Login Again By - /login**", reply_to_message_id=message.id)
            return
        try:
            await acc.join_chat(message.text)
            await client.send_message(message.chat.id, "Chat Joined", reply_to_message_id=message.id)
        except UserAlreadyParticipant:
            await client.send_message(message.chat.id, "Chat already Joined", reply_to_message_id=message.id)
        except InviteHashExpired:
            await client.send_message(message.chat.id, "Invalid Link", reply_to_message_id=message.id)
        except Exception as e:
            await client.send_message(message.chat.id, f"Error : {e}", reply_to_message_id=message.id)
        finally:
            try:
                await acc.disconnect()
            except:
                pass
    else:
        # session mode: STRING_SESSION wale account se join hota hai
        acc = await get_userbot()
        if acc is None:
            await client.send_message(message.chat.id, "String Session is not Set", reply_to_message_id=message.id)
            return
        try:
            await acc.join_chat(message.text)
            await client.send_message(message.chat.id, "Chat Joined", reply_to_message_id=message.id)
        except UserAlreadyParticipant:
            await client.send_message(message.chat.id, "Chat already Joined", reply_to_message_id=message.id)
        except InviteHashExpired:
            await client.send_message(message.chat.id, "Invalid Link", reply_to_message_id=message.id)
        except Exception as e:
            await client.send_message(message.chat.id, f"Error : {e}", reply_to_message_id=message.id)

@Client.on_message(filters.text & filters.private)
async def save(client: Client, message: Message):
    # Joining chat
    if "https://t.me/+" in message.text or "https://t.me/joinchat/" in message.text:
        # FIX: purane code me ye sirf LOGIN_SYSTEM == False me chalta tha,
        # aur login mode me invite link bhejne par int() parse crash hota tha.
        await join_with_invite(client, message)
        return

    if "https://t.me/" in message.text:
        if batch_temp.IS_BATCH.get(message.from_user.id) == False:
            return await message.reply_text("**One Task Is Already Processing. Wait For Complete It. If You Want To Cancel This Task Then Use - /cancel**")
        datas = message.text.split("/")
        temp = datas[-1].replace("?single","").split("-")
        try:
            fromID = int(temp[0].strip())
        except ValueError:
            # FIX: galat link par silently crash hone ki jagah clear message
            await message.reply_text("**Invalid Post Link. Please Send A Valid Telegram Post Link.**")
            return
        try:
            toID = int(temp[1].strip())
        except:
            toID = fromID

        if LOGIN_SYSTEM == True:
            user_data = await db.get_session(message.from_user.id)
            if user_data is None:
                await message.reply("**For Downloading Restricted Content You Have To /login First.**")
                return
            api_id = await db.get_api_id(message.from_user.id)
            api_hash = await db.get_api_hash(message.from_user.id)
            if api_id is None or api_hash is None:
                # FIX: int(None) TypeError aata tha
                await message.reply("**Your Login Data Is Incomplete. So /logout First Then Login Again By - /login**")
                return
            try:
                acc = Client("kmjtips saverestricted", session_string=user_data, api_hash=api_hash, api_id=int(api_id))
                await acc.connect()
            except:
                return await message.reply("**Your Login Session Expired. So /logout First Then Login Again By - /login**")
        else:
            acc = await get_userbot()
            if acc is None:
                await client.send_message(message.chat.id, f"**String Session is not Set**", reply_to_message_id=message.id)
                return

        batch_temp.IS_BATCH[message.from_user.id] = False
        try:
            for msgid in range(fromID, toID+1):
                if batch_temp.IS_BATCH.get(message.from_user.id): break

                # private
                if "https://t.me/c/" in message.text:
                    chatid = int("-100" + datas[4])
                    try:
                        await handle_private(client, acc, message, chatid, msgid)
                    except Exception as e:
                        if ERROR_MESSAGE == True:
                            await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id)

                # bot
                elif "https://t.me/b/" in message.text:
                    username = datas[4]
                    try:
                        await handle_private(client, acc, message, username, msgid)
                    except Exception as e:
                        if ERROR_MESSAGE == True:
                            await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id)

                # public
                else:
                    username = datas[3]

                    try:
                        msg = await client.get_messages(username, msgid)
                    except UsernameNotOccupied:
                        await client.send_message(message.chat.id, "The username is not occupied by anyone", reply_to_message_id=message.id)
                        # FIX: yaha seedha return karne par login mode me acc disconnect
                        # nahi hota tha (session leak). Ab break + finally me disconnect.
                        break
                    try:
                        await client.copy_message(message.chat.id, msg.chat.id, msg.id, reply_to_message_id=message.id)
                    except:
                        try:
                            await handle_private(client, acc, message, username, msgid)
                        except Exception as e:
                            if ERROR_MESSAGE == True:
                                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id)

                # wait time
                await asyncio.sleep(WAITING_TIME)
        finally:
            # FIX: acc hamesha disconnect hota hai, chahe beech me kuch bhi ho jaye
            if LOGIN_SYSTEM == True:
                try:
                    await acc.disconnect()
                except:
                    pass
            batch_temp.IS_BATCH[message.from_user.id] = True


# handle private
async def handle_private(client: Client, acc, message: Message, chatid: int, msgid: int):
    msg: Message = await acc.get_messages(chatid, msgid)
    if msg.empty: return
    msg_type = get_message_type(msg)
    if not msg_type: return
    if CHANNEL_ID:
        try:
            chat = int(CHANNEL_ID)
        except:
            # FIX: @username form ki channel id bhi ab kaam karti hai
            # (pehle silently user chat par upload ho jaata tha)
            chat = CHANNEL_ID
    else:
        chat = message.chat.id
    if batch_temp.IS_BATCH.get(message.from_user.id): return
    if "Text" == msg_type:
        try:
            await client.send_message(chat, msg.text, entities=msg.entities, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
            return
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
            return

    smsg = await client.send_message(message.chat.id, '**Downloading**', reply_to_message_id=message.id)
    asyncio.create_task(downstatus(client, f'{message.id}downstatus.txt', smsg, message.chat.id))
    try:
        file = await acc.download_media(msg, progress=progress, progress_args=[message,"down"])
        os.remove(f'{message.id}downstatus.txt')
    except Exception as e:
        # FIX: fail hone par status file delete, warna downstatus loop
        # hamesha ke liye background me chalta rehta hai
        if os.path.exists(f'{message.id}downstatus.txt'):
            os.remove(f'{message.id}downstatus.txt')
        if ERROR_MESSAGE == True:
            await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
        return await smsg.delete()
    if batch_temp.IS_BATCH.get(message.from_user.id):
        if os.path.exists(f'{message.id}downstatus.txt'):
            os.remove(f'{message.id}downstatus.txt')
        if os.path.exists(f'{message.id}upstatus.txt'):
            os.remove(f'{message.id}upstatus.txt')
        return
    asyncio.create_task(upstatus(client, f'{message.id}upstatus.txt', smsg, message.chat.id))

    if msg.caption:
        caption = msg.caption
    else:
        caption = None
    if batch_temp.IS_BATCH.get(message.from_user.id): return

    if "Document" == msg_type:
        try:
            ph_path = await acc.download_media(msg.document.thumbs[0].file_id)
        except:
            ph_path = None

        try:
            await client.send_document(chat, file, thumb=ph_path, caption=caption, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML, progress=progress, progress_args=[message,"up"])
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
        if ph_path != None: os.remove(ph_path)


    elif "Video" == msg_type:
        try:
            ph_path = await acc.download_media(msg.video.thumbs[0].file_id)
        except:
            ph_path = None

        try:
            await client.send_video(chat, file, duration=msg.video.duration, width=msg.video.width, height=msg.video.height, thumb=ph_path, caption=caption, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML, progress=progress, progress_args=[message,"up"])
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
        if ph_path != None: os.remove(ph_path)

    elif "Animation" == msg_type:
        try:
            await client.send_animation(chat, file, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)

    elif "Sticker" == msg_type:
        try:
            await client.send_sticker(chat, file, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)

    elif "Voice" == msg_type:
        try:
            await client.send_voice(chat, file, caption=caption, caption_entities=msg.caption_entities, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML, progress=progress, progress_args=[message,"up"])
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)

    elif "Audio" == msg_type:
        try:
            ph_path = await acc.download_media(msg.audio.thumbs[0].file_id)
        except:
            ph_path = None

        try:
            await client.send_audio(chat, file, thumb=ph_path, caption=caption, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML, progress=progress, progress_args=[message,"up"])
        except Exception as e:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)

        if ph_path != None: os.remove(ph_path)

    elif "Photo" == msg_type:
        try:
            await client.send_photo(chat, file, caption=caption, reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)
        except:
            if ERROR_MESSAGE == True:
                await client.send_message(message.chat.id, f"Error: {e}", reply_to_message_id=message.id, parse_mode=enums.ParseMode.HTML)

    # FIX: upload fail hone par bhi file aur status file clean ho jaati hai
    if os.path.exists(f'{message.id}upstatus.txt'):
        os.remove(f'{message.id}upstatus.txt')
        try:
            os.remove(file)
        except:
            pass
    else:
        try:
            os.remove(file)
        except:
            pass
    await client.delete_messages(message.chat.id,[smsg.id])


# get the type of message
def get_message_type(msg: pyrogram.types.messages_and_media.message.Message):
    try:
        msg.document.file_id
        return "Document"
    except:
        pass

    try:
        msg.video.file_id
        return "Video"
    except:
        pass

    try:
        msg.animation.file_id
        return "Animation"
    except:
        pass

    try:
        msg.sticker.file_id
        return "Sticker"
    except:
        pass

    try:
        msg.voice.file_id
        return "Voice"
    except:
        pass

    try:
        msg.audio.file_id
        return "Audio"
    except:
        pass

    try:
        msg.photo.file_id
        return "Photo"
    except:
        pass

    try:
        msg.text
        return "Text"
    except:
        pass


# KMJ TIPS | @kmjtrick | Owner @ZB_EXPLOIT | Made By Kmj Tips
