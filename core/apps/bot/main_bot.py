from telebot.async_telebot import AsyncTeleBot
from django.conf import settings

bot = AsyncTeleBot(settings.TOKEN_BOT, parse_mode='HTML')

@bot.message_handler(commands=['help','start'])
async def send_welcome(message):
    await bot.reply_to(message, """\
Привет!!!
Я телеграм-бот CoffeeShop412.
Мои основные функции:
1) Вывод меню и оповещение об акциях и скидках
2) Принем заказов в заведении
3) Прием заказов на доставку""")
    
@bot.message_handler(func=lambda message: True)
async def echo_message(message):
    await bot.reply_to(message, message.text)