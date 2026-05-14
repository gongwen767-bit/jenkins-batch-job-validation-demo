import logging
import os


def get_logger():
    app_logger = logging.getLogger("jenkins_demo")
    app_logger.setLevel(logging.INFO)

    if app_logger.handlers:
        return app_logger

    os.makedirs("artifacts/logs", exist_ok=True)

    formatter = logging.Formatter(
        fmt="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(
        "artifacts/logs/test.log",
        mode="w",
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    app_logger.addHandler(console_handler)
    app_logger.addHandler(file_handler)

    return app_logger


logger = get_logger()
