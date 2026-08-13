import logging
import time
from datetime import datetime, timezone

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger("service-c")


def main() -> None:
    logger.info("Service C started")

    while True:
        now = datetime.now(timezone.utc).isoformat()

        logger.info(
            "Service C heartbeat - running | %s",
            now,
        )

        time.sleep(10)


if __name__ == "__main__":
    main()
    