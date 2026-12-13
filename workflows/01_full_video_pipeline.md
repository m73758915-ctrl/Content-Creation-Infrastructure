# وصفة 1: فيديو كامل من الفكرة إلى ملف جاهز

المدة المتوقعة: من ساعتين إلى أربع ساعات لأول فيديو، ثم تصير أسرع.
تحتاج قبل أن تبدأ: Ollama مثبت، ffmpeg مثبت، بايثون مثبت، ومجلد فارغ للمشروع.

## الخطوة 1: الفكرة

افتح `Scripts/templates/01_idea_prompt.md`، غيّر المجال والجمهور، وأرسل النص إلى النموذج:

```bash
ollama run qwen2.5:7b
```

اختر فكرة واحدة فقط. لا تجمع ثلاث أفكار في فيديو واحد.

## الخطوة 2: البحث

خذ `Scripts/templates/02_research_prompt.md`، واجمع بنفسك 3 مصادر على الأقل.
اكتب في ملف `sources.md`: الرابط، التاريخ، والجملة التي أخذتها. أي رقم بلا مصدر يُحذف.

## الخطوة 3: السكريبت

```bash
python Scripts/generate_script.py --topic "عنوان الفيديو" --minutes 6 --out script.md
```

اقرأ السكريبت بصوت عالٍ مرة واحدة، واحذف كل جملة تتعب في قراءتها.

## الخطوة 4: التعليق الصوتي

قسّم السكريبت إلى مقاطع قصيرة، وولّد الصوت:

```bash
python Audio/tts_piper.py --text-file script.txt --model ar_JO-kareem-medium.onnx --out raw.wav
bash Audio/clean_audio.sh raw.wav voice.wav
```

إن سجلت بصوتك أنت، اذهب مباشرة إلى `clean_audio.sh`.

## الخطوة 5: الترجمة

```bash
python Audio/transcribe.py --input voice.wav --lang ar --out output
```

افتح `output/voice.srt` واقرأه. صحّح الكلمات التي أخطأ فيها التفريغ قبل أي شيء آخر.

## الخطوة 6: الصور

ضع صور الشرائح في مجلد `slides` وسمّها 01.png و 02.png وهكذا.
وإن أردت مصغرة:

```bash
python Visuals/thumbnail.py --background photo.jpg --title "عنوان قصير" --out thumb.png --font /path/Arabic-Bold.ttf
```

## الخطوة 7: التركيب

```bash
python Video_Automation/build_video.py --images slides --audio voice.wav --out video.mp4
bash Video_Automation/burn_subtitles.sh video.mp4 output/voice.srt final.mp4
```

## الخطوة 8: نسخة عمودية إن أردت

```bash
bash Video_Automation/export_vertical.sh final.mp4 vertical.mp4
```

## الناتج

`final.mp4` أفقي بترجمة محروقة، و`vertical.mp4` للنشر العمودي، و`thumb.png` للمصغرة.

## أخطاء شائعة

- ترجمة طويلة تغطي نصف الشاشة: اختصر الجمل في ملف SRT بدل تصغير الخط.
- صوت منخفض أو عالٍ جداً: أعد تشغيل `clean_audio.sh` وتأكد أن الخرج 48 كيلو هرتز.
- صور بمقاسات مختلفة: `build_video.py` يوحّدها، لكن صورة عمودية جداً ستُقص. جهّز الصور أفقية.
