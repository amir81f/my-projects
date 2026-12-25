"""لاگ ساده روی صفحه و در پوشهٔ logs."""
import logging

from .config import ROOT


def get_logger(name):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    folder = ROOT / "logs"
    folder.mkdir(exist_ok=True)
    fmt = logging.Formatter("%(asctime)s  %(name)s  %(message)s", "%Y-%m-%d %H:%M:%S")
    for handler in (logging.StreamHandler(),
                    logging.FileHandler(folder / f"{name}.log", encoding="utf-8")):
        handler.setFormatter(fmt)
        logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    return logger
