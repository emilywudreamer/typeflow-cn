"""翻译模块 — 本地模型优先，LLM API fallback"""
import re
from .settings import get_config

# Helsinki-NLP 模型映射
MODEL_MAP = {
    "zh_to_en": "Helsinki-NLP/opus-mt-zh-en",
    "en_to_zh": "Helsinki-NLP/opus-mt-en-zh",
    "zh_to_ja": "Helsinki-NLP/opus-mt-zh-jap",
}

_pipelines = {}


def _get_pipeline(mode: str):
    """懒加载翻译 pipeline"""
    if mode in _pipelines:
        return _pipelines[mode]
    model_name = MODEL_MAP.get(mode)
    if not model_name:
        return None
    try:
        from transformers import pipeline
        pipe = pipeline("translation", model=model_name)
        _pipelines[mode] = pipe
        return pipe
    except Exception:
        return None


def _detect_language(text: str) -> str:
    """简单语言检测：中文字符占比判断"""
    zh_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    total = len(text.strip()) or 1
    return "zh" if zh_chars / total > 0.3 else "en"


def _translate_local(text: str, mode: str) -> str | None:
    """用本地 Helsinki-NLP 模型翻译"""
    pipe = _get_pipeline(mode)
    if pipe is None:
        return None
    try:
        result = pipe(text, max_length=512)
        return result[0]["translation_text"]
    except Exception:
        return None


def _translate_llm(text: str, source: str, target: str) -> str | None:
    """用 LLM API fallback 翻译"""
    config = get_config()
    api_url = config.get("llm_api_url")
    api_key = config.get("llm_api_key")
    if not api_url:
        return None
    try:
        import requests
        lang_names = {"zh": "Chinese", "en": "English", "ja": "Japanese"}
        prompt = f"Translate the following from {lang_names.get(source, source)} to {lang_names.get(target, target)}. Output only the translation:\n\n{text}"
        resp = requests.post(
            api_url,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"model": "gpt-4o-mini", "messages": [{"role": "user", "content": prompt}]},
            timeout=10,
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return None


def translate(text: str) -> str:
    """根据配置翻译文本。在 formatter 之后、inserter 之前调用。"""
    config = get_config()
    mode = config.get("translation_mode", "off")
    if mode == "off" or not text.strip():
        return text

    # auto 模式：检测语言，翻译到 translation_target
    if mode == "auto":
        detected = _detect_language(text)
        target = config.get("translation_target", "en")
        if detected == target:
            return text  # 已经是目标语言
        mode = f"{detected}_to_{target}"

    # 先尝试本地模型
    result = _translate_local(text, mode)
    if result:
        return result

    # Fallback LLM
    parts = mode.split("_to_")
    if len(parts) == 2:
        result = _translate_llm(text, parts[0], parts[1])
        if result:
            return result

    # 翻译失败，返回原文
    return text
