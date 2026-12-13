# Audio: الصوت

ثلاث مهام في هذا المجلد: تحويل النص إلى كلام، تنظيف تسجيل، وتحويل الصوت إلى نص مع ترجمة.

## ما فيه

| الملف | وظيفته |
| --- | --- |
| `tts_piper.py` | يحوّل ملف نص إلى ملف صوت بصوت Piper محلي |
| `clean_audio.sh` | ينظف التسجيل: يحذف الترددات المنخفضة والهمهمة ويضبط مستوى الصوت |
| `transcribe.py` | يفرّغ الصوت إلى نص، ويخرج ملف ترجمة SRT جاهز للفيديو |

## الأدوات

| الأداة | الرخصة | الرابط | ملاحظة |
| --- | --- | --- | --- |
| Piper | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl | أصوات عربية متاحة، سريع جداً |
| eSpeak NG | GPL-3.0 | https://github.com/espeak-ng/espeak-ng | خفيف، صوته صناعي، للتجربة فقط |
| faster-whisper | MIT | https://github.com/SYSTRAN/faster-whisper | المستخدم في سكربت التفريغ |
| Whisper | MIT | https://github.com/openai/whisper | الأصل، أبطأ |
| whisper.cpp | MIT | https://github.com/ggml-org/whisper.cpp | للجهاز الضعيف |
| WhisperX | BSD-2-Clause | https://github.com/m-bain/whisperX | توقيت كل كلمة |
| sherpa-onnx | Apache-2.0 | https://github.com/k2-fsa/sherpa-onnx | يعمل على أي جهاز |
| DeepFilterNet | MIT أو Apache-2.0 | https://github.com/Rikorose/DeepFilterNet | حذف ضجيج الخلفية |
| noisereduce | MIT | https://github.com/timsainb/noisereduce | ضجيج ثابت |
| Resemble Enhance | MIT | https://github.com/resemble-ai/resemble-enhance | تحسين الوضوح |

## التثبيت

```bash
pip install -r requirements.txt
pip install piper-tts
```

و Piper يحتاج ملف صوت، نزّله مرة واحدة من صفحة الأصوات في مستودعه، مثل صوت عربي `ar_JO-kareem-medium.onnx` ومعه ملف `.onnx.json`.

## الأوامر

```bash
# نص إلى كلام
python tts_piper.py --text-file script.txt --model ar_JO-kareem-medium.onnx --out voice.wav

# تنظيف تسجيل
bash clean_audio.sh raw.wav clean.wav

# تفريغ وترجمة
python transcribe.py --input voice.wav --lang ar --out output
```

## نصيحة عملية

سجّل بصوت واحد ثابت، ثم نظّف مرة واحدة في الأخير. التنظيف المتكرر يفسد الصوت أكثر مما يصلحه.
