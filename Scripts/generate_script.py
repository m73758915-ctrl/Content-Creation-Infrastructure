#!/usr/bin/env python3
"""يولّد سكريبت فيديو من فكرة، باستخدام Ollama المحلي.

الاستخدام:
    python generate_script.py --topic "فكرة الفيديو" --minutes 6 --out script.md

لا يحتاج أي مفتاح أو حساب. يحتاج فقط أن يكون Ollama مثبتاً ويعمل على جهازك.
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"

PROMPT = """أنت كاتب سكريبتات عربية قصيرة وواضحة.
اكتب سكريبت فيديو عن الموضوع التالي: {topic}
المدة المستهدفة: {minutes} دقائق تقريباً.

القواعد:
- ابدأ بجملة أولى تجذب المشاهد في أول خمس ثوان.
- قسّم السكريبت إلى مقاطع، واكتب أمام كل مقطع مدته بالثواني.
- لغة عربية بسيطة، جمل قصيرة، بلا مبالغة وبلا حشو.
- اذكر في كل مقطع ما يُعرض على الشاشة في سطر منفصل.
- اختم بجملة ختامية هادئة، ثم دعوة واحدة فقط لفعل شيء.
"""


def ask_ollama(prompt: str, model: str) -> str:
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data.get("response", "").strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="توليد سكريبت فيديو عبر Ollama المحلي")
    parser.add_argument("--topic", required=True, help="فكرة الفيديو")
    parser.add_argument("--minutes", type=int, default=5, help="مدة الفيديو بالدقائق")
    parser.add_argument("--model", default="qwen2.5:7b", help="اسم النموذج في Ollama")
    parser.add_argument("--out", default="script.md", help="ملف الخرج")
    args = parser.parse_args()

    prompt = PROMPT.format(topic=args.topic, minutes=args.minutes)
    try:
        text = ask_ollama(prompt, args.model)
    except urllib.error.URLError:
        sys.exit(
            "تعذر الاتصال بـ Ollama. تأكد أنه مثبت ويعمل، ثم جرّب: ollama pull qwen2.5:7b"
        )

    if not text:
        sys.exit("رجع النموذج نصاً فارغاً. جرّب نموذجاً آخر عبر --model.")

    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(f"# سكريبت: {args.topic}\n\n")
        handle.write(f"المدة المستهدفة: {args.minutes} دقائق\n\n")
        handle.write(text)
        handle.write("\n")

    print(f"تم الحفظ في {args.out}")
    print("اقرأه بصوت عالٍ قبل التسجيل. الجملة التي تتعب في قراءتها تُحذف.")


if __name__ == "__main__":
    main()
