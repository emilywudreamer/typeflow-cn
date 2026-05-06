"""文本插入模块 — 剪贴板 + 模拟粘贴"""
import platform
import pyperclip
import pyautogui
import time


def insert_text(text: str):
    """将文本插入当前活动窗口"""
    if not text:
        return
    pyperclip.copy(text)
    time.sleep(0.05)
    system = platform.system()
    if system == "Darwin":
        pyautogui.hotkey("command", "v")
    else:
        pyautogui.hotkey("ctrl", "v")
