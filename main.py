"""TypeFlow 中文版 — 入口"""
import sys
import threading
import time
from typeflow.settings import get_config
from typeflow.recorder import Recorder
from typeflow.transcriber import Transcriber
from typeflow.formatter import format_text
from typeflow.translator import translate
from typeflow.llm_polish import polish
from typeflow.inserter import insert_text
from typeflow.hotkey import HotkeyManager
from typeflow.ui import TrayUI


class TypeFlowApp:
    def __init__(self):
        self.recorder = Recorder()
        self.transcriber = Transcriber()
        self._running = True

    def toggle_recording(self):
        if self.recorder.is_recording():
            self._stop_and_process()
        else:
            self._start_recording()

    def _start_recording(self):
        self.tray.set_recording(True)
        self.recorder.start()
        # 监控静默自动停止
        threading.Thread(target=self._watch_silence, daemon=True).start()

    def _watch_silence(self):
        while self.recorder.is_recording():
            time.sleep(0.1)
        # 静默停止后自动处理
        if self._running:
            self._process_audio()

    def _stop_and_process(self):
        audio = self.recorder.stop()
        self.tray.set_recording(False)
        if len(audio) > 0:
            threading.Thread(target=self._process, args=(audio,), daemon=True).start()

    def _process_audio(self):
        audio = self.recorder.stop()
        self.tray.set_recording(False)
        if len(audio) > 0:
            self._process(audio)

    def _process(self, audio):
        """完整处理流程：STT → 格式化 → 翻译 → 润色 → 插入"""
        text = self.transcriber.transcribe(audio)
        if not text:
            return
        text = format_text(text)
        text = translate(text)
        text = polish(text)
        insert_text(text)

    def quit(self):
        self._running = False
        self.tray.stop()
        sys.exit(0)

    def run(self):
        self.tray = TrayUI(on_quit=self.quit, on_toggle=self.toggle_recording)
        self.hotkey = HotkeyManager(on_toggle=self.toggle_recording)
        self.tray.start()
        self.hotkey.start()
        print("TypeFlow 中文版已启动 — Ctrl+Shift+Space 开始/停止录音")
        try:
            while self._running:
                time.sleep(0.5)
        except KeyboardInterrupt:
            self.quit()


if __name__ == "__main__":
    app = TypeFlowApp()
    app.run()
