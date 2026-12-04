"""Render narrated videos. Usage: python build.py [slug ...]"""
import os, subprocess, sys, tempfile, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from videos import VIDEOS

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "docs", "videos")
VOICE, RATE, PAD = "Samantha", "168", 0.7


def run(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", p]).strip())


def ts(t):
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"


def build(v):
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    clips, cues, t = [], [], 0.0
    for i, (narr, draw) in enumerate(v["scenes"]):
        aiff = f"{tmp}/a{i}.aiff"; png = f"{tmp}/f{i}.png"; mp4 = f"{tmp}/c{i}.mp4"
        run("say", "-v", VOICE, "-r", RATE, "-o", aiff, narr)
        d = dur(aiff) + PAD
        draw().save(png)
        if i == 0:
            shutil.copy(png, os.path.join(OUT, v["slug"] + "-poster.png"))
        run("ffmpeg", "-y", "-loop", "1", "-framerate", "30", "-i", png, "-i", aiff, "-t", f"{d:.3f}", "-af", f"apad=pad_dur={PAD}",
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "128k", mp4)
        clips.append(mp4)
        cues.append((t, t + d - PAD, narr)); t += d
    lst = f"{tmp}/list.txt"
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    final = os.path.join(OUT, v["slug"] + ".mp4")
    run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", final)
    with open(os.path.join(OUT, v["slug"] + ".vtt"), "w") as f:
        f.write("WEBVTT\n\n")
        for a, b, txt in cues:
            f.write(f"{ts(a)} --> {ts(b)}\n{txt}\n\n")
    shutil.rmtree(tmp)
    print(v["slug"], f"{t:.0f}s", f"{os.path.getsize(final) / 1e6:.1f} MB")


if __name__ == "__main__":
    want = sys.argv[1:]
    for v in VIDEOS:
        if not want or v["slug"] in want:
            build(v)
