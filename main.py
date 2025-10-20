import asyncio
import subprocess as sb

from loguru import logger


async def main():
    i = 0
    while True:
        logger.debug("loop")
        res = (
            sb.run(
                "http GET 'https://kick.com/api/v2/channels/5opka-bo55ik' | jq '.subscription_enabled'",
                shell=True,
                capture_output=True,
            )
            .stdout.decode()
            .strip()
            .lower()
        ) == "true"
        logger.info(f"check {res=}")
        if i == 100:
            i = 0

        i += 1
        await asyncio.sleep(120)


if __name__ == "__main__":
    asyncio.run(main())
