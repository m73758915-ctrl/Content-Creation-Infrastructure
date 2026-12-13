#!/usr/bin/env bash
# حذف خلفية صورة واحدة.
# التثبيت مرة واحدة:  pip install "rembg[cli]"
# الاستخدام:  bash remove_bg.sh input.jpg output.png
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash remove_bg.sh <صورة_الدخل> <صورة_الخرج.png>"
  exit 1
fi

if ! command -v rembg >/dev/null 2>&1; then
  echo "rembg غير مثبت. جرّب:  pip install \"rembg[cli]\""
  exit 1
fi

rembg i "$1" "$2"
echo "تم: $2"
echo "الملف PNG بخلفية شفافة. للفيديو استخدم backgroundremover من مستودعه على GitHub."
