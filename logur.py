from loguru import logger

logger.remove()




logger.add(
    sink=lambda message: print(message, end=""),
    format=(
        "<blue>{time:YYYY-MM-DD HH:mm:ss}</blue> | "
        "<green>[SMP]</green> | "
        "{level: <8}| "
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