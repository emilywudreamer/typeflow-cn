"""全局快捷键监听 — pynput"""
from pynput import keyboard
from .settings import get_config


class HotkeyManager:
    def __init__(self, on_toggle):
        """on_toggle: 按下快捷键时的回调"""
        self.on_toggle = on_toggle
        self._listener = None
        self._parse_hotkey()

    def _parse_hotkey(self):
        """解析配置中的快捷键"""
        config = get_config()
        hotkey_str = config.get("hotkey", "ctrl+shift+space")
        self._hotkey_set = set()
        for key in hotkey_str.lower().split("+"):
            key = key.strip()
            if key == "ctrl":
                self._hotkey_set.add(keyboard.Key.ctrl_l)
            elif key == "shift":
                self._hotkey_set.add(keyboard.Key.shift_l)
            elif key == "alt":
                self._hotkey_set.add(keyboard.Key.alt_l)
            elif key == "space":
                self._hotkey_set.add(keyboard.Key.space)
            else:
                self._hotkey_set.add(keyboard.KeyCode.from_char(key))
        self._pressed = set()

    def start(self):
        self._listener = keyboard.Listener(
            on_press=self._on_press,
            on_release=self._on_release,
        )
        self._listener.start()

    def stop(self):
        if self._listener:
            self._listener.stop()

    def _on_press(self, key):
        self._pressed.add(key)
        if self._hotkey_set.issubset(self._pressed):
            self.on_toggle()
            self._pressed.clear()

    def _on_release(self, key):
        self._pressed.discard(key)
