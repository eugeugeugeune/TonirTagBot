
import os
import logging
import threading

from flask import Flask
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("TONIR_TAG")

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


# ГЛАВНОЕ МЕНЮ — ОБЫЧНЫЕ КНОПКИ, НЕ ССЫЛКИ
def main_menu():
    keyboard = [
        [
            KeyboardButton(
                "🚘 Открыть приложение",
                web_app=WebAppInfo(url=APP_URL)
            )
        ],
        [
            KeyboardButton("💎 Услуги и цены")
        ],
        [
            KeyboardButton("📸 Галерея")
        ],
        [
            KeyboardButton("📞 Контакты")
        ],
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        is_persistent=True
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info("Команда START")

    await update.message.reply_text(
        "🚘 <b>Добро пожаловать в ТОНИР ТАГ!</b>\n\n"
        "Детейлинг, тонировка и профессиональная защита автомобиля.\n\n"
        "Выберите нужный раздел:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


async def show_services(chat_id, context):
    text = (
        "💎 <b>УСЛУГИ И ЦЕНЫ TONIR TAG</b>\n\n"

        "🌡 <b>АТЕРМАЛЬНАЯ ЗАЩИТНАЯ ТОНИРОВКА ПО ГОСТУ</b>\n"
        "• Атермальная тонировка 2 боковых стёкол — <b>4 000 ₽</b>\n"
        "• Атермальная тонировка лобового стекла — <b>6 000 ₽</b>\n\n"

        "🚘 <b>ТОНИРОВКА</b>\n"
        "• Тонирование задней полусферы — <b>8 000 ₽</b>\n"
        "• Тонирование 2 боковых стёкол — <b>4 000 ₽</b>\n\n"

        "🛡 <b>БРОНИРОВАНИЕ КУЗОВА</b>\n"
        "• Бронирование кузова — <b>4 000 ₽</b>\n\n"

        "🔰 <b>БРОНИРОВАНИЕ АВТО ПЛЁНКОЙ PPF</b>\n"
        "• Бронирование лобового стекла — <b>18 000 ₽</b>\n\n"

        "✨ <b>БРОНИРОВАНИЕ ПОЛИУРЕТАНОВОЙ ПЛЁНКОЙ</b>\n"
        "• Бронирование оптики — <b>4 000 ₽</b>\n\n"

        "💎 <b>ДЕТЕЙЛИНГ</b>\n"
        "• Полировка и керамика — <b>35 000 ₽</b>\n\n"

        "🔧 <b>ПОЛИРОВКА</b>\n"
        "• Полировка кузова — <b>15 000 ₽</b>\n\n"

        "🧽 <b>ХИМЧИСТКА</b>\n"
        "• Химчистка салона автомобиля — <b>12 000 ₽</b>\n\n"

        "📞 <i>Для уточнения деталей и записи свяжитесь с нами.</i>"
    )

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "📞 Связаться с нами",
                callback_data="contacts"
            )
        ],
        [
            InlineKeyboardButton(
                "🚘 Открыть приложение",
                web_app=WebAppInfo(url=APP_URL)
            )
        ],
    ])

    await context.bot.send_message(
        chat_id=chat_id,
        text=text,
        parse_mode="HTML",
        reply_markup=keyboard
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

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🚘 Записаться онлайн",
                web_app=WebAppInfo(url=APP_URL)
            )
        ],
    ])

    await context.bot.send_message(
        chat_id=chat_id,
        text=text,
        parse_mode="HTML",
        reply_markup=keyboard
    )


async def show_gallery(chat_id, context):
    await context.bot.send_message(
        chat_id=chat_id,
        text=(
            "📸 <b>ГАЛЕРЕЯ РАБОТ TONIR TAG</b>\n\n"
            "Посмотрите фотографии наших работ:"
        ),
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "📸 Открыть галерею",
                    url=SITE_URL + "gallery.html"
                )
            ],
        ])
    )


# ОБРАБОТКА ОБЫЧНЫХ КНОПОК ГЛАВНОГО МЕНЮ
async def menu_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    text = message.text.strip()

    logger.info("НАЖАТА ТЕКСТОВАЯ КНОПКА: %s", text)

    if text == "💎 Услуги и цены":
        await show_services(message.chat_id, context)

    elif text == "📞 Контакты":
        await show_contacts(message.chat_id, context)

    elif text == "📸 Галерея":
        await show_gallery(message.chat_id, context)

    elif text == "🚘 Открыть приложение":
        await message.reply_text(
            "Нажмите кнопку «Открыть приложение» в меню ниже."
        )

    else:
        await message.reply_text(
            "Не совсем понял запрос.\n\n"
            "Выберите раздел кнопками меню.",
            reply_markup=main_menu()
        )


async def services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_services(update.effective_chat.id, context)


async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_contacts(update.effective_chat.id, context)


async def gallery(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_gallery(update.effective_chat.id, context)


async def booking(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚘 <b>Онлайн-запись TONIR TAG</b>\n\n"
        "Откройте приложение кнопкой в главном меню.",
        parse_mode="HTML",
        reply_markup=main_menu()
    )


# ОБРАБОТКА КНОПОК ВНУТРИ СООБЩЕНИЙ
async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    logger.info("CALLBACK: %s", query.data)

    if query.data == "contacts":
        await show_contacts(query.message.chat_id, context)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.exception("Ошибка Telegram-бота:", exc_info=context.error)


def main():
    if not TOKEN:
        raise RuntimeError("Не задан токен Telegram-бота")

    threading.Thread(
        target=run_server,
        daemon=True
    ).start()

    bot = Application.builder().token(TOKEN).build()

    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CommandHandler("services", services))
    bot.add_handler(CommandHandler("gallery", gallery))
    bot.add_handler(CommandHandler("contacts", contacts))
    bot.add_handler(CommandHandler("booking", booking))

    bot.add_handler(
        CallbackQueryHandler(menu_callback)
    )

    # ВАЖНО: текстовые кнопки обрабатываются здесь
    bot.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            menu_text
        )
    )

    bot.add_error_handler(error_handler)

    logger.info("TONIR TAG BOT ЗАПУЩЕН — НОВОЕ ТЕКСТОВОЕ МЕНЮ")

    bot.run_polling()


if __name__ == "__main__":
    main()
