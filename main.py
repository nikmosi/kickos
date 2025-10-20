import asyncio
import os
import random
import subprocess as sb

from aiogram import Bot
from loguru import logger

TG_TOKEN = os.getenv("TG_TOKEN")
TG_CHAT_ID = os.getenv("TG_CHAT_ID")

print(TG_TOKEN)
print(TG_CHAT_ID)


async def notify(bot: Bot, text: str):
    await bot.send_message(TG_CHAT_ID, text)


async def check_subscription() -> bool:
    res = (
        sb.run(
            "http GET 'https://kick.com/api/v2/channels/5opka-bo55ik' | jq '.subscription_enabled'",
            shell=True,
            capture_output=True,
        )
        .stdout.decode()
        .strip()
        .lower()
    )
    return res == "true"


async def main():
    bot = Bot(TG_TOKEN)
    i = 0

    await notify(bot, "✅ Мониторинг запущен")

    while True:
        logger.debug("loop")
        res = await check_subscription()

        logger.info(f"check {res=}")
        if res:
            await notify(bot, "💚 Подписка доступна!")

        if i % 100 == 0 and i != 0:
            await notify(bot, f"ℹ️ Пройдено {i} итераций мониторинга")

        i += 1
        await asyncio.sleep(80 + random.randint(10, 50))


if __name__ == "__main__":
    if not TG_TOKEN or not TG_CHAT_ID:
        raise ValueError(TG_TOKEN or TG_CHAT_ID)

    asyncio.run(main())
