#!/usr/bin/env bash
# يخرج نسخة عمودية 1080×1920 للريلز والشورتس، بخلفية مموّهة بدل الأشرطة السوداء.
# الاستخدام:  bash export_vertical.sh horizontal.mp4 vertical.mp4
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash export_vertical.sh <فيديو_أفقي> <فيديو_عمودي>"
  exit 1
fi

ffmpeg -y -i "$1" -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:3[bg];\
[0:v]scale=1080:-2[fg];\
[bg][fg]overlay=(W-w)/2:(H-h)/2" \
  -c:v libx264 -crf 20 -preset medium -c:a copy "$2"

echo "تم: $2"
echo "هذه النسخة للنشر العمودي. للفيديو الأفقي الأصلي اتركه كما هو."
