"""Build silent homepage grids from a reviewed local JSON source manifest.

Every source keeps its own aspect ratio. Reviewed per-panel crops can fill the
cells; contain mode remains available for sources that must not be cropped.
Shorter clips hold their last frame until the longest clip finishes; the final
single MP4 loops all panels together and needs only one browser video decoder.
"""
import argparse
import json
import math
import subprocess
import tempfile
from pathlib import Path


def run(*args):
    subprocess.run([str(a) for a in args], check=True)


def ffmpeg(*args):
    run('ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *args)


def duration(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
                 'format=duration', '-of', 'csv=p=0', str(path)]))


def build(entry, images, temp):
    cols, rows = entry.get('cols', 2), entry.get('rows', 2)
    width, height = 768 // cols, 432 // rows
    clips = entry['clips']
    assert len(clips) == cols * rows
    lengths = [c.get('duration', duration(c['path']) - c.get('start', 0)) for c in clips]
    total = math.ceil(max(lengths) * 24) / 24
    inputs = []
    for i, (clip, length) in enumerate(zip(clips, lengths)):
        source = Path(clip['path'])
        target = temp / f'{i}.mp4'
        args = ['-ignore_loop', '1'] if source.suffix.lower() == '.gif' else []
        args += ['-ss', str(clip.get('start', 0)), '-t', str(length), '-i', source]
        filters = clip.get('filter', '')
        if filters:
            filters += ','
        fit = clip.get('fit', entry.get('fit', 'contain'))
        framing = (f'scale={width}:{height}:force_original_aspect_ratio=increase,'
                   f'crop={width}:{height}' if fit == 'cover' else
                   f'scale={width}:{height}:force_original_aspect_ratio=decrease:force_divisible_by=2,'
                   f'pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:white')
        filters += (f'setpts=PTS-STARTPTS,fps=24,{framing},setsar=1,'
                    f'tpad=stop_mode=clone:stop_duration={total}')
        ffmpeg(*args, '-vf', filters, '-t', total, '-an', '-c:v', 'libx264',
               '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', target)
        inputs += ['-i', target]
    layout = '|'.join(f'{(i % cols) * width}_{(i // cols) * height}' for i in range(len(clips)))
    if len(clips) > 1:
        graph = ''.join(f'[{i}:v]' for i in range(len(clips)))
        graph += f'xstack=inputs={len(clips)}:layout={layout}:fill=white[grid]'
    else:
        graph = '[0:v]null[grid]'
    if entry.get('row_labels'):
        label_path = temp / 'labels.png'
        draw = []
        for i, label in enumerate(entry['row_labels']):
            top = i * height + 5
            draw += ['-fill', '#e5eff7e8', '-draw', f'roundrectangle 630,{top} 762,{top+23} 11,11',
                     '-fill', '#43658b', '-draw', f"text 642,{top+16} '{label}'"]
        run('magick', '-size', '768x432', 'xc:none', '-font',
            '/System/Library/Fonts/Supplemental/Arial.ttf', '-pointsize', '14', *draw, label_path)
        inputs += ['-i', label_path]
        graph += f';[grid][{len(clips)}:v]overlay=0:0:format=auto[out]'
    else:
        graph += ';[grid]null[out]'
    output = images / f"{entry['name']}-teaser.mp4"
    ffmpeg(*inputs, '-filter_complex', graph, '-map', '[out]', '-t', total,
           '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '26',
           '-pix_fmt', 'yuv420p', '-movflags', '+faststart', output)
    frame = temp / 'poster.png'
    ffmpeg('-ss', min(entry.get('poster_time', .3), total / 2), '-i', output, '-frames:v', '1', frame)
    run('magick', frame, '-quality', '85', images / f"{entry['name']}-poster.webp")
    ffmpeg('-xerror', '-i', output, '-f', 'null', '-')
    print(entry['name'], f'{total:.2f}s', f'{output.stat().st_size / 1e6:.2f} MB', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args()
    images = Path(__file__).resolve().parents[1] / 'images'
    for entry in json.loads(args.manifest.read_text()):
        with tempfile.TemporaryDirectory(prefix='gallery-teaser-') as folder:
            build(entry, images, Path(folder))
