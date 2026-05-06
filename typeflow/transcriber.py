"""STT 模块 — faster-whisper 中文识别"""
import numpy as np
from faster_whisper import WhisperModel
from .settings import get_config


class Transcriber:
    def __init__(self):
        config = get_config()
        model_size = config["model_size"]
        device = config["device"]
        if device == "auto":
            try:
                import torch
                device = "cuda" if torch.cuda.is_available() else "cpu"
            except ImportError:
                device = "cpu"
        compute_type = "float16" if device == "cuda" else "int8"
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)
        self.language = config["language"]

    def transcribe(self, audio: np.ndarray) -> str:
        """转录音频为文本"""
        if len(audio) == 0:
            return ""
        segments, info = self.model.transcribe(
            audio.flatten(),
            language=self.language,
            beam_size=5,
            vad_filter=True,
        )
        text = "".join(seg.text for seg in segments)
        return text.strip()
