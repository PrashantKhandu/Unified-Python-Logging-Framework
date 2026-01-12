import platform
import sys
import os

pwd = os.getcwd()
sys.path.append(pwd)
from constants import *

path = os.getcwd().replace("\\", "/") + "/"
base_path = os.path.dirname(os.path.abspath(__file__))
print("base_path - ", base_path)

match platform.system():
    case "Windows":
        download_path = "C:/users/" + os.getlogin() + "/Downloads/"
    case "Linux":
        download_path = "/home/" + os.getlogin() + "/Downloads/"

### Creates required directories
os.makedirs(pwd + f"/{CONFIG}", exist_ok=True)
os.makedirs(pwd + f"/{LOGS}", exist_ok=True)
os.makedirs(pwd + f"/{LOGGER}", exist_ok=True)
os.makedirs(pwd + f"/{LOGS}/{MAIN}", exist_ok=True)
os.makedirs(pwd + f"/{LOGS}/{PROCESSOR}", exist_ok=True)
os.makedirs(pwd + f"/{LOGS}/{RETAIL}", exist_ok=True)
os.makedirs(pwd + f"/{LOGS}/{ROOT}", exist_ok=True)
os.makedirs(pwd + f"/{LOGS}/{DEFAULT}", exist_ok=True)
