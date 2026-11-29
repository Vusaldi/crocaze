import json
import logging
import os
import random
import re
import time

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ChatType
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from words import WORDS

logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s", level=logging.INFO)
log = logging.getLogger("krokodil")

TOKEN = os.environ.get("BOT_TOKEN", "")
ROUND_SECONDS = 300  # bir raund üçün vaxt (5 dəqiqə)
SCORES_FILE = "scores.json"
# Bot sahibinin Telegram usernamesi (/start mesajında göstərilir)
OWNER = os.environ.get("OWNER_USERNAME", "")
# Kanal və qrup: @ad və ya tam link (https://t.me/...) yazmaq olar
CHANNEL = os.environ.get("CHANNEL_LINK", "")
GROUP = os.environ.get("GROUP_LINK", "")

# Qrup başına vəziyyət (yaddaşda)
GAMES = {}    # chat_id -> aktiv oyun
PENDING = {}  # chat_id -> aparıcı olmaq hüququ olan oyunçunun id-si
USED = {}     # chat_id -> artıq işlənmiş sözlər


# ---------------------------------------------------------------- köməkçilər
def norm(text: str) -> str:
    """Azərbaycan hərflərini sadələşdirərək müqayisə üçün normallaşdırır."""
    text = text.replace("İ", "i").replace("I", "ı").lower()
    text = text.translate(str.maketrans("əıöüçşğ", "eioucsg"))
    return re.sub(r"[^a-z0-9 ]", "", text).strip()


def contains_word(text: str, word: str) -> bool:
    return f" {norm(word)} " in f" {norm(text)} "


def load_scores() -> dict:
    try:
        with open(SCORES_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_scores(scores: dict) -> None:
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)


def add_point(chat_id: int, user) -> None:
    scores = load_scores()
    chat = scores.setdefault(str(chat_id), {})
    entry = chat.setdefault(str(user.id), {"name": user.full_name, "points": 0})
    entry["name"] = user.full_name
    entry["points"] += 1
    save_scores(scores)


def pick_word(chat_id: int) -> str:
    used = USED.setdefault(chat_id, set())
    pool = [w for w in WORDS if w not in used]
    if not pool:
        used.clear()
        pool = WORDS[:]
    word = random.choice(pool)
    used.add(word)
    return word


def game_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("👀 Sözə bax", callback_data="see")],
            [
                InlineKeyboardButton("🔄 Sözü dəyiş", callback_data="change"),
                InlineKeyboardButton("🚫 İmtina", callback_data="giveup"),
            ],
        ]
    )


def cancel_timer(context: ContextTypes.DEFAULT_TYPE, chat_id: int) -> None:
    for job in context.job_queue.get_jobs_by_name(f"timeout-{chat_id}"):
        job.schedule_removal()


def start_timer(context: ContextTypes.DEFAULT_TYPE, chat_id: int) -> None:
    cancel_timer(context, chat_id)
    context.job_queue.run_once(
        on_timeout, ROUND_SECONDS, chat_id=chat_id, name=f"timeout-{chat_id}"
    )


async def begin_round(context: ContextTypes.DEFAULT_TYPE, chat_id: int, leader) -> None:
    word = pick_word(chat_id)
    GAMES[chat_id] = {
        "leader_id": leader.id,
        "leader_name": leader.full_name,
        "word": word,
        "started": time.time(),
    }
    PENDING.pop(chat_id, None)
    start_timer(context, chat_id)
    await context.bot.send_message(
        chat_id,
        f"🐊 Yeni raund başladı!\n\n"
        f"🎤 Aparıcı: {leader.full_name}\n"
        f"Aparıcı sözü yazmadan izah edir, qalanlar tapmağa çalışır.\n"
        f"⏱ Vaxt: {ROUND_SECONDS // 60} dəqiqə",
        reply_markup=game_keyboard(),
    )



def tg_url(value: str) -> str:
    """@ad və ya t.me/ad şəklində yazılanı tam linkə çevirir."""
    value = value.strip()
    if value.startswith("http"):
        return value
    return "https://t.me/" + value.lstrip("@").replace("t.me/", "")


def start_keyboard():
    rows = []
    if OWNER:
        rows.append([InlineKeyboardButton("👤 Sahib", url=tg_url(OWNER))])
    buttons = []
    if CHANNEL:
        buttons.append(InlineKeyboardButton("📢 Kanal", url=tg_url(CHANNEL)))
    if GROUP:
        buttons.append(InlineKeyboardButton("💬 Qrup", url=tg_url(GROUP)))
    if buttons:
        rows.append(buttons)
    return InlineKeyboardMarkup(rows) if rows else None

# ---------------------------------------------------------------- əmrlər
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if user and user.username:
        name = f"@{user.username}"
    elif user:
        name = user.first_name  # usernamesi olmayanlar üçün adı göstərilir
    else:
        name = "dost"
    lines = [
        f"👋 Xoş gəldin, {name}!",
        "",
        "🐊 Mən Krokodil oyun botuyam. Məni qrupa əlavə et və /oyun yaz.",
        "",
        "📜 Qaydalar:",
        "• Aparıcı gizli sözü görür və onu yazmadan başa salır.",
        "• Qalanlar sözü çatda yazaraq tapmağa çalışır.",
        "• Sözü ilk tapan xal qazanır və növbəti aparıcı ola bilər.",
        "• Aparıcı sözün özünü yazarsa, raund bitir.",
        "",
        "Əmrlər: /oyun, /xal, /dayan, /qaydalar",
    ]
    info = []
    if OWNER:
        info.append(f"👤 Sahib: {OWNER}")
    if CHANNEL:
        info.append(f"📢 Kanal: {CHANNEL}")
    if GROUP:
        info.append(f"💬 Qrup: {GROUP}")
    if info:
        lines += [""] + info
    await update.message.reply_text(
        "\n".join(lines),
        reply_markup=start_keyboard(),
    )


async def cmd_rules(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await cmd_start(update, context)


async def cmd_game(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.effective_chat
    if chat.type == ChatType.PRIVATE:
        await update.message.reply_text("Bu oyun qrup üçündür. Məni qrupa əlavə et. 👥")
        return
    if chat.id in GAMES:
        await update.message.reply_text(
            f"Oyun artıq gedir. Aparıcı: {GAMES[chat.id]['leader_name']}"
        )
        return
    await begin_round(context, chat.id, update.effective_user)


async def cmd_stop(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    game = GAMES.get(chat_id)
    if not game:
        await update.message.reply_text("Hazırda aktiv oyun yoxdur.")
        return
    member = await context.bot.get_chat_member(chat_id, update.effective_user.id)
    is_admin = member.status in ("administrator", "creator")
    if update.effective_user.id != game["leader_id"] and not is_admin:
        await update.message.reply_text("Oyunu yalnız aparıcı və ya admin dayandıra bilər.")
        return
    GAMES.pop(chat_id, None)
    cancel_timer(context, chat_id)
    await update.message.reply_text(f"🛑 Oyun dayandırıldı. Söz: «{game['word']}» idi.")


async def cmd_scores(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_scores = load_scores().get(str(update.effective_chat.id), {})
    if not chat_scores:
        await update.message.reply_text("Hələ heç kim xal qazanmayıb. /oyun ilə başla! 🐊")
        return
    top = sorted(chat_scores.values(), key=lambda e: e["points"], reverse=True)[:10]
    medals = ["🥇", "🥈", "🥉"]
    lines = ["🏆 Reytinq:\n"]
    for i, e in enumerate(top):
        prefix = medals[i] if i < 3 else f"{i + 1}."
        lines.append(f"{prefix} {e['name']} — {e['points']} xal")
    await update.message.reply_text("\n".join(lines))


# ---------------------------------------------------------------- düymələr
async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    chat_id = query.message.chat_id
    user = query.from_user
    action = query.data

    if action == "lead":
        if PENDING.get(chat_id) != user.id:
            await query.answer("Bu düymə yalnız sözü tapan oyunçu üçündür.", show_alert=True)
            return
        if chat_id in GAMES:
            await query.answer("Oyun artıq başlayıb.", show_alert=True)
            return
        await query.answer()
        await query.edit_message_reply_markup(reply_markup=None)
        await begin_round(context, chat_id, user)
        return

    game = GAMES.get(chat_id)
    if not game:
        await query.answer("Bu raund artıq bitib.", show_alert=True)
        return
    if user.id != game["leader_id"]:
        await query.answer("Bu düymələr yalnız aparıcı üçündür! 🙅", show_alert=True)
        return

    if action == "see":
        await query.answer(f"Sənin sözün: {game['word']}", show_alert=True)
    elif action == "change":
        game["word"] = pick_word(chat_id)
        await query.answer(f"Yeni söz: {game['word']}", show_alert=True)
    elif action == "giveup":
        word = game["word"]
        GAMES.pop(chat_id, None)
        cancel_timer(context, chat_id)
        await query.answer()
        await context.bot.send_message(
            chat_id, f"😅 {game['leader_name']} imtina etdi. Söz «{word}» idi.\nYeni oyun üçün /oyun"
        )


# ---------------------------------------------------------------- mesajlar
async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg = update.effective_message
    if not msg or not msg.text:
        return
    chat_id = update.effective_chat.id
    game = GAMES.get(chat_id)
    user = update.effective_user
    if not game or not user:
        return

    if not contains_word(msg.text, game["word"]):
        return

    # Aparıcı sözü deyib — raund bitir
    if user.id == game["leader_id"]:
        GAMES.pop(chat_id, None)
        cancel_timer(context, chat_id)
        await msg.reply_text(
            f"🚨 {user.full_name} sözü özü yazdı! Raund ləğv edildi. Söz «{game['word']}» idi.\n"
            f"Yeni oyun üçün /oyun"
        )
        return

    # Düzgün tapıldı
    word = game["word"]
    leader_id = game["leader_id"]
    GAMES.pop(chat_id, None)
    cancel_timer(context, chat_id)
    PENDING[chat_id] = user.id
    add_point(chat_id, user)

    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🎤 Aparıcı olmaq istəyirəm", callback_data="lead")]]
    )
    await msg.reply_text(
        f"🎉 Əhsən, {user.full_name}! Düzgün cavab: «{word}»\n"
        f"+1 xal qazandın.\n\n"
        f"İndi növbəti aparıcı olmaq istəyirsən? Və ya hər kəs /oyun yaza bilər.",
        reply_markup=keyboard,
    )


async def on_timeout(context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = context.job.chat_id
    game = GAMES.pop(chat_id, None)
    if game:
        await context.bot.send_message(
            chat_id,
            f"⏰ Vaxt bitdi! Heç kim tapa bilmədi. Söz «{game['word']}» idi.\nYeni oyun üçün /oyun",
        )


# ---------------------------------------------------------------- başlatma
def main() -> None:
    if not TOKEN:
        raise SystemExit("BOT_TOKEN mühit dəyişəni təyin edilməyib. README.md-ə bax.")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("qaydalar", cmd_rules))
    app.add_handler(CommandHandler("oyun", cmd_game))
    app.add_handler(CommandHandler("dayan", cmd_stop))
    app.add_handler(CommandHandler("xal", cmd_scores))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND & filters.ChatType.GROUPS, on_message)
    )
    log.info("Krokodil botu işə düşdü")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
