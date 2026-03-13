---
name: feishu-voice-asr
description: Transcribe Feishu voice/audio messages into text using local faster-whisper. Use when the user sends a Feishu voice message, asks to convert Feishu audio to text, or wants to turn local audio into Chinese text for further analysis.
---

# Feishu Voice ASR

Use this skill to convert Feishu voice or audio files into text with local `faster-whisper`.

## Workflow

1. Download the Feishu audio file to local disk.
2. Run the bundled transcription script.
3. Return JSON/text output for downstream reasoning, summarization, or task execution.

## Important Notes

- This workflow is fully local after the audio file is downloaded.
- The installed ASR runtime lives in `/home/node/clawd/vendor/faster-whisper`.
- The local offline model directory is:
  `/lzcapp/document/fzj/openclaw/offline-wheels/faster-whisper-small`
- The script defaults to Chinese (`zh`) and CPU `int8` inference.

## Quick Start

Transcribe a local audio file:

```bash
{baseDir}/scripts/transcribe-audio-faster-whisper.py /path/to/audio.wav
```

Specify model alias and language explicitly:

```bash
{baseDir}/scripts/transcribe-audio-faster-whisper.py /path/to/audio.wav small zh
```

## Feishu Resource Step

For Feishu voice/audio messages, first download the message resource to local disk, then pass the saved file path into the script.

- If the audio comes from the current Feishu conversation context, prefer the Feishu bot resource fetch tool.
- If it comes from user-scoped Feishu history/search APIs, use the user-scoped resource fetch tool.

## Output

The script returns JSON with:

- `text`: merged transcription text
- `segments`: timestamped segments
- `detected_language`
- `audio_path`
- `model_source`

## Scripts

### `scripts/transcribe-audio-faster-whisper.py`
Main local transcription entrypoint.
