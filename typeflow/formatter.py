"""中文格式化 — 标点插入、分段、词典替换"""
import re
from .settings import get_config

# 语音标点映射
PUNCTUATION_MAP = {
    "句号": "。",
    "逗号": "，",
    "问号": "？",
    "感叹号": "！",
    "冒号": "：",
    "分号": "；",
    "换行": "\n",
    "新段落": "\n\n",
    "空格": " ",
    "Tab": "\t",
    "顿号": "、",
    "省略号": "……",
    "破折号": "——",
    "左括号": "（",
    "右括号": "）",
    "引号": """,
    "右引号": """,
}


def apply_punctuation(text: str) -> str:
    """将语音中的标点指令替换为实际标点"""
    for word, punct in PUNCTUATION_MAP.items():
        text = text.replace(word, punct)
    return text


def apply_lexicon(text: str, lexicon: dict) -> str:
    """自定义词典替换"""
    for src, dst in lexicon.items():
        text = text.replace(src, dst)
    return text


def format_normal(text: str) -> str:
    """普通模式"""
    return text


def format_email(text: str) -> str:
    """邮件模式 — 首行加称呼，末尾加签名"""
    lines = text.strip().split("\n", 1)
    if len(lines) == 1:
        return f"您好，\n\n{text}\n\n此致\n敬礼"
    return text


def format_code(text: str) -> str:
    """代码模式 — 保留缩进指令"""
    return text


def format_chat(text: str) -> str:
    """聊天模式 — 口语化，不加标点"""
    # 移除多余标点，保持口语风格
    text = re.sub(r"[。！？]$", "", text)
    return text


FORMATTERS = {
    "normal": format_normal,
    "email": format_email,
    "code": format_code,
    "chat": format_chat,
}


def format_text(text: str) -> str:
    """完整格式化流程"""
    config = get_config()
    text = apply_punctuation(text)
    text = apply_lexicon(text, config.get("lexicon", {}))
    mode = config.get("output_mode", "normal")
    formatter = FORMATTERS.get(mode, format_normal)
    return formatter(text)
