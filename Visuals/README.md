# Visuals: الصور والمصغرات

هذا المجلد لما يُرى: صورة مصغرة، صورة داخل الفيديو، خلفية محذوفة، أو صورة مكبَّرة.

## ما فيه

| الملف | وظيفته |
| --- | --- |
| `thumbnail.py` | يبني مصغرة 1280×720 من صورة خلفية وعنوان، بخط عربي |
| `remove_bg.sh` | يحذف خلفية صورة ويحفظها PNG شفافة |

## الأدوات

| الأداة | الرخصة | الرابط | متى تستخدمها |
| --- | --- | --- | --- |
| Pillow | MIT-CMU | https://github.com/python-pillow/Pillow | المصغرات والكتابة على الصور |
| rembg | MIT | https://github.com/danielgatis/rembg | حذف خلفية صورة |
| backgroundremover | MIT | https://github.com/nadermx/backgroundremover | حذف خلفية صور وفيديو |
| OpenCV | Apache-2.0 | https://github.com/opencv/opencv | معالجة بالكود |
| libvips | LGPL-2.1 | https://github.com/libvips/libvips | قص وتصغير سريع جداً |
| Real-ESRGAN | BSD-3-Clause | https://github.com/xinntao/Real-ESRGAN | تكبير صورة صغيرة |
| ComfyUI | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI | توليد صور كاملة |
| InvokeAI | Apache-2.0 | https://github.com/invoke-ai/InvokeAI | توليد صور بواجهة |
| Diffusers | Apache-2.0 | https://github.com/huggingface/diffusers | توليد صور بالكود |

## التثبيت

```bash
pip install -r requirements.txt
```

## الأوامر

```bash
# مصغرة عربية
python thumbnail.py --background photo.jpg --title "كيف تذاكر في أسبوع" --out thumb.png

# حذف خلفية
bash remove_bg.sh input.jpg output.png
```

## ملاحظة عن العربية في الصور

Pillow يرسم الحروف العربية منفصلة إن لم نصلها. السكربت يستخدم `arabic-reshaper` و`python-bidi` إن كانا مثبتين، ويصل الحروف تلقائياً. إن لم يكونا مثبتين يرسم النص كما هو ويحذّرك في الطرفية.

## نصيحة عن المصغرات

ثلاث كلمات كبيرة أقوى من جملة كاملة. اختبر المصغرة على شاشة الهاتف قبل النشر، لا على شاشة الكمبيوتر.
