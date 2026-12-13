#!/usr/bin/env bash
# تنظيف تسجيل صوتي: حذف الترددات المنخفضة، تقليل همهمة الخلفية، وضبط المستوى.
# الاستخدام:  bash clean_audio.sh raw.wav clean.wav
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash clean_audio.sh <ملف_الدخل> <ملف_الخرج>"
  exit 1
fi

IN="$1"
OUT="$2"

if [ ! -f "$IN" ]; then
  echo "الملف غير موجود: $IN"
  exit 1
fi

ffmpeg -y -i "$IN" \
  -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 \
  "$OUT"

echo "تم: $OUT"
echo "المستوى المضبوط -16 LUFS مناسب ليوتيوب والبودكاست."
