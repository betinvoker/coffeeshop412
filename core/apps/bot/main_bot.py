import telebot
import logging
from telebot.async_telebot import AsyncTeleBot
from django.conf import settings

bot = AsyncTeleBot(settings.TOKEN_BOT, parse_mode='HTML')
telebot.logger.setLevel(settings.LOG_LEVEL)

logger = logging.getLogger(__name__)

@bot.chat_member_handler()
async def chat_member_handler_bot(message):
    id = message.from_user.id
    full_name = message.full_name
    user_name = message.user_name
    status = message.difference.get('status')
    invite_link = message.invite_link
    invite_link_name = ''
    invite_link_url = ''

    try:
        invite_link_name = getattr(invite_link, 'name')
        invite_link_url = getattr(invite_link, 'invite_link')
    except AttributeError as e:
        logger.info(f'Не получил пригласительную ссылку: {e}')

    text_message = f'{status=}\n{id=}\n{full_name=}\n{user_name=}\n'

    if invite_link:
        text_message += f'{invite_link_name=}\n{invite_link_url=}\n'

    await bot.send_message(chat_id=settings.TELEGRAM_ID_ADMIN, text='Новый подписчик')

@bot.message_handler(commands=['help','start'])
async def send_welcome(message):
    await bot.reply_to(message, f"""\
Привет, <b>{message.from_user.id}</b>!!!
Я телеграм-бот CoffeeShop412.
Мои основные функции:
1) Вывод меню и оповещение об акциях и скидках
2) Прием заказов в заведении
3) Прием заказов на доставку""")
    
@bot.message_handler(func=lambda message: True)
async def echo_message(message):
    await bot.reply_to(message, message.text)