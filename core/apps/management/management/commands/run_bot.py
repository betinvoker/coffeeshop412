import asyncio
import logging
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from apps.bot.main_bot import bot

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = "Запускаем бота..."

    def handle(self, *args, **options):
        try:
            asyncio.run(bot.infinity_polling(logger_level=settings.LOG_LEVEL))
        except Exception as e:
            logger.error(f"Ошибка: {e}.")