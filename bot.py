import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import html
import os

# Токен бота (рекомендуется использовать переменные окружения для хостинга)
TOKEN = os.getenv("BOT_TOKEN", "8281378210:AAGWpcB2XS4b5sXWJsdHsamvJTJZucE7HzQ")

# Включаем логирование
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Словарь для хранения языка пользователя
user_language = {}

# --- Функция показа экрана выбора языка ---
async def show_language_selection(update: Update, context: ContextTypes.DEFAULT_TYPE, edit: bool = True) -> None:
    """Показывает пользователю экран выбора языка."""
    keyboard = [
        [
            InlineKeyboardButton("Russian", callback_data="lang_ru"),
            InlineKeyboardButton("English", callback_data="lang_en"),
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "Выберите язык\nChange language"
    
    if edit and update.callback_query:
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

# --- Обработчик команды /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет сообщение с выбором языка."""
    await show_language_selection(update, context, edit=False)

# --- Функция показа главного меню ---
async def show_main_menu(user_id: int, query, lang: str) -> None:
    """Показывает главное меню на выбранном языке."""
    user_name = html.escape(query.from_user.full_name)
    
    if lang == "ru":
        welcome_text = (
            f"Привет {user_name} ты попал в бота по абузу 1win\n\n"
            "Для продолжения выбери кнопку ниже👇\n\n"
            "при регистрации обязательно указывайте промокод \n"
            "Pill2cb\n\n"
            "ОБЯЗАТЕЛЬНО ЗАРЕГИСТРИРУЙТЕ НОВЫЙ АККАУНТ!!!\n\n"
            "💫Наш бот основан на нейросети от OpenAI.\n"
            "Он может предугадать расположение звёзд с вероятностью 82%.\n\n"
            "Актуальные ссылки для регистрации на ванвине для правильной работы бота будут постится в телеграмм канал.\n\n"
            "НАЖИМАЙ КНОПКУ SIGNALS"
        )
        keyboard = [
            [InlineKeyboardButton("Инструкция", callback_data="instruction")],
            [InlineKeyboardButton("Сайт для игры", url="https://lknt.pro/2d77a7")],
            [InlineKeyboardButton("Назад к выбору языка", callback_data="back_to_lang_select")],
        ]
    else:  # English
        welcome_text = (
            f"Hello {user_name}, you have entered the 1win abuse bot.\n\n"
            "To continue, select the button below👇\n\n"
            "When registering, be sure to specify the promo code\n"
            "Pill2cb\n\n"
            "BE SURE TO REGISTER A NEW ACCOUNT!!!\n\n"
            "💫Our bot is based on a neural network from OpenAI.\n"
            "It can predict the location of stars with a 82% probability.\n\n"
            "Current links for registration on 1win for the bot to work correctly will be posted in the Telegram channel.\n\n"
            "PRESS THE SIGNALS BUTTON"
        )
        keyboard = [
            [InlineKeyboardButton("Instructions", callback_data="instruction")],
            [InlineKeyboardButton("Website to play", url="https://lknt.pro/2d77a7")],
            [InlineKeyboardButton("Back to language selection", callback_data="back_to_lang_select")],
        ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(welcome_text, reply_markup=reply_markup)

# --- Обработчик нажатий на кнопки ---
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает все нажатия на инлайн-кнопки."""
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    callback_data = query.data

    # --- Выбор языка ---
    if callback_data.startswith("lang_"):
        lang = callback_data.split("_")[1]
        user_language[user_id] = lang
        await show_main_menu(user_id, query, lang)

    # --- Кнопка "Назад к выбору языка" ---
    elif callback_data == "back_to_lang_select":
        # Очищаем сохраненный язык пользователя
        if user_id in user_language:
            del user_language[user_id]
        await show_language_selection(update, context, edit=True)

    # --- Кнопка "Инструкция" ---
    elif callback_data == "instruction":
        lang = user_language.get(user_id, "ru")

        if lang == "ru":
            instruction_text = (
                "Бот основан и обучен на кластере нейросети 🖥\n\n"
                "Для тренировки бота было сыграно 🎰10.000+ игр.\n\n"
                "В данный момент пользователи бота успешно делают в день 15-25% от своего 💸капитала!\n\n"
                "На текущий момент бот по сей день проходит проверки и исправления! Точность бота составляет 92%!\n\n"
                "Для получения максимального профита следуйте следующей инструкции:\n\n"
                "🟢 1. Пройти регистрацию в букмекерской конторе 1WIN\n\n"
                "❗️ОБЯЗАТЕЛЬНО НУЖНО СОЗДАТЬ НОВЫЙ АККАУНТ❗️\n\n"
                "(Единственная официальная ссылка на сайт 1WIN будет постится в телеграмм канале @temkaa1win)\n\n"
                "Если не открывается - заходим с включенным VPN (Швеция). В Play Market/App Store полно бесплатных сервисов, например: Vpnify, Planet VPN, Hotspot VPN и так далее!\n\n"
                "Без регистрации доступ к сигналам не будет открыт!\n\n"
                "❗️УКАЗАТЬ ПРОМОКОД Pill2cb❗️\n\n"
                "🟢 2. Подключить свой аккаунт к боту, это можно сделать в Профиле.\n\n"
                "🟢 3. Пополнить баланс своего аккаунта.\n\n"
                "🟢 4. Перейти в раздел 1win games и выбрать игру 💣'MINES'.\n\n"
                "🟢 5. Запросить сигнал в боте и ставить по сигналам из бота."
            )
            back_button_text = "◀️ Назад в главное меню"
        else:
            instruction_text = (
                "The bot is based and trained on a neural network cluster 🖥\n\n"
                "To train the bot, 🎰10.000+ games were played.\n\n"
                "Currently, bot users successfully make 15-25% of their 💸capital per day!\n\n"
                "Currently, the bot is undergoing checks and fixes! The bot's accuracy is 92%!\n\n"
                "To get maximum profit, follow these instructions:\n\n"
                "🟢 1. Register with the bookmaker 1WIN\n\n"
                "❗️YOU MUST CREATE A NEW ACCOUNT❗️\n\n"
                "(The only official link to the 1WIN website will be posted in the Telegram channel @temkaa1win)\n\n"
                "If it doesn't open, access with VPN enabled (Sweden). The Play Market/App Store has many free services, for example: Vpnify, Planet VPN, Hotspot VPN and so on!\n\n"
                "Without registration, access to signals will not be opened!\n\n"
                "❗️SPECIFY PROMO CODE Pill2cb❗️\n\n"
                "🟢 2. Connect your account to the bot, this can be done in the Profile.\n\n"
                "🟢 3. Top up your account balance.\n\n"
                "🟢 4. Go to the 1win games section and select the game 💣'MINES'.\n\n"
                "🟢 5. Request a signal in the bot and bet according to the signals from the bot."
            )
            back_button_text = "◀️ Back to main menu"

        keyboard = [[InlineKeyboardButton(back_button_text, callback_data="back_to_main_menu")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(instruction_text, reply_markup=reply_markup)

    # --- Кнопка "Назад в главное меню" (из инструкции) ---
    elif callback_data == "back_to_main_menu":
        lang = user_language.get(user_id, "ru")
        await show_main_menu(user_id, query, lang)

# --- Главная функция ---
def main() -> None:
    """Запуск бота."""
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    print("🚀 Бот SWILL запущен и готов к работе 24/7...")
    application.run_polling()

if __name__ == "__main__":
    main()