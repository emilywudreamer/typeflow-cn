"""配置管理"""
import json
from pathlib import Path

DEFAULT_CONFIG = {
    "model_size": "small",
    "language": "zh",
    "device": "auto",
    "output_mode": "normal",
    "translation_mode": "off",
    "translation_target": "en",
    "hotkey": "ctrl+shift+space",
    "silence_timeout": 3.0,
    "sample_rate": 16000,
    "vad_threshold": 0.02,
    "llm_polish": False,
    "llm_api_url": "",
    "llm_api_key": "",
    "lexicon": {},
}

CONFIG_PATH = Path(__file__).parent.parent / "config.json"


def load_config() -> dict:
    config = DEFAULT_CONFIG.copy()
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            config.update(json.load(f))
    return config


def save_config(config: dict):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


# Singleton
_config = None


def get_config() -> dict:
    global _config
    if _config is None:
        _config = load_config()
    return _config


def reload_config() -> dict:
    global _config
    _config = load_config()
    return _config
