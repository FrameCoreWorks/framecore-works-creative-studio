#!/usr/bin/env python3
"""Review generated or supplied clips side by side: first, middle and last decoded frame of each clip on one sheet, with
the measured duration, size, frame rate and audio, checked against the shot plan.

  python3 clip_review.py clips/S01_take2.mp4 clips/S02.mp4 --plan shot-plan.json --aspect 9:16 --fps 30 --out-dir review/

A clip belongs to the shot whose ID its file name contains (S01_take2.mp4 is a take of S01); without a plan, clips are
only measured. Findings: a clip shorter than its shot's edit interval (it cannot fill the shot), a frame size whose ratio
differs from --aspect, a frame rate other than --fps, an unreadable file, a hazy or dark start (the first frames much
softer or darker than the frames after them: trim them), a sound track when --expect-silent says generator sound must be
stripped, and a first frame that differs from the shot's approved `start_frame` image in the plan (a wrong file under the
right name, or a generator that did not start from the frame). Frames are picked by decoded frame number,
as inspect-encode.py does, never by rounded timestamps. Writes contact-sheet.png and review.json; nothing is uploaded and
no quality verdict is made: look at the sheet. Three frames per clip show states, not smoothness, rhythm, joins or sound,
so review.json marks those UNVERIFIED until the clips are watched at normal speed. Needs ffmpeg with ffprobe and Pillow.
Exit codes: 0 no findings, 1 findings, 2 setup problem or an output folder that exists.
"""
import re
import argparse
import io
import json
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

RATIOS = {'16:9': 16 / 9, '9:16': 9 / 16, '1:1': 1.0, '4:5': 4 / 5, '4:3': 4 / 3, '2.39:1': 2.39}
FONTS = Path(__file__).resolve().parents[2] / 'pipeline-core/assets/fonts/inter'


class SetupError(Exception):
    pass


def probe(path, ffprobe):
    done = subprocess.run([ffprobe, '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', str(path)], capture_output=True, text=True)
    if done.returncode != 0:
        return None
    data = json.loads(done.stdout or '{}')
    video = next((s for s in data.get('streams', []) if s.get('codec_type') == 'video'), None)
    if not video:
        return None
    rate = Fraction(video.get('avg_frame_rate') or video.get('r_frame_rate') or '0/1') if (video.get('avg_frame_rate') or '0/0') != '0/0' else Fraction(video.get('r_frame_rate', '0/1'))
    frames = int(video.get('nb_read_frames') or video.get('nb_frames') or 0)
    duration = float(data.get('format', {}).get('duration') or video.get('duration') or 0)
    return {'width': int(video['width']), 'height': int(video['height']), 'fps': round(float(rate), 3) if rate else None, 'fps_ratio': str(rate) if rate else None, 'frames': frames,
            'seconds': round(duration, 3), 'audio': any(s.get('codec_type') == 'audio' for s in data.get('streams', [])), 'codec': video.get('codec_name'),
            'pix_fmt': video.get('pix_fmt')}


START_FRAMES, BASE_FRAMES = 10, 10


def grey_frames(path, count, ffmpeg, source, height=144):
    """The first `count` decoded frames as small greyscale Pillow images (an even width keeps the source's ratio)."""
    from PIL import Image
    width = max(2, int(round(source['width'] * height / source['height'] / 2)) * 2)
    done = subprocess.run([ffmpeg, '-v', 'error', '-i', str(path), '-map', '0:v:0', '-vf', f'scale={width}:{height},format=gray', '-frames:v', str(count),
                           '-f', 'rawvideo', '-'], capture_output=True)
    if done.returncode != 0:
        raise SetupError(f'{path}: could not decode its first frames')
    step = width * height
    return [Image.frombytes('L', (width, height), done.stdout[i:i + step]) for i in range(0, len(done.stdout) - step + 1, step)]


def sharpness(image):
    """Variance of the Laplacian: low on a hazy, soft frame."""
    from PIL import ImageFilter, ImageStat
    return ImageStat.Stat(image.filter(ImageFilter.Kernel((3, 3), (0, 1, 0, 1, -4, 1, 0, 1, 0), 1, 128))).var[0]


def start_check(path, info, ffmpeg):
    """Sharpness and brightness of the first frames against the frames after them; how many frames to trim."""
    from PIL import ImageStat
    images = grey_frames(path, min(info['frames'], START_FRAMES + BASE_FRAMES), ffmpeg, info)
    if len(images) < START_FRAMES + 3:
        return None
    sharp = [round(sharpness(i), 1) for i in images]
    light = [round(ImageStat.Stat(i).mean[0], 1) for i in images]
    base_sharp = sorted(sharp[START_FRAMES:])[(len(sharp) - START_FRAMES) // 2]
    base_light = sorted(light[START_FRAMES:])[(len(light) - START_FRAMES) // 2]
    trim = 0
    for n in range(START_FRAMES):
        if sharp[n] < 0.6 * base_sharp or light[n] < base_light - 6:
            trim = n + 1
        else:
            break
    return {'sharpness': sharp[:START_FRAMES], 'brightness': light[:START_FRAMES], 'reference_sharpness': base_sharp,
            'reference_brightness': base_light, 'trim_frames': trim}


def first_frame_difference(path, info, image_path, ffmpeg):
    """Mean absolute difference (0-255) between a clip's first frame and an approved start frame, both 64 px greyscale."""
    from PIL import Image, ImageChops, ImageStat
    first = grey_frames(path, 1, ffmpeg, info, height=64)
    if not first:
        return None
    with Image.open(image_path) as approved:
        other = approved.convert('L').resize(first[0].size)
    return round(ImageStat.Stat(ImageChops.difference(first[0], other)).mean[0], 1)


def stills(path, frames, ffmpeg, height):
    """First, middle and last decoded frame as Pillow images, scaled to `height`."""
    from PIL import Image
    picks = sorted({0, max(0, (frames - 1) // 2), max(0, frames - 1)})
    out = []
    for n in picks:
        done = subprocess.run([ffmpeg, '-v', 'error', '-i', str(path), '-map', '0:v:0', '-vf', f"select='eq(n\\,{n})',scale=-2:{height}", '-fps_mode', 'vfr', '-frames:v', '1',
                               '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
        if done.returncode != 0 or not done.stdout:
            raise SetupError(f'{path}: could not read frame {n}')
        out.append(Image.open(io.BytesIO(done.stdout)).convert('RGB'))
    return picks, out


def main(argv=None):
    parser = argparse.ArgumentParser(description='Contact sheet and checks for generated or supplied clips.')
    parser.add_argument('clips', nargs='+')
    parser.add_argument('--plan', help='shot plan JSON (shots with id, start_s, end_s)')
    parser.add_argument('--aspect', choices=sorted(RATIOS), help='expected frame ratio')
    parser.add_argument('--fps', help='expected frame rate, e.g. 30 or 30000/1001')
    parser.add_argument('--expect-silent', action='store_true', help='generator sound must be stripped: a sound track is a finding')
    parser.add_argument('--start-tolerance', type=float, default=12.0, help='largest mean difference (0-255) between a first frame and its approved start frame')
    parser.add_argument('--out-dir', required=True)
    args = parser.parse_args(argv)
    if args.fps is not None:
        try:
            expected = Fraction(args.fps)
            if expected <= 0:
                raise ValueError
        except (ValueError, ZeroDivisionError):
            parser.error('--fps must be positive, e.g. 30 or 30000/1001')
    try:
        ffmpeg, ffprobe = shutil.which('ffmpeg'), shutil.which('ffprobe')
        if not ffmpeg or not ffprobe:
            raise SetupError('ffmpeg and ffprobe are needed; this tool installs nothing')
        try:
            from PIL import Image, ImageDraw, ImageFont
        except ImportError:
            raise SetupError('Pillow is needed for the contact sheet (pip install pillow)')
        out = Path(args.out_dir)
        if out.exists():
            raise SetupError(f'output folder exists: {out}')
        shots = []
        if args.plan:
            shots = json.loads(Path(args.plan).read_text(encoding='utf-8')).get('shots') or []
        try:
            font, bold = ImageFont.truetype(str(FONTS / 'Inter-Regular.ttf'), 18), ImageFont.truetype(str(FONTS / 'Inter-Bold.ttf'), 20)
        except OSError:
            font = bold = ImageFont.load_default()
        thumb_h, text_w, pad = 240, 520, 14
        rows, report, findings = [], [], []
        for clip in args.clips:
            path = Path(clip)
            info = probe(path, ffprobe) if path.is_file() else None
            # The shot ID must stand alone in the name: S1 matches S1.mp4 or spot_S1_v2.mp4, never S10.mp4.
            shot = next((s for s in sorted(shots, key=lambda s: -len(str(s.get('id', ''))))
                         if s.get('id') and re.search(rf'(?<![A-Za-z0-9]){re.escape(str(s["id"]))}(?![A-Za-z0-9])', path.stem, re.I)), None)
            entry = {'clip': str(path), 'shot': shot.get('id') if shot else None, 'measured': info, 'findings': []}
            if not info:
                entry['findings'].append('unreadable: no video stream')
            else:
                if shot and isinstance(shot.get('start_s'), (int, float)) and isinstance(shot.get('end_s'), (int, float)):
                    need = round(shot['end_s'] - shot['start_s'], 3)
                    entry['planned_seconds'] = need
                    if info['seconds'] + 1e-6 < need:
                        entry['findings'].append(f"shorter than its shot: {info['seconds']} s for {need} s")
                if args.aspect and abs(info['width'] / info['height'] - RATIOS[args.aspect]) > 0.01:
                    entry['findings'].append(f"frame {info['width']} x {info['height']} is not {args.aspect}")
                if args.fps:
                    if '/' in args.fps:
                        if not info['fps_ratio'] or Fraction(info['fps_ratio']) != expected:
                            entry['findings'].append(f"{info['fps_ratio']} fps, not {args.fps}")
                    elif info['fps'] and abs(info['fps'] - expected) > 0.01:
                        entry['findings'].append(f"{info['fps']} fps, not {args.fps}")
                if shots and not shot:
                    entry['findings'].append('no shot ID from the plan in its file name')
                if args.expect_silent and info['audio']:
                    entry['findings'].append('sound track present: strip the generator sound before the edit')
                start = start_check(path, info, ffmpeg) if info['frames'] else None
                if start:
                    entry['start'] = start
                    if start['trim_frames']:
                        entry['findings'].append(f"hazy or dark start: trim the first {start['trim_frames']} frames")
                if shot and shot.get('start_frame'):
                    approved = Path(shot['start_frame'])
                    if not approved.is_absolute() and args.plan:
                        approved = Path(args.plan).resolve().parent / approved
                    if not approved.is_file():
                        entry['findings'].append(f'approved start frame not found: {shot["start_frame"]}')
                    else:
                        difference = first_frame_difference(path, info, approved, ffmpeg)
                        entry['start_frame_difference'] = difference
                        if difference is not None and difference > args.start_tolerance:
                            entry['findings'].append(f'first frame differs from the approved start frame (mean difference {difference})')
            report.append(entry)
            findings += [f"{path.name}: {f}" for f in entry['findings']]
            images = stills(path, info['frames'], ffmpeg, thumb_h)[1] if info and info['frames'] else []
            rows.append((entry, images))
        widths = [sum(i.width for i in images) + pad * (len(images) + 1) for _, images in rows]
        sheet = Image.new('RGB', (max(widths + [3 * pad]) + text_w, len(rows) * (thumb_h + 2 * pad) + pad), (36, 36, 36))
        draw = ImageDraw.Draw(sheet)
        for r, (entry, images) in enumerate(rows):
            y, x = pad + r * (thumb_h + 2 * pad), pad
            for image in images:
                sheet.paste(image, (x, y))
                x += image.width + pad
            tx = max(widths + [3 * pad])
            info = entry['measured']
            lines = [(Path(entry['clip']).name, bold), (f"shot {entry['shot'] or '-'}" + (f", planned {entry.get('planned_seconds')} s" if entry.get('planned_seconds') else ''), font)]
            if info:
                lines += [(f"{info['seconds']} s, {info['frames']} frames, {info['fps']} fps", font), (f"{info['width']} x {info['height']}, {info['codec']} {info['pix_fmt'] or ''}, {'with' if info['audio'] else 'no'} audio", font)]
            lines += [(f'! {f}', font) for f in entry['findings']]
            for k, (text, f) in enumerate(lines):
                draw.text((tx, y + k * 26), text, font=f, fill=(255, 120, 100) if text.startswith('!') else (235, 235, 235))
        out.mkdir(parents=True)
        sheet.save(out / 'contact-sheet.png')
        (out / 'review.json').write_text(json.dumps({'clips': report, 'findings': findings, 'scope': 'measured properties and frames only; look at the sheet for picture quality',
                                                     'temporal': 'UNVERIFIED: first, middle and last frames only; smoothness, rhythm, joins and sound need a normal-speed viewing'},
                                                    ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    except (OSError, ValueError, SetupError) as error:
        sys.stderr.write(f'{error}\n')
        return 2
    print(json.dumps({'sheet': str(out / 'contact-sheet.png'), 'clips': len(report), 'findings': findings}, ensure_ascii=False))
    return 1 if findings else 0


if __name__ == '__main__':
    sys.exit(main())
