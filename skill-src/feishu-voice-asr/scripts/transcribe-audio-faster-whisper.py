#!/home/node/clawd/.venv-stt/bin/python
import json
import os
import sys
from pathlib import Path

VENDOR = Path('/home/node/clawd/vendor/faster-whisper')
if str(VENDOR) not in sys.path:
    sys.path.insert(0, str(VENDOR))

from faster_whisper import WhisperModel  # noqa: E402


def main():
    if len(sys.argv) < 2:
        print("Usage: transcribe-audio-faster-whisper.py <audio_path> [model_size] [language]", file=sys.stderr)
        sys.exit(2)

    audio_path = Path(sys.argv[1]).expanduser().resolve()
    model_size = sys.argv[2] if len(sys.argv) >= 3 else os.environ.get('FW_MODEL', 'small')
    language = sys.argv[3] if len(sys.argv) >= 4 else os.environ.get('FW_LANG', 'zh')
    local_model_dir = os.environ.get('FW_LOCAL_MODEL_DIR', '/lzcapp/document/fzj/openclaw/offline-wheels/faster-whisper-small')

    if not audio_path.exists():
        print(f"Audio file not found: {audio_path}", file=sys.stderr)
        sys.exit(2)

    model_source = local_model_dir if Path(local_model_dir).exists() else model_size
    model = WhisperModel(model_source, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(audio_path), language=language, vad_filter=True)

    items = []
    text_parts = []
    for seg in segments:
        items.append({
            "start": round(seg.start, 3),
            "end": round(seg.end, 3),
            "text": seg.text.strip(),
        })
        if seg.text.strip():
            text_parts.append(seg.text.strip())

    result = {
        "audio_path": str(audio_path),
        "model_size": model_size,
        "model_source": str(model_source),
        "language": language,
        "detected_language": getattr(info, 'language', None),
        "duration": getattr(info, 'duration', None),
        "text": " ".join(text_parts).strip(),
        "segments": items,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
