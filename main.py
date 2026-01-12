# Imports
from pathlib import Path
import sys, os

# Current working directory
pwd = os.getcwd()

sys.path.append(pwd)
# Custom function imports
from logger.init_logger import get_logger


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

if __name__ == "__main__":
    logger = get_logger(logger_name="main")
    logger.debug("Program started")
    get_files_folders()
    logger.debug("Program execution completed.")
