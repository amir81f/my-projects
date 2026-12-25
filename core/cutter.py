"""بریدن یک تکه از هر ویدیو با اندازهٔ یکسان."""
import subprocess


def cut_clip(cut, folder, config):
    out = folder / f"part-{cut.index:03d}.mkv"
    w, h = config.width, config.height
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(cut.clip.path)]
    if not cut.clip.has_audio:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    audio = "0:a:0" if cut.clip.has_audio else "1:a:0"
    cmd += ["-map", "0:v:0", "-map", audio,
            "-ss", f"{cut.start:.3f}", "-t", f"{cut.length:.3f}",
            "-vf", f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
                   f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={config.fps},format=yuv420p",
            "-af", "apad", "-ar", "48000", "-ac", "2",
            "-c:v", "libx264", "-c:a", "pcm_s16le", str(out)]
    subprocess.run(cmd, check=True)
    return out
