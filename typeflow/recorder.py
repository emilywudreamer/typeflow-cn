"""录音模块 — sounddevice + VAD 静默检测"""
import numpy as np
import sounddevice as sd
import threading
import time
from .settings import get_config


class Recorder:
    def __init__(self):
        config = get_config()
        self.sample_rate = config["sample_rate"]
        self.vad_threshold = config["vad_threshold"]
        self.silence_timeout = config["silence_timeout"]
        self._frames = []
        self._recording = False
        self._stream = None
        self._lock = threading.Lock()
        self._silence_start = None

    def start(self):
        """开始录音"""
        self._frames = []
        self._recording = True
        self._silence_start = None
        self._stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            callback=self._callback,
        )
        self._stream.start()

    def stop(self) -> np.ndarray:
        """停止录音，返回音频数据"""
        self._recording = False
        if self._stream:
            self._stream.stop()
            self._stream.close()
            self._stream = None
        with self._lock:
            if self._frames:
                return np.concatenate(self._frames, axis=0)
            return np.array([], dtype="float32")

    def is_recording(self) -> bool:
        return self._recording

    def _callback(self, indata, frames, time_info, status):
        if not self._recording:
            return
        with self._lock:
            self._frames.append(indata.copy())

        # VAD: 静默检测
        volume = np.abs(indata).mean()
        if volume < self.vad_threshold:
            if self._silence_start is None:
                self._silence_start = time.time()
            elif time.time() - self._silence_start > self.silence_timeout:
                self._recording = False
        else:
            self._silence_start = None
