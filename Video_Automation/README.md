# Video_Automation: المونتاج بالأوامر

آخر مرحلة: تحويل الصوت والصور والترجمة إلى فيديو، أو قص فيديو موجود وتجهيزه للنشر.

## ما فيه

| الملف | وظيفته |
| --- | --- |
| `build_video.py` | يركّب فيديو من صور مرتبة مع تعليق صوتي، بـ MoviePy |
| `burn_subtitles.sh` | يحرق ملف SRT على الفيديو بخط واضح |
| `cut_silence.sh` | يحذف الصمت والسكتات تلقائياً بـ auto-editor |
| `export_vertical.sh` | يخرج نسخة 1080×1920 للريلز والتيك توك مع خلفية مموّهة |

## الأدوات

| الأداة | الرخصة | الرابط |
| --- | --- | --- |
| FFmpeg | LGPL-2.1 أو أحدث، وGPL-2.0 مع خيار enable-gpl | https://github.com/FFmpeg/FFmpeg |
| MoviePy | MIT | https://github.com/Zulko/moviepy |
| auto-editor | Unlicense، ملكية عامة | https://github.com/WyattBlue/auto-editor |
| ffmpeg-python | Apache-2.0 | https://github.com/kkroening/ffmpeg-python |
| libass | ISC | https://github.com/libass/libass |
| SubtitleEdit | MIT | https://github.com/SubtitleEdit/subtitleedit |
| Manim | MIT | https://github.com/ManimCommunity/manim |
| OBS Studio | GPL-2.0 | https://github.com/obsproject/obs-studio |

## التثبيت

```bash
pip install -r requirements.txt
pip install auto-editor
```

و ffmpeg يجب أن يكون مثبتاً في النظام، وهو أساس كل شيء هنا.

## الأوامر

```bash
python build_video.py --images slides --audio voice.wav --out video.mp4
bash burn_subtitles.sh video.mp4 output/video.srt final.mp4
bash cut_silence.sh raw.mp4 cut.mp4
bash export_vertical.sh final.mp4 vertical.mp4
```

## نصيحة عن الترجمة

الحرق على الفيديو يخسّرك القدرة على تعديل النص بعد ذلك. احفظ نسخة بلا ترجمة دائماً، ثم اشتغل على نسخة ثانية.
