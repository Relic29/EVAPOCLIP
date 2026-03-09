import win32clipboard
import pyperclip
import keyboard
import time
import re
from PIL import ImageGrab
from database import insert_log


def clear_clipboard():
    try:
        win32clipboard.OpenClipboard()
        win32clipboard.EmptyClipboard()
        win32clipboard.CloseClipboard()
    except:
        pass


def detect_clipboard_type():

    img = ImageGrab.grabclipboard()
    if img is not None:
        return "Image"

    text = pyperclip.paste()

    if re.fullmatch(r"\d+", text):
        return "Number"

    if re.fullmatch(r"\d{6}", text):
        return "OTP"

    if re.search(r"[A-Za-z]", text) and re.search(r"\d", text) and len(text) >= 8:
        return "Password"

    return "Text"


def start_user_clipboard(username):

    print("Clipboard monitoring started for", username)

    last_clipboard = ""
    paste_used = False


    def handle_paste():
        nonlocal paste_used, last_clipboard

        if last_clipboard == "":
            return

        # Block second paste
        if paste_used:
            print("Second paste blocked")
            clear_clipboard()
            return

        datatype = detect_clipboard_type()

        if datatype == "Image":

            print("Image copied")

            insert_log(username, "Image", "Clipboard Image")

            print("First paste allowed")

            paste_used = True

            # wait for first paste to complete
            time.sleep(0.6)

            clear_clipboard()

        else:

            insert_log(username, datatype, last_clipboard)

            print("First paste allowed")

            paste_used = True

            time.sleep(0.2)

            clear_clipboard()


    keyboard.add_hotkey("ctrl+v", handle_paste, suppress=False)


    while True:

        try:

            img = ImageGrab.grabclipboard()

            if img is not None and last_clipboard != "IMAGE":

                last_clipboard = "IMAGE"
                paste_used = False

                print("Copied: Image")


            text = pyperclip.paste()

            if text != last_clipboard and text.strip() != "":

                last_clipboard = text
                paste_used = False

                print("Copied:", text)

        except:
            pass

        time.sleep(0.3)