#!/usr/bin/env python3
"""يفرّغ ملف صوت إلى نص عادي وملف ترجمة SRT، باستخدام faster-whisper.

الاستخدام:
    python transcribe.py --input voice.wav --lang ar --out output

المخرجات: output/voice.txt و output/voice.srt
"""

import argparse
import os
import sys


def format_timestamp(seconds: float) -> str:
    """يحوّل الثواني إلى صيغة SRT: 00:01:23,456"""
    if seconds < 0:
        seconds = 0
    milliseconds = int(round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="تفريغ صوت إلى نص و SRT")
    parser.add_argument("--input", required=True, help="ملف الصوت أو الفيديو")
    parser.add_argument("--model", default="small", help="tiny أو base أو small أو medium أو large-v3")
    parser.add_argument("--lang", default=None, help="لغة الكلام مثل ar أو en، واتركها فارغة للكشف التلقائي")
    parser.add_argument("--out", default="output", help="مجلد الخرج")
    parser.add_argument("--device", default="auto", help="auto أو cpu أو cuda")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        sys.exit(f"الملف غير موجود: {args.input}")

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("ثبّت المكتبة أولاً:  pip install faster-whisper")

    print(f"تحميل النموذج {args.model} ... أول مرة ينزل من الإنترنت ثم يبقى على جهازك")
    model = WhisperModel(args.model, device=args.device, compute_type="int8")

    print("بدأ التفريغ ...")
    segments, info = model.transcribe(
        args.input,
        language=args.lang,
        vad_filter=True,
        beam_size=5,
    )

    os.makedirs(args.out, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.input))[0]
    txt_path = os.path.join(args.out, base + ".txt")
    srt_path = os.path.join(args.out, base + ".srt")

    lines = []
    srt_blocks = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        lines.append(text)
        srt_blocks.append(
            f"{index}\n"
            f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}\n"
            f"{text}\n"
        )

    with open(txt_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    with open(srt_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(srt_blocks))

    print(f"اللغة المكتشفة: {info.language} بثقة {info.language_probability:.0%}")
    print(f"النص: {txt_path}")
    print(f"الترجمة: {srt_path}")
    print("افتح ملف SRT قبل النشر. التوقيت يحتاج نظرة سريعة دائماً.")


if __name__ == "__main__":
    main()
