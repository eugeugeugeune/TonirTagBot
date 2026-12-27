
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.getenv("BOT_TOKEN")

APP_URL = "https://eugeugeugeune.github.io/Tonir-Tag/"
SITE_URL = "https://eugeugeugeune.github.io/Tonir-Tag-Site/"

def main_menu():
    keyboard = [
        [InlineKeyboardButton(
            "🚘 Открыть приложение",
            web_app=WebAppInfo(url=APP_URL)
        )],
        [
            InlineKeyboardButton("💎 Услуги и цены", url=SITE_URL + "services.html"),
            InlineKeyboardButton("📸 Галерея", url=SITE_URL + "gallery.html"),
        ],
        [
            InlineKeyboardButton("📞 Контакты", url=SITE_URL + "contacts.html"),
        ],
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
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")],
        ])
    )


async def gallery(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 Наши работы:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть галерею", url=SITE_URL + "gallery.html")],
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")],
        ])
    )


async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📞 Контакты ТОНИР ТАГ:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть контакты", url=SITE_URL + "contacts.html")],
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="menu")],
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

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("services", services))
    app.add_handler(CommandHandler("gallery", gallery))
    app.add_handler(CommandHandler("contacts", contacts))
    app.add_handler(CommandHandler("booking", booking))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, unknown)
    )
    app.add_handler(
        __import__("telegram.ext", fromlist=["CallbackQueryHandler"])
        .CallbackQueryHandler(menu_callback, pattern="^menu$")
    )

    print("ТОНИР ТАГ: бот запущен")
    app.run_polling()


if __name__ == "__main__":
    main()
