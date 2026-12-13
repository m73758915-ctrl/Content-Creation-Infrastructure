# وصفة 3: محتوى صوتي فقط

لحلقة بودكاست أو فصل كتاب صوتي.

## الخطوة 1: النص أو التسجيل

إن كان عندك نص جاهز:

```bash
python Audio/tts_piper.py --text-file chapter.txt --model ar_JO-kareem-medium.onnx --out raw.wav
```

إن كان عندك تسجيل بصوتك، ابدأ من الخطوة 2 مباشرة.

## الخطوة 2: التنظيف

```bash
bash Audio/clean_audio.sh raw.wav voice.wav
```

## الخطوة 3: النص المكتوب للحلقة

```bash
python Audio/transcribe.py --input voice.wav --lang ar --out output
```

ملف `output/voice.txt` يفيدك كوصف للحلقة وكلمات مفتاحية، وملف SRT يفيد المستمعين الصم.

## الخطوة 4: التحقق الأخير

- اسمع أول 30 ثانية وآخر 30 ثانية.
- تأكد أن مستوى الصوت ثابت ولا يقفز بين المقاطع.
- إن كان الملف طويلاً، صدّره MP3 بجودة 128:

```bash
ffmpeg -y -i voice.wav -codec:a libmp3lame -b:a 128k episode.mp3
```

## الناتج

`episode.mp3` و`output/voice.txt` و`output/voice.srt`.

## أخطاء شائعة

- تنظيف قوي جداً يجعل الصوت معدنياً. لا تكرر التنظيف أكثر من مرة.
- نسيان الصمت في البداية. اقصّه: `ffmpeg -i in.wav -af silenceremove=start_periods=1 in2.wav`
