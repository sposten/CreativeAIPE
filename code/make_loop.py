"""Turn an exported instrumental into a seamless loop for a game or web page.

It trims the file to a whole number of bars, then fades the last few
milliseconds into the first few (an equal-power crossfade) so the jump from
the end back to the start doesn't click.

    uv run --with numpy python code/make_loop.py --demo out/demo.wav
    uv run --with numpy python code/make_loop.py out/demo.wav out/demo_loop.wav --bpm 100 --bars 4

Input: 16-bit PCM WAV (export WAV from Suno or your DAW). Output: same format.
"""
import argparse
from pathlib import Path
import wave

import numpy as np


def read_wav(path):
    with wave.open(str(path), "rb") as w:
        if w.getsampwidth() != 2:
            raise SystemExit("need 16-bit PCM WAV; re-export as WAV 16-bit")
        rate, ch = w.getframerate(), w.getnchannels()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")
    return rate, data.reshape(-1, ch).astype(np.float64) / 32768.0


def write_wav(path, rate, x):
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm.tobytes())


def seam_jump(x):
    """How big the step is when playback wraps from the last sample to the first."""
    return float(np.max(np.abs(x[-1] - x[0])))


def demo(path, rate=44100, seconds=10.3):
    """A made-up 100 BPM chord pad that deliberately doesn't end where it starts."""
    t = np.arange(int(rate * seconds)) / rate
    tone = sum(np.sin(2 * np.pi * f * t) for f in (220.0, 277.18, 329.63)) / 3
    pulse = 0.6 + 0.4 * np.sin(2 * np.pi * (100 / 60) * t)   # wobble on the beat
    x = 0.5 * tone * pulse
    write_wav(path, rate, np.stack([x, x], axis=1))
    print(f"wrote demo {path} ({seconds} s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst", nargs="?")
    ap.add_argument("--demo", action="store_true", help="write a demo WAV to SRC and stop")
    ap.add_argument("--bpm", type=float, default=100)
    ap.add_argument("--bars", type=int, default=4, help="loop length in 4/4 bars")
    ap.add_argument("--fade-ms", type=float, default=40)
    a = ap.parse_args()
    if a.demo:
        return demo(a.src)
    if not a.dst:
        ap.error("the following arguments are required: dst (unless --demo is used)")

    rate, x = read_wav(a.src)
    loop_len = int(round(a.bars * 4 * 60 / a.bpm * rate))   # samples in N bars of 4/4
    fade = int(a.fade_ms / 1000 * rate)
    if len(x) < loop_len + fade:
        raise SystemExit(f"file too short: need {(loop_len + fade) / rate:.2f} s")

    body = x[:loop_len].copy()
    tail = x[loop_len:loop_len + fade]          # what would have played next
    k = np.linspace(0, 1, fade)[:, None]
    # equal-power crossfade: the tail fades out while the start fades in
    body[:fade] = body[:fade] * np.sin(k * np.pi / 2) + tail * np.cos(k * np.pi / 2)

    print(f"loop: {a.bars} bars at {a.bpm:g} BPM = {loop_len / rate:.3f} s, fade {a.fade_ms:g} ms")
    print(f"seam jump before: {seam_jump(x[:loop_len]):.4f}   after: {seam_jump(body):.4f}")
    write_wav(a.dst, rate, body)
    print(f"wrote {a.dst}")


if __name__ == "__main__":
    main()
