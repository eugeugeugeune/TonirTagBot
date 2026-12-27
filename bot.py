
import os
import logging
import threading

from flask import Flask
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
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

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


def main_menu():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🚘 Открыть приложение",
                web_app=WebAppInfo(url=APP_URL)
            )
        ],
        [
            InlineKeyboardButton(
                "💎 Услуги и цены",
                callback_data="services"
            )
        ],
        [
            InlineKeyboardButton(
                "📸 Галерея",
                callback_data="gallery"
            )
        ],
        [
            InlineKeyboardButton(
                "📞 Контакты",
                callback_data="contacts"
            )
        ],
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info("Получена команда /start")

    await update.message.reply_text(
        "🚘 <b>Добро пожаловать в ТОНИР ТАГ!</b>\n\n"
        "Детейлинг, тонировка и профессиональная защита автомобиля.\n\n"
        "Выберите нужный раздел:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


async def show_services(chat_id, context):
    logger.info("Отправка прайса в чат %s", chat_id)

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
        [
            InlineKeyboardButton(
                "⬅️ Главное меню",
                callback_data="menu"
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
    logger.info("Отправка контактов в чат %s", chat_id)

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
        [
            InlineKeyboardButton(
                "⬅️ Главное меню",
                callback_data="menu"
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
    logger.info("Отправка галереи в чат %s", chat_id)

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
            [
                InlineKeyboardButton(
                    "⬅️ Главное меню",
                    callback_data="menu"
                )
            ],
        ])
    )


async def services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info("Получена команда /services")
    await show_services(update.effective_chat.id, context)


async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info("Получена команда /contacts")
    await show_contacts(update.effective_chat.id, context)


async def gallery(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info("Получена команда /gallery")
    await show_gallery(update.effective_chat.id, context)


async def booking(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚘 <b>Онлайн-запись TONIR TAG</b>\n\n"
        "Нажмите кнопку ниже, чтобы открыть приложение:",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "Открыть приложение",
                    web_app=WebAppInfo(url=APP_URL)
                )
            ],
            [
                InlineKeyboardButton(
                    "⬅️ Главное меню",
                    callback_data="menu"
                )
            ],
        ])
    )


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    logger.info("НАЖАТА КНОПКА: %s", query.data)

    await query.answer()

    try:
        if query.data == "services":
            await show_services(query.message.chat_id, context)

        elif query.data == "contacts":
            await show_contacts(query.message.chat_id, context)

        elif query.data == "gallery":
            await show_gallery(query.message.chat_id, context)

        elif query.data == "menu":
            await query.message.reply_text(
                "🚘 <b>Главное меню ТОНИР ТАГ</b>\n\n"
                "Выберите нужный раздел:",
                reply_markup=main_menu(),
                parse_mode="HTML"
            )

        else:
            logger.warning("Неизвестная кнопка: %s", query.data)

    except Exception:
        logger.exception("Ошибка обработки кнопки %s", query.data)
        await query.message.reply_text(
            "Произошла ошибка. Попробуйте ещё раз."
        )


async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Не совсем понял запрос.\n\n"
        "Нажмите /start, чтобы открыть главное меню."
    )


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
        CallbackQueryHandler(
            menu_callback,
            pattern="^(services|contacts|gallery|menu)$"
        )
    )

    bot.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            unknown
        )
    )

    bot.add_error_handler(error_handler)

    logger.info("TONIR TAG BOT запущен")

    bot.run_polling()


if __name__ == "__main__":
    main()
