from loguru import logger
import sys
logger.remove()




logger.add(
    sink=sys.stdout,
    format=(
        "<blue>{time:YYYY-MM-DD HH:mm:ss}</blue> | "
        "<green>[SMP]</green> | "

        "{message}"
    ),
    level="DEBUG",
    colorize=True
)

logger.debug("Отладочная информация")
logger.info("1")
logger.warning("Получен неизвестный пакет")
logger.error("Ошибка чтения COM-порта")
logger.critical("Критическая ошибка")