#!/usr/bin/env bash
# حذف الصمت تلقائياً من تسجيل طويل.
# التثبيت مرة واحدة:  pip install auto-editor
# الاستخدام:  bash cut_silence.sh raw.mp4 cut.mp4
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash cut_silence.sh <فيديو_الدخل> <فيديو_الخرج>"
  exit 1
fi

if ! command -v auto-editor >/dev/null 2>&1; then
  echo "auto-editor غير مثبت. جرّب:  pip install auto-editor"
  exit 1
fi

# 0.04 حد الصوت: ارفعه إلى 0.06 إن بقي الصمت، وأنزله إلى 0.03 إن قطع كلاماً
auto-editor "$1" --edit "audio:threshold=0.04" --output "$2"

echo "تم: $2"
echo "اسمع أول دقيقتين. إن اختفت أنفاس الكلام، أعد التشغيل بحد أخفض."
