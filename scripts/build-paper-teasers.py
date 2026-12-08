"""Compose task-specific teasers from local research videos; never crop a collage.

Usage: python3 scripts/build-paper-teasers.py /path/to/research
Requires ffmpeg and ImageMagick. Source research videos are not published.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path


def run(*args):
    subprocess.run([str(x) for x in args], check=True)


def ffmpeg(*args):
    run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args)


def encode(output):
    return ["-an", "-c:v", "libx264", "-preset", "slow", "-crf", "25",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", output]


def poster(video, output, temp):
    frame = temp / "poster.png"
    ffmpeg("-ss", "0.5", "-i", video, "-frames:v", "1", frame)
    run("magick", frame, "-quality", "86", output)


def build_humdex(research, images, temp):
    font = "/System/Library/Fonts/Supplemental/Arial.ttf"
    # Match the original five tasks. Each crop is in its own source coordinates.
    # Scanner is the large left panel; towel/door/basket/bread form the right grid.
    tiles = [
        ("扫码-推理.mp4", "2176:2160:650:0", 544, 540),
        ("挂毛巾-推理.mp4", "1644:2160:850:0", 204, 268),
        ("开门-推理.mp4", "2160:2840:0:250", 204, 268),
        ("提篮子-推理.mp4", "2160:2840:0:400", 204, 268),
        ("抓面包-推理-竖.mp4", "2160:2840:0:400", 204, 268),
    ]
    for i, (name, crop, width, height) in enumerate(tiles):
        ffmpeg("-i", research / "humdex/素材" / name, "-vf",
               f"setpts=(PTS-STARTPTS)/3,fps=24,crop={crop},scale={width}:{height},"
               "setsar=1,tpad=stop_mode=clone:stop_duration=20",
               "-t", "19.542", *encode(temp / f"tile-{i}.mp4"))
    # Add speed labels AFTER per-video cropping so they cannot disappear.
    labels = temp / "humdex-labels.png"
    draw = []
    for x, y in [(490, 27), (698, 27), (906, 27), (698, 299), (906, 299)]:
        draw += ["-draw", f"text {x},{y} '3×'"]
    run("magick", "-size", "960x540", "xc:none", "-font", font,
        "-pointsize", "26", "-fill", "#171717", *draw, labels)
    inputs = []
    for i in range(5):
        inputs += ["-i", temp / f"tile-{i}.mp4"]
    humdex = images / "humdex-teaser.mp4"
    ffmpeg(*inputs, "-i", labels, "-filter_complex",
           "[0:v][1:v][2:v][3:v][4:v]xstack=inputs=5:"
           "layout=0_0|548_0|756_0|548_272|756_272:fill=white[grid];"
           "[grid][5:v]overlay=0:0:format=auto,scale=768:432,format=yuv420p[out]",
           "-map", "[out]", "-t", "19.542", *encode(humdex))
    poster(humdex, images / "humdex-poster.webp", temp)


def build_vitacformer(research, images, temp):
    font = "/System/Library/Fonts/Supplemental/Arial.ttf"
    # Preserve the complete hamburger demonstration. The published GIF runs at
    # 4x; apply that same rate to the high-resolution source and restore its tag.
    labels = temp / "vitac-label.png"
    run("magick", "-size", "960x540", "xc:none", "-font", font,
        "-pointsize", "27", "-fill", "white", "-draw", "text 733,33 '4×'", labels)
    vitac = images / "vitacformer-teaser.mp4"
    ffmpeg("-i", research / "vitacformer/iclr/supp/demo/make_hamburger.mp4",
           "-i", labels, "-filter_complex",
           "[0:v]setpts=(PTS-STARTPTS)/4,fps=24,scale=630:540,setsar=1,"
           "split=4[main][center][edge_l][edge_r];"
           # Sample background-only upper corners, not the moving arms/table.
           # This tracks the real backdrop color without stretched body ghosts.
           "[edge_l]crop=32:100:0:32,scale=165:540,gblur=sigma=30,setsar=1[left];"
           "[edge_r]crop=32:100:598:32,scale=165:540,gblur=sigma=30,setsar=1[right];"
           # Restore the preferred original 24px feather, not the wider 70px one.
           "[left][center][right]hstack=inputs=3,gblur=sigma=14[bg];"
           "[main]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
           "a='255*min(1,min(X/24,(W-1-X)/24))'[fg];"
           "[bg][fg]overlay=165:0:shortest=1[full];"
           "[full][1:v]overlay=0:0:format=auto,scale=768:432,format=yuv420p[out]",
           "-map", "[out]", *encode(vitac))
    poster(vitac, images / "vitacformer-poster.webp", temp)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("research", type=Path)
    parser.add_argument("--only", choices=["humdex", "vitacformer"])
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="paper-teasers-") as folder:
        images = Path(__file__).resolve().parents[1] / "images"
        if args.only != "vitacformer":
            build_humdex(args.research, images, Path(folder))
        if args.only != "humdex":
            build_vitacformer(args.research, images, Path(folder))
