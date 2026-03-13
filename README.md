# feishu-voice-asr

[中文](#中文说明) | [English](#english)

---

## 中文说明

一个将 **Feishu / 飞书语音消息** 或本地音频文件转换为文字的 OpenClaw Skill。

> 已验证链路：**Feishu 音频 / 本地音频 → 本地 `faster-whisper` → 中文文本输出**

### 功能特点

- 将飞书语音消息转写为中文文本
- 支持本地音频文件转写
- 支持返回整段文本与时间戳分段
- 使用本地离线模型，避免在线模型下载依赖

### 适用场景

本 Skill 适用于以下场景：

- 将飞书语音消息转换为文字
- 将本地录音、语音片段转写为中文
- 将语音输入接入 OpenClaw 的理解与执行链路
- 为后续的知识库、RAG、任务整理提供文字输入

### 工作原理

当前采用的稳定实现链路：

1. 接收飞书语音消息或本地音频文件
2. 使用本地离线 **`faster-whisper`** 运行时进行识别
3. 通过本地离线模型输出中文转写结果
4. 返回 JSON，包括完整文本、检测语言、时长与分段时间戳

#### 采用该方案的原因

在当前环境中，在线模型下载容易受网络波动影响，因此这里采用：

- 本地离线 wheel 安装
- 本地离线模型目录加载
- CPU `int8` 推理

这样更稳定，也更适合长期自动化使用。

### 仓库结构

```text
feishu-voice-asr/
├── README.md
├── releases/
│   └── feishu-voice-asr.skill
└── skill-src/
    └── feishu-voice-asr/
        ├── SKILL.md
        ├── scripts/
        │   └── transcribe-audio-faster-whisper.py
        └── references/
            └── implementation.md
```

### 环境要求

#### 1. 已安装 OpenClaw
本 Skill 运行于 OpenClaw 环境。

#### 2. 已启用 Feishu 官方插件（用于飞书消息场景）
需要满足以下条件：
- 已安装 `feishu-openclaw-plugin`
- 已完成用户授权或具备可读取当前飞书音频资源的上下文

#### 3. 已准备本地 `faster-whisper` 运行时
当前验证通过的运行时目录为：

```bash
/home/node/clawd/vendor/faster-whisper
```

#### 4. 已准备本地离线模型
当前验证通过的模型目录为：

```bash
/lzcapp/document/fzj/openclaw/offline-wheels/faster-whisper-small
```

#### 5. 依赖兼容性
当前环境验证通过的关键组合：

- `faster-whisper`：✅
- `onnxruntime 1.16.3`：✅
- `numpy 1.26.4`：✅

### 安装

可通过以下两种方式获取：

#### 1. GitHub 仓库源码
用于查看实现、二次修改与重新打包。

#### 2. GitHub Releases
用于下载打包后的 Skill 文件：
- `feishu-voice-asr.skill`

### 使用方法

核心脚本：

```bash
skill-src/feishu-voice-asr/scripts/transcribe-audio-faster-whisper.py <audio_path>
```

也可以显式指定模型别名和语言：

```bash
skill-src/feishu-voice-asr/scripts/transcribe-audio-faster-whisper.py <audio_path> small zh
```

#### 示例

```bash
skill-src/feishu-voice-asr/scripts/transcribe-audio-faster-whisper.py /path/to/audio.wav
```

脚本执行后将输出 JSON，包含：
- `text`：整段转写结果
- `segments`：按时间分段的文本
- `detected_language`：识别语言
- `duration`：音频时长
- `model_source`：实际使用的模型目录或模型别名

### Feishu 场景说明

对于飞书语音消息，推荐流程为：

1. 先将飞书音频资源下载到本地文件
2. 再将本地文件路径传给转写脚本
3. 将转写结果交给 OpenClaw 做后续理解、总结或任务处理

### 重新打包

修改 Skill 内容后，可使用以下命令重新打包：

```bash
python3 /app/npm-global/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py skill-src/feishu-voice-asr releases
```

### 验证状态

当前已验证：

- 本地 `faster-whisper` 离线安装：✅
- 本地离线模型加载：✅
- 本地音频转写：✅
- 飞书语音消息端到端转写：✅
- Skill 结构校验：✅

### 可扩展方向

- 将语音转写结果自动接入任务执行链路
- 将语音转写结果自动整理为知识库内容
- 增加更大模型或多语言模型支持
- 结合 `feishu-voice-reply` 形成飞书语音输入 / 输出闭环

### 总结

`feishu-voice-asr` 提供了一条稳定的 OpenClaw 工作流，用于将飞书语音消息或本地音频转换为中文文本。

[Back to top](#feishu-voice-asr)

---

## English

An OpenClaw skill for converting **Feishu voice messages** or local audio files into text.

> Verified pipeline: **Feishu audio / local audio → local `faster-whisper` → Chinese text output**

### Features

- Transcribes Feishu voice messages into Chinese text
- Supports local audio file transcription
- Returns both merged text and timestamped segments
- Uses a local offline model to avoid runtime download dependency

### Use cases

This skill is intended for scenarios such as:

- converting Feishu voice messages into text
- transcribing local recordings or short audio clips into Chinese
- feeding voice input into OpenClaw understanding/execution workflows
- preparing text input for knowledge base, RAG, or task organization

### How it works

Current stable implementation path:

1. Receive a Feishu voice message or local audio file
2. Run local **`faster-whisper`** inference
3. Load a local offline model for transcription
4. Return JSON containing merged text, detected language, duration, and timestamped segments

#### Why this approach?

In this environment, online model downloads are sensitive to network instability. This skill therefore uses:

- local offline wheel installation
- local offline model directory loading
- CPU `int8` inference

This is more stable and better suited for long-term automation.

### Repository layout

```text
feishu-voice-asr/
├── README.md
├── releases/
│   └── feishu-voice-asr.skill
└── skill-src/
    └── feishu-voice-asr/
        ├── SKILL.md
        ├── scripts/
        │   └── transcribe-audio-faster-whisper.py
        └── references/
            └── implementation.md
```

### Requirements

#### 1. OpenClaw installed
This skill runs inside an OpenClaw environment.

#### 2. Feishu official plugin enabled (for Feishu message workflows)
The following are required:
- `feishu-openclaw-plugin`
- completed authorization or access to the current Feishu audio resource context

#### 3. Local `faster-whisper` runtime prepared
Verified runtime directory:

```bash
/home/node/clawd/vendor/faster-whisper
```

#### 4. Local offline model prepared
Verified model directory:

```bash
/lzcapp/document/fzj/openclaw/offline-wheels/faster-whisper-small
```

#### 5. Dependency compatibility
Verified working combination in this environment:

- `faster-whisper`: ✅
- `onnxruntime 1.16.3`: ✅
- `numpy 1.26.4`: ✅

### Installation

The skill can be obtained in two forms:

#### 1. GitHub source repository
For browsing the implementation, modifying the skill, and repackaging it.

#### 2. GitHub Releases
For downloading the packaged skill file:
- `feishu-voice-asr.skill`

### Usage

Main script:

```bash
skill-src/feishu-voice-asr/scripts/transcribe-audio-faster-whisper.py <audio_path>
```

You can also specify model alias and language explicitly:

```bash
skill-src/feishu-voice-asr/scripts/transcribe-audio-faster-whisper.py <audio_path> small zh
```

#### Example

```bash
skill-src/feishu-voice-asr/scripts/transcribe-audio-faster-whisper.py /path/to/audio.wav
```

The script returns JSON with:
- `text`: merged transcription result
- `segments`: timestamped segments
- `detected_language`: detected language
- `duration`: audio duration
- `model_source`: actual local model path or model alias used

### Feishu workflow note

For Feishu voice messages, the recommended flow is:

1. Download the Feishu audio resource to a local file
2. Pass the local file path into the transcription script
3. Feed the transcription result into OpenClaw for downstream understanding, summarization, or task handling

### Repackaging

After modifying the skill, rebuild the package with:

```bash
python3 /app/npm-global/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py skill-src/feishu-voice-asr releases
```

### Verification status

Currently verified:

- local offline `faster-whisper` installation: ✅
- local offline model loading: ✅
- local audio transcription: ✅
- end-to-end Feishu voice transcription: ✅
- skill structure validation: ✅

### Possible extensions

- Automatically feed transcription results into task execution workflows
- Automatically store transcription results into a knowledge base
- Support larger or multilingual models
- Combine with `feishu-voice-reply` to build a Feishu voice input/output loop

### Summary

`feishu-voice-asr` provides a stable OpenClaw workflow for converting Feishu voice messages or local audio files into Chinese text.

[返回中文](#中文说明)
