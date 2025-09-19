import logging
from logging import Formatter, FileHandler, StreamHandler

LOG_FILE = "debate_log.txt"

logger = logging.getLogger("debate_logger")
logger.setLevel(logging.DEBUG)

file_handler = FileHandler(LOG_FILE, mode="w", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(Formatter("%(asctime)s - %(levelname)s - %(message)s"))

stream_handler = StreamHandler()
stream_handler.setLevel(logging.INFO)
stream_handler.setFormatter(Formatter("%(message)s"))

logger.addHandler(file_handler)
logger.addHandler(stream_handler)

def log(node_name: str, message: str):
    entry = f"[{node_name}] {message}"
    logger.info(entry)
    logger.debug(entry)
