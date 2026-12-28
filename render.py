"""Stream a selected scene to FFmpeg, one RGB frame at a time."""
import argparse
from pathlib import Path
import shutil
import subprocess

from PIL import Image
import blindspot
import thunder


def frame(scene, seconds):
    if scene == "thunder":
        return thunder.render(seconds)
    if scene == "blindspot":
        return blindspot.frame(round(seconds * 30))
    raise ValueError("Unknown scene")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=["blindspot", "thunder"])
    parser.add_argument("output", type=Path)
    parser.add_argument("--start", type=float, default=0)
    parser.add_argument("--seconds", type=float)
    parser.add_argument("--fps", type=int, choices=[6, 12, 15, 24, 30], default=12)
    parser.add_argument("--width", type=int, choices=[640, 960, 1280, 1920], default=960)
    parser.add_argument("--audio", type=Path, help="Local soundtrack beginning at the clip start")
    args = parser.parse_args()
    duration = args.seconds if args.seconds is not None else 20 - args.start
    if not (0 <= args.start < 20 and 0 < duration <= 20 - args.start):
        parser.error("Choose a clip within the 20-second timeline")
    if args.output.exists() or args.output.suffix.lower() != ".mp4":
        parser.error("Choose a new .mp4 filename")
    if args.audio and not args.audio.is_file():
        parser.error("Missing audio file")
    if not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg with libx264 and add it to PATH")
    count = max(1, round(duration * args.fps))
    size = args.width, args.width * 9 // 16
    cmd = ["ffmpeg", "-nostdin", "-n", "-loglevel", "error", "-f", "rawvideo",
           "-pix_fmt", "rgb24", "-s", "%dx%d" % size, "-r", str(args.fps), "-i", "-"]
    if args.audio:
        cmd += ["-i", str(args.audio.resolve()), "-map", "0:v", "-map", "1:a:0",
                "-af", "apad", "-c:a", "aac", "-b:a", "192k"]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cmd += ["-t", str(count / args.fps), "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-preset", "veryfast", "-crf", "18", "-movflags", "+faststart",
            str(args.output.resolve())]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in range(count):
            image = frame(args.scene, args.start + i / args.fps)
            if image.size != size:
                image = image.resize(size, Image.Resampling.BILINEAR)
            encoder.stdin.write(image.convert("RGB").tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit("FFmpeg failed. Check encoder availability and disk space.")
    print(f"{args.output} | {count} frames at {args.fps} fps")


if __name__ == "__main__":
    main()
