"""本地参考片取样。依赖 Python 3.9+、ffmpeg 和 ffprobe。"""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise SystemExit(result.stderr[-1000:])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("out", type=Path, help="新建的私有输出目录")
    parser.add_argument("--start", type=float, default=0)
    parser.add_argument("--seconds", type=float, default=15)
    parser.add_argument("--fps", type=float, default=3, help="采样频率上限目标")
    parser.add_argument("--audio", action="store_true", help="另存第一条音轨的选段")
    args = parser.parse_args()
    if not (math.isfinite(args.start) and args.start >= 0 and 0 < args.seconds <= 60
            and 0 < args.fps <= 60 and args.fps * args.seconds <= 360):
        parser.error("起点须非负。单段最长 60 秒，采样率不超过 60，每段目标取样不超过 360 帧。")
    src = args.video.resolve(strict=True)
    if not src.is_file() or src.suffix.lower() not in {".mp4", ".mov", ".webm", ".mkv", ".m4v"}:
        parser.error("请提供本地 MP4、MOV、WebM、MKV 或 M4V 视频。")
    if args.out.exists():
        parser.error("目录已存在，请换一个新目录。")
    inp = ["-protocol_whitelist", "file", "-format_whitelist", "mov,matroska,webm", "-i", str(src)]
    info = json.loads(run(["ffprobe", "-v", "error", "-of", "json", "-show_streams",
                           "-show_format", *inp]).stdout)
    streams = info["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        parser.error("没有可分析的视频轨。")
    audio = any(s["codec_type"] == "audio" for s in streams)
    start = args.start
    end = start + args.seconds
    args.out.mkdir(parents=True)
    cmd = ["ffmpeg", "-nostdin", "-n", "-hide_banner", "-copyts", "-start_at_zero", *inp]
    # 保留源片相对时间戳。场景检测只给候选，闪光和快速运动也可能触发。
    trim = f"trim=start={start}:end={end},scale=480:480:force_original_aspect_ratio=decrease"
    step = f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{1/args.fps}-0.000001)'"
    def extract(kind, select, limit):
        pattern = str(args.out / (kind + "-%04d.png"))
        report = run(cmd + ["-map", "0:" + str(video["index"]), "-an", "-vf",
                            trim + "," + select + ",showinfo", "-fps_mode", "passthrough",
                            "-frames:v", str(limit), pattern])
        stamps = re.findall(r"\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([-\d.eE+]+)", report.stderr)
        images = sorted(args.out.glob(kind + "-*.png"))
        if len(stamps) < len(images):
            raise SystemExit("时间戳不足，停止生成索引。")
        return [{"file": p.name, "seconds": float(t)} for p, t in zip(images, stamps)]
    frames = extract("sample", step, 360)
    if not frames:
        raise SystemExit("指定区间无画面，请检查起点或解码器。")
    cuts = extract("cut", "select='gt(scene,0.30)'", 60)
    wav = None
    if args.audio and audio:
        target = args.out / "audio.wav"
        run(cmd + ["-map", "0:a:0", "-vn", "-af",
                   f"atrim=start={start}:end={end},asetpts=PTS-{start}/TB,aresample=async=1:first_pts=0",
                   "-c:a", "pcm_s16le", str(target)])
        if target.stat().st_size > 100:
            wav = target.name
    summary = {"source": {k: video.get(k) for k in ("width", "height", "avg_frame_rate", "codec_name")},
               "duration": info["format"].get("duration"), "requested_range": [start, end],
               "has_audio": audio, "audio_excerpt": wav, "samples": frames,
               "cut_candidates": cuts, "cut_limit_reached": len(cuts) == 60}
    (args.out / "index.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"样帧 {len(frames)}，候选切点 {len(cuts)}，音频选段 {wav or '无'}。")


if __name__ == "__main__":
    main()
