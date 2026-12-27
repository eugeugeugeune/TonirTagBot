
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

TOKEN = os.getenv("BOT_TOKEN") or os.getenv("TELEGRAM_BOT_TOKEN")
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
            InlineKeyboardButton("💎 Услуги и цены", callback_data="services"),
            InlineKeyboardButton("📸 Галерея", url=SITE_URL + "gallery.html"),
        ],
        [InlineKeyboardButton("📞 Контакты", callback_data="contacts")],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚘 <b>Добро пожаловать в ТОНИР ТАГ!</b>\n\n"
        "Детейлинг и профессиональный уход за автомобилем.\n\n"
        "Выберите нужный раздел:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

async def show_services(chat_id, context):
    text = (
        "💎 <b>УСЛУГИ И ЦЕНЫ TONIR TAG</b>\n\n"
        "🚘 <b>Полировка кузова</b>\n"
        "Удаление мелких царапин, восстановление блеска и глубины цвета.\n"
        "Стоимость: <b>от 12 000 ₽</b>\n\n"
        "✨ <b>Керамическое покрытие</b>\n"
        "Защита кузова, гидрофобный эффект и облегчение ухода.\n"
        "Стоимость: <b>от 15 000 ₽</b>\n\n"
        "🧽 <b>Химчистка салона</b>\n"
        "Очистка сидений, ковров, потолка и других элементов интерьера.\n"
        "Стоимость: <b>от 7 000 ₽</b>\n\n"
        "🛡 <b>Оклейка плёнкой</b>\n"
        "Защитная и декоративная оклейка отдельных элементов автомобиля.\n"
        "Стоимость: <b>от 5 000 ₽</b>\n\n"
        "🏁 <b>Комплексный детейлинг</b>\n"
        "Комплекс процедур по уходу за автомобилем.\n"
        "Стоимость: <b>от 10 000 ₽</b>\n\n"
        "ℹ️ <i>Цены демонстрационные. Итоговая стоимость зависит от автомобиля и объёма работ.</i>\n\n"
        "Для уточнения стоимости и записи свяжитесь с нами."
    )

    keyboard = [
        [InlineKeyboardButton("📞 Связаться с нами", callback_data="contacts")],
        [InlineKeyboardButton("🚘 Открыть приложение", web_app=WebAppInfo(url=APP_URL))],
        [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")],
    ]

    await context.bot.send_message(
        chat_id=chat_id,
        text=text,
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_contacts(chat_id, context):
    text = (
        "📞 <b>КОНТАКТЫ TONIR TAG</b>\n\n"
        "📍 <b>Адрес:</b>\n"
        "Таганрог, Мариупольское шоссе, 39\n\n"
        "☎️ <b>Телефон:</b>\n"
        "+7 928 988-00-93\n\n"
        "💬 <b>Telegram:</b>\n"
        "@TonirTag_Bot\n\n"
        "🕒 <b>Режим работы:</b>\n"
        "По предварительной записи.\n\n"
        "Будем рады помочь с выбором услуги и подобрать удобное время!"
    )

    keyboard = [
        [InlineKeyboardButton("🚘 Записаться онлайн", web_app=WebAppInfo(url=APP_URL))],
        [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")],
    ]

    await context.bot.send_message(
        chat_id=chat_id,
        text=text,
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_services(update.effective_chat.id, context)

async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_contacts(update.effective_chat.id, context)

async def gallery(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 <b>ГАЛЕРЕЯ РАБОТ TONIR TAG</b>\n\n"
        "Посмотрите фотографии наших работ:",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть галерею", url=SITE_URL + "gallery.html")],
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

    if query.data == "services":
        await show_services(query.message.chat_id, context)

    elif query.data == "contacts":
        await show_contacts(query.message.chat_id, context)

    elif query.data == "menu":
        await query.message.reply_text(
            "🚘 <b>Главное меню ТОНИР ТАГ</b>\n\nВыберите нужный раздел:",
            reply_markup=main_menu(),
            parse_mode="HTML"
        )

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Выберите раздел в меню или отправьте команду /start."
    )

def main():
    if not TOKEN:
        raise RuntimeError("Не задан токен Telegram-бота")

    threading.Thread(target=run_server, daemon=True).start()

    bot = Application.builder().token(TOKEN).build()

    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CommandHandler("services", services))
    bot.add_handler(CommandHandler("gallery", gallery))
    bot.add_handler(CommandHandler("contacts", contacts))
    bot.add_handler(CommandHandler("booking", booking))
    bot.add_handler(CallbackQueryHandler(menu_callback))
    bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))

    logging.info("ТОНИР ТАГ: бот запущен")
    bot.run_polling()

if __name__ == "__main__":
    main()
