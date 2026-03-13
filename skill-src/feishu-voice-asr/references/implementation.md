# Feishu Voice ASR Implementation

## Runtime layout

- ASR runtime vendor dir: `/home/node/clawd/vendor/faster-whisper`
- Local offline model dir: `/lzcapp/document/fzj/openclaw/offline-wheels/faster-whisper-small`
- Main script: `scripts/transcribe-audio-faster-whisper.py`

## Verified pipeline

1. Receive Feishu audio or local audio file
2. Use local offline `faster-whisper` model
3. Run CPU inference with `int8`
4. Return JSON text + timestamped segments

## Dependency notes

- `onnxruntime 1.16.3` works with `numpy 1.26.4`
- `numpy 2.x` caused runtime import failure in this environment
- Local model loading avoids Hugging Face online download stalls

## Verified sample result

Audio input:
- `/home/node/clawd/voice.wav`

Recognized text:
- `在嗎在嗎`

Feishu voice sample recognized successfully as Chinese text in end-to-end test.
