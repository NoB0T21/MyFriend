import pyautogui
import time

from utils.globalVar import GlobalPath

path = GlobalPath.get_path()

def screenshort():
    now = time.time()
    img = pyautogui.screenshot()
    img.save(f"{path}/screenShot_{now}.png")
    return (f"{path}/screenShot_{now}.png")