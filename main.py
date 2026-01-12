# Imports
from datetime import datetime
from pathlib import Path
import sys, os
import traceback
import platform
import psutil
import shutil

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

def laptop_health_report()-> dict:
    """
    Docstring for laptop_health_report
    
    Description:
        This custom function will check the health of laptop
        system version, cpu, ram, disk, battery and Network

    Returns:
        report- which contains all the details about laptop with key-value pair
    """
    report = {}

    # Basic System Info
    report["system"] = {
        "os": platform.system(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "boot_time": datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
    }

    # CPU
    report["cpu"] = {
        "cores": psutil.cpu_count(),
        "usage_percent": psutil.cpu_percent(interval=1),
        "frequency": psutil.cpu_freq().current
    }

    # Memory
    ram = psutil.virtual_memory()
    report["ram"] = {
        "total_gb": round(ram.total / 1e9, 2),
        "used_percent": ram.percent
    }

    # Disk
    disk = shutil.disk_usage("/")
    report["disk"] = {
        "total_gb": round(disk.total / 1e9, 2),
        "used_percent": round((disk.used / disk.total) * 100, 2)
    }

    # Battery
    battery = psutil.sensors_battery()
    report["battery"] = {
        "percent": battery.percent if battery else "N/A",
        "plugged_in": battery.power_plugged if battery else "N/A"
    }

    # Network
    net = psutil.net_io_counters()
    report["network"] = {
        "bytes_sent_mb": round(net.bytes_sent / 1e6, 2),
        "bytes_received_mb": round(net.bytes_recv / 1e6, 2)
    }
    return report

if __name__ == "__main__":
    try:
        logger = get_logger(logger_name=MAIN)
        logger.debug("Program started")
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
    try:
        logger = get_logger(logger_name=ROOT)
        laptop_details = laptop_health_report()
        for type, result in laptop_details.items():
            logger.info(f"{type} : {result}")
    except Exception as e:
        logger.critical(e)
        logger.critical(traceback.format_exc())
    logger.debug("Program execution completed.")
