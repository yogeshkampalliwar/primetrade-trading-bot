import logging, os
from datetime import datetime

def setup_logging():
    os.makedirs("logs", exist_ok=True)
    log_file = f"logs/trading_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s]: %(message)s",
        handlers=[logging.FileHandler(log_file), logging.StreamHandler()]
    )
    logging.info(f"Logging started: {log_file}")
