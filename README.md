# TypeFlow 中文版 🎙️

全局快捷键语音听写工具，faster-whisper 本地识别，中文标点自动格式化，支持多语言翻译。

[English](#english) | [中文](#中文)

---

## 中文

### ✨ 特性

- **中文优先** — 默认中文识别，支持中英混合
- **全局快捷键** — Ctrl+Shift+Space 随时启动/停止录音
- **中文标点** — 说"句号""逗号"自动转为中文标点
- **静默自动停止** — 不说话自动结束录音
- **多语言翻译** — 中→英、英→中、中→日、自动检测
- **LLM 润色** — 可选 GPT 后处理，修正同音字错误
- **跨平台** — Windows + macOS
- **系统托盘** — 录音状态指示，最小化运行

### 📦 安装

```bash
pip install -r requirements.txt
```

GPU 加速（可选）：
```bash
pip install torch --index-url https://download.pytorch.org/whl/cu118
```

### 🚀 使用

```bash
python main.py
```

- `Ctrl+Shift+Space` — 开始录音
- 再按一次或静默 3 秒 — 停止并插入文本

### 🗣️ 语音标点

说出以下词语会自动替换为对应标点：

| 说 | 得到 |
|---|---|
| 句号 | 。 |
| 逗号 | ， |
| 问号 | ？ |
| 感叹号 | ！ |
| 冒号 | ： |
| 分号 | ； |
| 换行 | ↵ |
| 新段落 | ↵↵ |

### 🌐 多语言翻译

在 `config.json` 中设置 `translation_mode`：

| 模式 | 说明 |
|---|---|
| `off` | 不翻译（默认） |
| `zh_to_en` | 中文翻译为英文 |
| `en_to_zh` | 英文翻译为中文 |
| `zh_to_ja` | 中文翻译为日文 |
| `auto` | 自动检测语言，翻译到 `translation_target` |

翻译引擎优先使用本地模型（Helsinki-NLP/opus-mt），下载失败时 fallback 到 LLM API。

### ⚙️ 配置

编辑 `config.json`：

```json
{
  "model_size": "small",         // whisper 模型: small/medium/large
  "language": "zh",              // 识别语言
  "output_mode": "normal",       // normal/email/code/chat
  "translation_mode": "off",     // off/zh_to_en/en_to_zh/zh_to_ja/auto
  "translation_target": "en",    // auto 模式的目标语言
  "hotkey": "ctrl+shift+space",  // 全局快捷键
  "silence_timeout": 3.0,        // 静默超时（秒）
  "llm_polish": false,           // LLM 润色开关
  "lexicon": {}                  // 自定义词典
}
```

### 🆚 与原版 TypeFlow 对比

| 特性 | TypeFlow | TypeFlow 中文版 |
|---|---|---|
| 中文标点 | ❌ | ✅ |
| 多语言翻译 | ❌ | ✅ |
| 跨平台 | Windows | Windows + macOS |
| UI | PyQt | 系统托盘（轻量） |
| 拼音纠错 | ❌ | ✅（LLM） |

---

## English

### Features

- **Chinese-first** STT with faster-whisper
- **Global hotkey** — Ctrl+Shift+Space to start/stop
- **Chinese punctuation** — voice commands → punctuation marks
- **Multi-language translation** — zh↔en, zh→ja, auto-detect
- **Silence detection** — auto-stop recording
- **LLM polish** — optional GPT post-processing
- **Cross-platform** — Windows + macOS
- **System tray** — minimal UI with recording indicator

### Quick Start

```bash
pip install -r requirements.txt
python main.py
```

### Translation Modes

Set `translation_mode` in `config.json`:
- `off` — no translation (default)
- `zh_to_en` — Chinese → English
- `en_to_zh` — English → Chinese
- `zh_to_ja` — Chinese → Japanese
- `auto` — auto-detect source, translate to `translation_target`

Uses Helsinki-NLP/opus-mt locally, falls back to LLM API if unavailable.

### License

MIT
