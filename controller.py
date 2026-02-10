import os

from services.screenShort import *
from services.takePhoto import take_photo
from utils.globalVar import GlobalPath
from utils.utils import command_word_detected

folder_path = GlobalPath.get_path()

def command_listener(text: str):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    if not command_word_detected(text):
        return
    else:
        cmd = text.lower().strip()
        keywords = ["ss", "screenshot", "screen shot", "take screenshot"]
        if any(k in cmd for k in keywords):
            screenshort()
            return
        
        PHOTO_keywords = ["photo", "picture", "take picture", "take photo"]
        if any(k in cmd for k in PHOTO_keywords):
            take_photo()
            return
