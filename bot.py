import datetime as dt
import random
from zoneinfo import ZoneInfo
from loguru import logger

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    ConversationHandler,
    MessageHandler,
    filters,
)

import config
from db_helper import pg_helper
from settings import Settings

TZ = ZoneInfo(config.TZ_NAME)

WAITING_DATE, WAITING_PERSON, WAITING_DESCRIPTION = range(3)


def is_a_date(date_str):
    try:
        dt.datetime.strptime(date_str, config.DATE_FORMAT)
        return True
    except ValueError:
        return False


def format_entries(entries):
    return "\n".join(
        f"{e['date']:%d.%m.%Y} {e['name']}: {e['description']}"
        for e in entries
    )


def milestone_message(entry, days_left):
    return (
        f"🔔 {config.MILESTONE_TEXTS[days_left]} ({entry['date']:%d.%m.%Y}): "
        f"{entry['name']}: {entry['description']}"
    )


def recipient_chat_ids(name):
    if name == "all":
        return list(config.CHAT_IDS.values())
    chat_id = config.CHAT_IDS.get(name)
    return [chat_id] if chat_id else []


def today_berlin():
    return dt.datetime.now(TZ).date()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(update.effective_chat.id)
    await update.message.reply_text(config.START_REPLY)


async def show_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(config.HELP_TEXT)


async def add_reminder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info(update.effective_chat.id)
    await update.message.reply_text(config.DATE_TEXT)
    return WAITING_DATE


async def request_date(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text.lower() == "fuck off":
        await update.message.reply_text(config.OK_BYE_TEXT)
        return ConversationHandler.END

    if not is_a_date(text):
        await update.message.reply_text(config.FALSCHER_DATUM_TEXT)
        return WAITING_DATE

    context.user_data["date"] = dt.datetime.strptime(text, config.DATE_FORMAT).date()
    await update.message.reply_text(config.PERSON_TEXT)
    return WAITING_PERSON


async def request_person(update: Update, context: ContextTypes.DEFAULT_TYPE):
    an_wen = update.message.text.strip().lower()

    if an_wen == "fuck off":
        await update.message.reply_text(config.OK_BYE_TEXT)
        return ConversationHandler.END

    if an_wen not in config.POSSIBLE_WER:
        await update.message.reply_text(f"Wer ist dieser {an_wen}??\n" + config.FALSCHER_AN_WEN_TEXT)
        return WAITING_PERSON

    context.user_data["person"] = an_wen
    await update.message.reply_text(config.DESCRIPTION_TEXT)
    return WAITING_DESCRIPTION


async def request_description(update: Update, context: ContextTypes.DEFAULT_TYPE):
    description = update.message.text.strip()

    if description.lower() == "fuck off":
        await update.message.reply_text(config.OK_BYE_TEXT)
        return ConversationHandler.END

    pg_helper.insert_entities(
        context.user_data["date"],
        context.user_data["person"],
        description,
    )
    context.user_data.clear()
    await update.message.reply_text(config.SAVED_REPLY)
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(config.OK_BYE_TEXT)
    return ConversationHandler.END


async def handle_unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = random.choice(config.UNBEKANNT)
    logger.info(f"unknown message from {update.effective_chat.id}: {update.message.text!r}")
    await update.message.reply_text(reply)


async def get_all_reminders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reminders = pg_helper.get_all_reminders(dt.date.today())
    if not reminders:
        await update.message.reply_text(config.NO_REMINDERS_REPLY)
        return
    for i in range(0, len(reminders), 20):
        await update.message.reply_text(format_entries(reminders[i : i + 20]))


async def check_reminders(context: ContextTypes.DEFAULT_TYPE):
    today = today_berlin()
    end = today + dt.timedelta(days=7)

    entries = pg_helper.get_entries_between(today, end)
    for entry in entries:
        days_left = (entry["date"] - today).days
        if days_left not in config.MILESTONE_TEXTS:
            continue
        text = milestone_message(entry, days_left)
        for chat_id in recipient_chat_ids(entry["name"]):
            await context.bot.send_message(chat_id=chat_id, text=text)
            logger.info(f"milestone {days_left}d reminder sent to {chat_id}: {text}")


if __name__ == "__main__":
    pg_helper.initialize()

    app = Application.builder().token(Settings.bot_token).build()

    add_reminder_handler = ConversationHandler(
        entry_points=[CommandHandler("add_reminder", add_reminder)],
        states={
            WAITING_DATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, request_date)],
            WAITING_PERSON: [MessageHandler(filters.TEXT & ~filters.COMMAND, request_person)],
            WAITING_DESCRIPTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, request_description)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(add_reminder_handler)
    app.add_handler(CommandHandler("get_all_reminders", get_all_reminders))
    app.add_handler(CommandHandler("help", show_help))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_unknown))
    app.add_handler(MessageHandler(filters.COMMAND, handle_unknown))

    app.job_queue.run_daily(
        check_reminders,
        time=dt.time(hour=config.MILESTONE_HOUR, tzinfo=TZ),
    )

    app.run_polling()