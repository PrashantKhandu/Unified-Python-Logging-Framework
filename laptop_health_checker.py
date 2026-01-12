# Imports
from datetime import datetime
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
    logger = get_logger(logger_name=ROOT)
    logger.info("Program execution started")
    try:
        laptop_details = laptop_health_report()
        for type, result in laptop_details.items():
            logger.info(f"{type} : {result}")
    except Exception as e:
        logger.critical(e)
        logger.critical(traceback.format_exc())
    logger.debug("Program execution completed.")
