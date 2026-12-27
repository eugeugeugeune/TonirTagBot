
import os
import logging
import threading

from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", 10000))

APP_URL = "https://eugeugeugeune.github.io/Tonir-Tag/"
SITE_URL = "https://eugeugeugeune.github.io/Tonir-Tag-Site/"

server = Flask(__name__)

@server.route("/")
def home():
    return "TONIR TAG BOT IS RUNNING"

@server.route("/health")
def health():
    return "OK"

def run_server():
    server.run(host="0.0.0.0", port=PORT)

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🚘 Открыть приложение", web_app=WebAppInfo(url=APP_URL))],
        [
            InlineKeyboardButton("💎 Услуги и цены", url=SITE_URL + "services.html"),
            InlineKeyboardButton("📸 Галерея", url=SITE_URL + "gallery.html"),
        ],
        [InlineKeyboardButton("📞 Контакты", url=SITE_URL + "contacts.html")],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚘 Добро пожаловать в ТОНИР ТАГ!\n\n"
        "Детейлинг и профессиональный уход за автомобилем.\n\n"
        "Выберите нужный раздел:",
        reply_markup=main_menu()
    )

async def services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 Наши услуги и цены:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Посмотреть услуги", url=SITE_URL + "services.html")],
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")]
        ])
    )

async def gallery(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 Наши работы:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть галерею", url=SITE_URL + "gallery.html")],
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")]
        ])
    )

async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📞 Контакты ТОНИР ТАГ:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть контакты", url=SITE_URL + "contacts.html")],
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")]
        ])
    )

async def booking(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚘 Для онлайн-записи откройте приложение:",
        reply_markup=main_menu()
    )

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.message.reply_text(
        "🚘 Главное меню ТОНИР ТАГ:",
        reply_markup=main_menu()
    )

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Выберите раздел в меню или отправьте команду /start."
    )

def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    threading.Thread(target=run_server, daemon=True).start()

    bot = Application.builder().token(TOKEN).build()

    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CommandHandler("services", services))
    bot.add_handler(CommandHandler("gallery", gallery))
    bot.add_handler(CommandHandler("contacts", contacts))
    bot.add_handler(CommandHandler("booking", booking))
    bot.add_handler(CallbackQueryHandler(menu_callback, pattern="^menu$"))
    bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))

    logging.info("ТОНИР ТАГ: бот запущен")
    bot.run_polling()

if __name__ == "__main__":
    main()
