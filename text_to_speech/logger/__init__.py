import logging
import os
from datetime import datetime

# create log directory
LOG_DIR = 'pylogs'
LOG_DIR_PATH = os.path.join(os.getcwd(), LOG_DIR)

# create log file name
CURRENT_TIME_STAMP = f"{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}"
file_name = f"log_{CURRENT_TIME_STAMP}"
log_file_path = os.path.join(LOG_DIR,file_name)

# Configure logging
logging.basicConfig(
    level = logging.INFO,
    filename = file_name,
    format = '%(asctime)s %(levelname)s %(module)s ====================== %(message)s',
    datefmt = '%d-%m-%y %H:%M'
)

# create a object of logging class
logger = logging.getLogger()