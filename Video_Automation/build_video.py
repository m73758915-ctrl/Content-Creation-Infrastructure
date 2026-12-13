#!/usr/bin/env python3
"""يركّب فيديو من صور مرتبة مع ملف تعليق صوتي، باستخدام MoviePy.

الاستخدام:
    python build_video.py --images slides --audio voice.wav --out video.mp4

الصور في المجلد تُرتّب أبجدياً، فتسمّها 01.png و 02.png وهكذا.
"""

import argparse
import os
import sys

RESOLUTION = (1280, 720)
FPS = 30


def _set_duration(clip, seconds):
    """يعمل مع MoviePy 2.x و 1.x."""
    if hasattr(clip, "with_duration"):
        return clip.with_duration(seconds)
    return clip.set_duration(seconds)


def _set_audio(clip, audio):
    if hasattr(clip, "with_audio"):
        return clip.with_audio(audio)
    return clip.set_audio(audio)


def _resize(clip, size):
    if hasattr(clip, "resized"):
        return clip.resized(new_size=size)
    return clip.resize(newsize=size)


def main() -> None:
    parser = argparse.ArgumentParser(description="تركيب فيديو من صور وصوت")
    parser.add_argument("--images", required=True, help="مجلد الصور")
    parser.add_argument("--audio", required=True, help="ملف التعليق الصوتي")
    parser.add_argument("--out", default="video.mp4", help="ملف الفيديو الناتج")
    args = parser.parse_args()

    try:
        from moviepy import AudioFileClip, ImageClip, concatenate_videoclips
    except ImportError:
        try:
            from moviepy.editor import AudioFileClip, ImageClip, concatenate_videoclips
        except ImportError:
            sys.exit("ثبّت MoviePy أولاً:  pip install \"moviepy>=2.0\"")

    if not os.path.isdir(args.images):
        sys.exit(f"مجلد الصور غير موجود: {args.images}")
    if not os.path.exists(args.audio):
        sys.exit(f"ملف الصوت غير موجود: {args.audio}")

    names = sorted(
        name for name in os.listdir(args.images)
        if name.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    )
    if not names:
        sys.exit("لا توجد صور في المجلد.")

    audio = AudioFileClip(args.audio)
    per_image = max(audio.duration / len(names), 0.5)
    print(f"{len(names)} صورة، مدة كل صورة {per_image:.1f} ثانية")

    clips = []
    for name in names:
        path = os.path.join(args.images, name)
        clip = ImageClip(path)
        clip = _resize(clip, RESOLUTION)
        clips.append(_set_duration(clip, per_image))

    video = concatenate_videoclips(clips, method="compose")
    video = _set_audio(video, audio)
    video = _set_duration(video, audio.duration)

    print("بدأ التصدير ... قد يأخذ دقائق حسب طول الفيديو")
    video.write_videofile(args.out, fps=FPS, codec="libx264", audio_codec="aac")
    print(f"تم: {args.out}")


if __name__ == "__main__":
    main()
