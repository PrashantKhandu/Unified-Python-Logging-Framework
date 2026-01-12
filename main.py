# Imports
from pathlib import Path
import sys, os
import traceback

# Current working directory
pwd = os.getcwd()

sys.path.append(pwd)
# Custom function imports
from logger.init_logger import get_logger
from constants import *


def get_files_folders():
    """
    Docstring for get_files_folders
    Params : None
    Description : 
        This func write the file and folder names in log file
    Returns : None
    """

    logger = get_logger()
    logger.debug("Entered get_files_folders")
    all_directories = os.listdir(pwd)

    for path_name in all_directories:
        if os.path.exists(path_name):
            path_name = Path(path_name)
            logger.debug(f"{path_name} file exists")

            if path_name.is_file():
                logger.info(f"File : {path_name}")
            else:
                logger.info(f"Folder - {path_name}")
    logger.debug("Exited get_files_folders")

def monitor_processes(param_1):
    logger = get_logger()
    logger.info("Entered monitor_processes")
    logger.warning("This function is developed to show traceback in except block")
    logger.info("Exited monitor_processes")


if __name__ == "__main__":
    logger = get_logger(logger_name=MAIN)
    logger.debug("Program started")
    try:
        get_files_folders()
    except Exception as e:
        logger.error(e)
        logger.error(traceback.format_exc())
    try:
        logger = get_logger(logger_name=PROCESSOR)
        monitor_processes()
    except Exception as e:
        logger.critical(e)
        logger.critical(traceback.format_exc())
    logger.debug("Program execution completed.")
