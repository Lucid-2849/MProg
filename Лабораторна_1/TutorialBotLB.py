import asyncio
import io
import logging
import os
from datetime import date, timedelta

import requests
from matplotlib.figure import Figure
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN",)

logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s", level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

API_URL = "https://bank.gov.ua/NBU_Exchange/exchange_site"
CURRENCIES = ["USD", "EUR", "PLN"]

MENU_TEXT = "<b>Курси НБУ</b>\n\nОберіть валюту:"
MENU_MARKUP = InlineKeyboardMarkup([
    [InlineKeyboardButton(code, callback_data=f"rate:{code}") for code in CURRENCIES]
])


def get_rates(code: str) -> list:
    today = date.today()
    params = {
        "start": f"{today - timedelta(days=7):%Y%m%d}",
        "end": f"{today:%Y%m%d}",
        "valcode": code.lower(),
        "sort": "exchangedate",
        "order": "asc",
        "json": "",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return [(item["exchangedate"], item["rate"]) for item in response.json()]


def build_chart(code: str, rates: list) -> io.BytesIO:
    figure = Figure(figsize=(8, 4.5))
    axes = figure.subplots()
    axes.plot([day[:5] for day, _ in rates], [rate for _, rate in rates], marker="o")
    axes.set_title(f"Курс {code} до гривні (НБУ)")
    axes.set_ylabel("грн")
    axes.grid(True)
    image = io.BytesIO()
    figure.savefig(image, format="png", dpi=120)
    image.seek(0)
    return image


async def send_rate(message, code: str) -> None:
    try:
        rates = await asyncio.to_thread(get_rates, code)
    except (requests.RequestException, ValueError, KeyError):
        logger.exception("NBU API error")
        await message.reply_text("Не вдалося отримати курс від НБУ. Спробуйте пізніше.")
        return
    if not rates:
        await message.reply_text(f"Немає даних для {code}.")
        return
    day, rate = rates[-1]
    markup = InlineKeyboardMarkup(
        [[InlineKeyboardButton("Графік за тиждень", callback_data=f"chart:{code}")]]
    )
    await message.reply_text(f"{code} на {day}: {rate} грн", reply_markup=markup)


async def send_chart(message, code: str) -> None:
    try:
        rates = await asyncio.to_thread(get_rates, code)
    except (requests.RequestException, ValueError, KeyError):
        logger.exception("NBU API error")
        await message.reply_text("Не вдалося отримати курс від НБУ. Спробуйте пізніше.")
        return
    if not rates:
        await message.reply_text(f"Немає даних для {code}.")
        return
    image = await asyncio.to_thread(build_chart, code, rates)
    await message.reply_photo(image)


async def rate(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    code = context.args[0].upper() if context.args else "USD"
    await send_rate(update.message, code)


async def chart(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    code = context.args[0].upper() if context.args else "USD"
    await send_chart(update.message, code)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привіт! Команди:\n"
        "/menu - меню з кнопками валют\n"
        "/rate USD - курс НБУ\n"
        "/chart USD - графік курсу за тиждень\n"
        "/scream - відповідати ВЕЛИКИМИ літерами\n"
        "/whisper - звичайний режим"
    )


async def scream(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.chat_data["screaming"] = True
    await update.message.reply_text("SCREAM MODE ON")


async def whisper(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.chat_data["screaming"] = False
    await update.message.reply_text("whisper mode on")


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        MENU_TEXT, parse_mode=ParseMode.HTML, reply_markup=MENU_MARKUP
    )


async def button_tap(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    action, _, code = query.data.partition(":")
    if action == "rate":
        await send_rate(query.message, code)
    elif action == "chart":
        await send_chart(query.message, code)


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message
    logger.info("%s wrote %s", message.from_user.first_name, message.text)

    if context.chat_data.get("screaming") and message.text:
        await message.reply_text(
            message.text.upper(), entities=message.entities, do_quote=False
        )
    else:
        await message.copy(message.chat_id)


def main() -> None:
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("scream", scream))
    application.add_handler(CommandHandler("whisper", whisper))
    application.add_handler(CommandHandler("menu", menu))
    application.add_handler(CommandHandler("rate", rate))
    application.add_handler(CommandHandler("chart", chart))
    application.add_handler(CallbackQueryHandler(button_tap))
    application.add_handler(MessageHandler(
        filters.UpdateType.MESSAGE & ~filters.COMMAND & ~filters.StatusUpdate.ALL, echo
    ))

    application.run_polling()


if __name__ == "__main__":
    main()
