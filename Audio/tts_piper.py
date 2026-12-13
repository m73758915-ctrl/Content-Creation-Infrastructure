#!/usr/bin/env python3
"""يحوّل ملف نص إلى كلام باستخدام Piper المحلي.

يحتاج Piper مثبتاً:  pip install piper-tts
ويحتاج ملف صوت نموذج .onnx من صفحة Piper على GitHub.

الاستخدام:
    python tts_piper.py --text-file script.txt --model ar_JO-kareem-medium.onnx --out voice.wav
"""

import argparse
import os
import shutil
import subprocess
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="نص إلى كلام عبر Piper")
    parser.add_argument("--text-file", required=True, help="ملف النص")
    parser.add_argument("--model", required=True, help="مسار ملف الصوت .onnx")
    parser.add_argument("--out", default="voice.wav", help="ملف الصوت الناتج")
    parser.add_argument("--speed", default="1.0", help="سرعة الكلام، 1.0 عادية")
    args = parser.parse_args()

    if shutil.which("piper") is None:
        sys.exit("أمر piper غير مثبت. جرّب:  pip install piper-tts")
    if not os.path.exists(args.text_file):
        sys.exit(f"ملف النص غير موجود: {args.text_file}")
    if not os.path.exists(args.model):
        sys.exit(f"ملف الصوت غير موجود: {args.model}")

    with open(args.text_file, "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    if not text:
        sys.exit("ملف النص فارغ.")

    command = [
        "piper",
        "--model", args.model,
        "--output_file", args.out,
        "--length_scale", str(round(1.0 / float(args.speed), 3)),
    ]
    print(f"توليد الصوت إلى {args.out} ...")
    result = subprocess.run(command, input=text.encode("utf-8"))
    if result.returncode != 0:
        sys.exit("فشل Piper. تأكد أن ملف .onnx.json موجود بجانب ملف النموذج.")

    print(f"تم: {args.out}")
    print("اسمع أول عشر ثوان وآخر عشر ثوان قبل أن تدمجه في الفيديو.")


if __name__ == "__main__":
    main()
