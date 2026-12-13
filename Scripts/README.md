# Scripts: الفكرة والبحث والكتابة

هذا المجلد يخص المرحلة الأولى: من لا شيء إلى سكريبت مكتوب.

## ما فيه

| الملف | وظيفته |
| --- | --- |
| `templates/01_idea_prompt.md` | قالب أسئلة جاهز لتوليد عشر أفكار لفيديو |
| `templates/02_research_prompt.md` | قالب بحث: يخرج لك خطة مصادر ونقاط تحقق |
| `templates/03_script_prompt.md` | قالب كتابة السكريبت بمقاطع ومدة لكل مقطع |
| `generate_script.py` | سكربت يرسل الفكرة إلى Ollama ويرجع سكريبت جاهز في ملف |

## الأدوات

| الأداة | الرخصة | الرابط |
| --- | --- | --- |
| Ollama | MIT | https://github.com/ollama/ollama |
| llama.cpp | MIT | https://github.com/ggml-org/llama.cpp |
| Transformers | Apache-2.0 | https://github.com/huggingface/transformers |
| LangChain | MIT | https://github.com/langchain-ai/langchain |
| SearXNG | AGPL-3.0 | https://github.com/searxng/searxng |

## التثبيت

Ollama: نزّل المثبّت من https://ollama.com/download ثم شغّل نموذجاً مرة واحدة:

```bash
ollama pull qwen2.5:7b
```

النموذج ينزل مرة واحدة ويبقى على جهازك. بعدها يعمل بلا إنترنت.

## الاستخدام

```bash
python generate_script.py --topic "كيف تذاكر للامتحان في أسبوع" --minutes 6 --out script.md
```

السكربت يتكلم مع Ollama على العنوان المحلي `http://localhost:11434`، فلا يحتاج مفتاحاً ولا حساباً.

## ملاحظة صريحة

النموذج المحلي أضعف من النماذج المدفوعة في الكتابة الطويلة. استخدمه للمسودة الأولى والأفكار، ثم حرّر بنفسك. القوالب في `templates` تعطيك بنية جاهزة، وهي أهم من النص نفسه.
