import os
import time
import logging
import random

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
name = os.environ.get("HOSTNAME", "app")
i = 0
while True:
    level = random.choice(["info", "warning", "error"])
    msg = f"[{name}] message {i}"
    if level == "info":
        logging.info(msg)
    elif level == "warning":
        logging.warning(msg)
    else:
        logging.error(msg)
    i += 1
    time.sleep(1)
