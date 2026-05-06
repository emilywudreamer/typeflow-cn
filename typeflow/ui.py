"""系统托盘 UI — pystray"""
import threading
from PIL import Image, ImageDraw
import pystray


def _create_icon(recording: bool = False) -> Image.Image:
    """生成托盘图标"""
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    color = (255, 60, 60) if recording else (100, 180, 255)
    draw.ellipse([8, 8, 56, 56], fill=color)
    # 麦克风简笔
    draw.rectangle([26, 16, 38, 38], fill="white")
    draw.arc([22, 28, 42, 48], 0, 180, fill="white", width=2)
    draw.line([32, 48, 32, 56], fill="white", width=2)
    return img


class TrayUI:
    def __init__(self, on_quit, on_toggle):
        self.on_quit = on_quit
        self.on_toggle = on_toggle
        self._icon = None
        self._recording = False

    def start(self):
        menu = pystray.Menu(
            pystray.MenuItem("录音 (快捷键)", self._toggle),
            pystray.MenuItem("退出", self._quit),
        )
        self._icon = pystray.Icon(
            "TypeFlow-CN",
            _create_icon(False),
            "TypeFlow 中文版",
            menu,
        )
        threading.Thread(target=self._icon.run, daemon=True).start()

    def set_recording(self, recording: bool):
        self._recording = recording
        if self._icon:
            self._icon.icon = _create_icon(recording)

    def stop(self):
        if self._icon:
            self._icon.stop()

    def _toggle(self, icon, item):
        self.on_toggle()

    def _quit(self, icon, item):
        self.on_quit()
