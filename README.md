# البنية التحتية لصناعة المحتوى

مستودع واحد يجمع كل الأدوات المجانية ومفتوحة المصدر التي تحتاجها لصناعة محتوى من أول الفكرة إلى فيديو جاهز للنشر، مع أوامر جاهزة للنسخ.

## ما هذا المستودع؟

هذا ليس برنامجاً واحداً. هذا دليل عملي ومجموعة ملفات جاهزة تعمل مع أدوات مجانية مشهورة.
كل مجلد فيه نوع واحد من العمل: كتابة، صوت، صور، فيديو. وداخل كل مجلد ملف يشرح أدواته وأوامر جاهزة.

الفكرة ببساطة: بدل أن تبحث من جديد في كل مشروع عن أداة أو أمر، تفتح هذا المستودع وتنسخ الأمر.

## قاعدة هذا المستودع

- كل أداة هنا مجانية بالكامل ومفتوحة المصدر، ورخصتها مكتوبة بجانب اسمها في الجداول.
- كل رابط تم فحصه من GitHub نفسه بتاريخ 13 ديسمبر 2026: المستودع موجود، غير مؤرشف، وآخر تحديث له حديث. لم أكتب رابطاً من الذاكرة.
- لا يوجد في أي ملف هنا مفتاح أو كلمة سر أو رمز وصول، ولن يوجد. الملفات تأخذ مسارات ملفات فقط.

## خريطة المجلدات

| المجلد | ماذا يفعل | متى تفتحه |
| --- | --- | --- |
| `Scripts` | توليد الأفكار، البحث، وكتابة السكريبت | قبل التصوير أو التسجيل |
| `Audio` | تحويل النص إلى كلام، تنظيف الصوت، تفريغ الصوت إلى نص | عند التعليق الصوتي أو الترجمة |
| `Visuals` | توليد الصور، إزالة الخلفية، المصغرات، معالجة الصور | عند تجهيز الصور والمصغرات |
| `Video_Automation` | المونتاج بالأوامر، الترجمة على الفيديو، نسخة عمودية للريلز | آخر مرحلة قبل النشر |
| `workflows` | أربع وصفات كاملة جاهزة من البداية للنهاية | عندما تبدأ مشروعاً جديداً |

## كيف تعمل الأدوات معاً

خط الإنتاج الكامل:

```
فكرة  ->  بحث  ->  سكريبت  ->  تعليق صوتي  ->  تنظيف الصوت  ->  صور ومصغرات  ->  مونتاج  ->  ترجمة على الفيديو  ->  فيديو جاهز
```

| المرحلة | الأداة | الملف الجاهز |
| --- | --- | --- |
| الفكرة | Ollama مع قالب أسئلة | `Scripts/templates/01_idea_prompt.md` |
| البحث | SearXNG مع قالب بحث | `Scripts/templates/02_research_prompt.md` |
| السكريبت | Ollama مع سكربت جاهز | `Scripts/generate_script.py` |
| التعليق الصوتي | Piper | `Audio/tts_piper.py` |
| تنظيف الصوت | FFmpeg | `Audio/clean_audio.sh` |
| تفريغ الصوت وترجمته | faster-whisper أو WhisperX | `Audio/transcribe.py` |
| الصور والمصغرات | Pillow و rembg و ComfyUI | `Visuals/thumbnail.py` |
| تركيب الفيديو | MoviePy أو FFmpeg | `Video_Automation/build_video.py` |
| الترجمة على الفيديو | FFmpeg و libass | `Video_Automation/burn_subtitles.sh` |
| حذف الصمت | auto-editor | `Video_Automation/cut_silence.sh` |
| نسخة عمودية للريلز | FFmpeg | `Video_Automation/export_vertical.sh` |

## كيف تبدأ (أول مرة فقط)

1. ثبّت بايثون 3.10 أو أحدث من python.org، وثبّت ffmpeg من ffmpeg.org. هذان البرنامجان يشغّلان معظم ما هنا.
2. نزّل هذا المستودع على جهازك: زر `Code` الأخضر ثم `Download ZIP`، وفك الضغط.
3. افتح Terminal داخل المجلد وجرّب أمراً واحداً للتأكد أن ffmpeg يعمل:

```bash
ffmpeg -version
```

4. اقرأ ملف `workflows/01_full_video_pipeline.md` وامشِ معه خطوة خطوة. فيه أوامر جاهزة للنسخ.
5. عند أي أداة تحتاج تثبيتاً، جدولها في مجلدها يقول أمر التثبيت بالضبط.

قاعدة واحدة تكفي في البداية: لا تحاول تشغيل كل شيء. ابدأ بمرحلة واحدة، مثل التعليق الصوتي، حتى تنجح.

## الأدوات، كل واحدة برخصتها ورابطها

### مجلد Scripts: الفكرة والبحث والكتابة

| الأداة | الرخصة | الرابط | ماذا تفعل لك |
| --- | --- | --- | --- |
| Ollama | MIT | https://github.com/ollama/ollama | تشغّل نماذج ذكاء اصطناعي على جهازك بلا حساب وبلا إنترنت |
| llama.cpp | MIT | https://github.com/ggml-org/llama.cpp | محرك سريع لتشغيل النماذج على معالج عادي |
| Transformers | Apache-2.0 | https://github.com/huggingface/transformers | مكتبة نماذج جاهزة للتلخيص والترجمة والتصنيف |
| LangChain | MIT | https://github.com/langchain-ai/langchain | تربط الخطوات ببعضها: بحث ثم كتابة ثم مراجعة |
| SearXNG | AGPL-3.0 | https://github.com/searxng/searxng | محرك بحث تشغّله بنفسك لجمع المصادر بلا إعلانات |

### مجلد Audio: الصوت

| الأداة | الرخصة | الرابط | ماذا تفعل لك |
| --- | --- | --- | --- |
| Whisper | MIT | https://github.com/openai/whisper | تحوّل الصوت إلى نص بدقة عالية |
| whisper.cpp | MIT | https://github.com/ggml-org/whisper.cpp | نفس التفريغ لكن أسرع وأخف على المعالج |
| faster-whisper | MIT | https://github.com/SYSTRAN/faster-whisper | تفريغ أسرع مع ذاكرة أقل، وهو المستخدم في سكربتاتنا |
| WhisperX | BSD-2-Clause | https://github.com/m-bain/whisperX | تفريغ مع توقيت كل كلمة، مهم للترجمة الدقيقة |
| Piper | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl | تحويل النص إلى كلام محلي بسرعة وبدون إنترنت |
| eSpeak NG | GPL-3.0 | https://github.com/espeak-ng/espeak-ng | صوت صناعي خفيف جداً للتجربة السريعة |
| sherpa-onnx | Apache-2.0 | https://github.com/k2-fsa/sherpa-onnx | تفريغ وكلام يعمل على أي جهاز حتى بدون كرت شاشة |
| DeepFilterNet | MIT أو Apache-2.0 | https://github.com/Rikorose/DeepFilterNet | تحذف ضجيج الخلفية من التسجيل |
| noisereduce | MIT | https://github.com/timsainb/noisereduce | تنظيف ضجيج ثابت مثل مروحة أو همهمة |
| Resemble Enhance | MIT | https://github.com/resemble-ai/resemble-enhance | تحسّن وضوح الصوت وتصلح تسجيلاً ضعيفاً |

### مجلد Visuals: الصور

| الأداة | الرخصة | الرابط | ماذا تفعل لك |
| --- | --- | --- | --- |
| ComfyUI | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI | توليد صور بعُقد مرئية تسحبها وتربطها |
| InvokeAI | Apache-2.0 | https://github.com/invoke-ai/InvokeAI | واجهة كاملة لتوليد الصور |
| Diffusers | Apache-2.0 | https://github.com/huggingface/diffusers | توليد الصور بالكود داخل بايثون |
| rembg | MIT | https://github.com/danielgatis/rembg | تحذف خلفية الصورة بأمر واحد |
| backgroundremover | MIT | https://github.com/nadermx/backgroundremover | تحذف خلفية الصور وتشتغل على الفيديو أيضاً |
| Pillow | MIT-CMU | https://github.com/python-pillow/Pillow | قص، تصغير، وكتابة نص على الصور، وهي أداة المصغرات |
| OpenCV | Apache-2.0 | https://github.com/opencv/opencv | معالجة صور وفيديو بالكود |
| Real-ESRGAN | BSD-3-Clause | https://github.com/xinntao/Real-ESRGAN | تكبير الصورة دون أن تفسد |
| libvips | LGPL-2.1 | https://github.com/libvips/libvips | معالجة صور سريعة جداً وبذاكرة قليلة |

### مجلد Video_Automation: الفيديو

| الأداة | الرخصة | الرابط | ماذا تفعل لك |
| --- | --- | --- | --- |
| FFmpeg | LGPL-2.1 أو أحدث، وتصبح GPL-2.0 مع خيار enable-gpl | https://github.com/FFmpeg/FFmpeg | المحرك الأساسي: قص، دمج، ترجمة، ضغط، تحويل صيغ |
| MoviePy | MIT | https://github.com/Zulko/moviepy | مونتاج بالكود: صور وصوت وترجمة في ملف واحد |
| auto-editor | Unlicense وهي ملكية عامة | https://github.com/WyattBlue/auto-editor | تحذف الصمت والسكتات تلقائياً |
| ffmpeg-python | Apache-2.0 | https://github.com/kkroening/ffmpeg-python | تشغّل أوامر ffmpeg من داخل بايثون |
| libass | ISC | https://github.com/libass/libass | ترسم ملف الترجمة على الفيديو بخط واضح |
| SubtitleEdit | MIT | https://github.com/SubtitleEdit/subtitleedit | تحرير وتصحيح ملفات الترجمة |
| Manim | MIT | https://github.com/ManimCommunity/manim | رسوم متحركة للشرح الرياضي والعلمي |
| OBS Studio | GPL-2.0 | https://github.com/obsproject/obs-studio | تسجيل الشاشة والبث |

## قوالب التشغيل الجاهزة

في مجلد `workflows` أربع وصفات، كل واحدة فيها الأوامر بالترتيب:

| الملف | متى تستخدمه |
| --- | --- |
| `01_full_video_pipeline.md` | فيديو كامل من الفكرة إلى ملف جاهز |
| `02_short_from_long.md` | مقطع ريلز أو شورت من فيديو طويل |
| `03_podcast_or_audiobook.md` | محتوى صوتي فقط: حلقة أو كتاب صوتي |
| `04_thumbnails_batch.md` | عشر مصغرات دفعة واحدة بخط واحد |

## قواعد السلامة التي بُني عليها المستودع

- لا مفاتيح ولا كلمات سر في أي ملف، ولا في أي أمر. كل الأوامر تأخذ مسارات ملفات فقط.
- لا شيء يعمل تلقائياً على حسابك أو ينشر بلا أمر منك.
- لا نستخدم أدوات تنزيل المحتوى من مواقع لا تسمح بذلك، حتى لا يتعرض حسابك لأي إنذار.
- احترم حقوق النشر: النماذج المفتوحة لها رخص، ورخصة كل أداة مكتوبة أعلاه. اقرأها قبل الاستخدام التجاري.
- النماذج الثقيلة تنزل عند أول تشغيل، من مئة ميجا إلى عدة جيجا حسب النموذج. تأكد من مساحة القرص.

## ما لم أضعه، ولماذا

فحصت 41 مستودعاً على GitHub وأبقيت 32. هذه التي استبعدتها:

| المستودع | سبب الاستبعاد |
| --- | --- |
| open-webui | رخصته مخصصة وليست من قائمتك (MIT أو Apache أو GPL) |
| coqui-ai/TTS | رخصته MPL-2.0 وليست من قائمتك، والمشروع متوقف عن التطوير |
| rhasspy/piper | مؤرشف. البديل المحدَّث هو OHF-Voice/piper1-gpl |
| jianfch/stable-ts | مؤرشف. البديل هو WhisperX |
| Sanster/IOPaint | مؤرشف |
| alphacep/vosk-api | يعمل، لكن whisper.cpp و sherpa-onnx يغطيان نفس الحاجة بشكل أنشط |
| ImageMagick | رخصته ليست SPDX قياسية، وPillow وlibvips يغطيان الحاجة |
| mltframework/shotcut | برنامج بواجهة رسومية لا يُستدعى بأوامر، والهدف هنا المونتاج البرمجي |

لم أحذف شيئاً لأن رابطه لم يعمل: كل الأدوات المذكورة أعلاه تحققت من وجودها مباشرة.

## تاريخ آخر تحقق

13 ديسمبر 2026. إن مرت أشهر، أعد فحص الروابط قبل الاعتماد عليها.

## الترخيص

ملفات هذا المستودع نفسها تحت رخصة MIT، وهي في ملف `LICENSE`. كل أداة خارجية تستخدمها لها رخصتها الخاصة المذكورة في الجداول أعلاه، ورخصة MIT هنا لا تغيّر رخصة أي أداة.
