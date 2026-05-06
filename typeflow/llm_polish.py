"""LLM 后处理（可选）— 润色、纠错"""
from .settings import get_config


def polish(text: str) -> str:
    """用 LLM 润色文本（拼音纠错、语句通顺化）"""
    config = get_config()
    if not config.get("llm_polish"):
        return text
    api_url = config.get("llm_api_url")
    api_key = config.get("llm_api_key")
    if not api_url:
        return text
    try:
        import requests
        prompt = (
            "请修正以下语音转文字的文本，修复同音字错误，使语句通顺自然，"
            "保持原意不变，不要添加内容：\n\n" + text
        )
        resp = requests.post(
            api_url,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"model": "gpt-4o-mini", "messages": [{"role": "user", "content": prompt}]},
            timeout=10,
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return text
