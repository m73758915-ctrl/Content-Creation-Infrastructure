#!/usr/bin/env bash
# حرق ملف ترجمة SRT على الفيديو.
# الاستخدام:  bash burn_subtitles.sh video.mp4 subs.srt final.mp4
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "الاستخدام: bash burn_subtitles.sh <فيديو> <ملف.srt> <فيديو_الخرج>"
  exit 1
fi

VIDEO="$1"
SUBS="$2"
OUT="$3"

for f in "$VIDEO" "$SUBS"; do
  if [ ! -f "$f" ]; then
    echo "الملف غير موجود: $f"
    exit 1
  fi
done

# مسار الترجمة داخل الفلتر يحتاج هروباً بسيطاً
ESCAPED=$(printf '%s' "$SUBS" | sed 's/:/\\:/g')

ffmpeg -y -i "$VIDEO" \
  -vf "subtitles=${ESCAPED}:force_style='FontName=Arial,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=45'" \
  -c:v libx264 -crf 20 -preset medium -c:a copy \
  "$OUT"

echo "تم: $OUT"
echo "افتح أول دقيقة وتحقق أن النص لا يغطي وجوه المتحدثين."
