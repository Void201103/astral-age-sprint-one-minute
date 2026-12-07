#!/usr/bin/env python3
"""Original synth soundtrack for the Astral Age pilot.

Everything here is synthesized from scratch with numpy: no samples,
no borrowed loops, no external audio. A slow New Age pad (Am - F - C - G,
15 seconds per chord) under a sparse pentatonic bell arpeggio, with a soft
sub-bass root. Deterministic: same input, same WAV every run.

Usage: python3 synth_audio.py [output.wav] [seconds]
"""
import math
import struct
import sys
import wave

import numpy as np

SR = 44100


def _sine(freq, t):
    return np.sin(2.0 * np.pi * freq * t)


def _pad_chord(freqs, n, sr=SR):
    """One pad chord: detuned sines per note, slow attack, gentle release."""
    t = np.arange(n, dtype=np.float64) / sr
    out = np.zeros(n, dtype=np.float64)
    for f in freqs:
        out += 0.5 * _sine(f, t) + 0.5 * _sine(f * 1.003, t)
        out += 0.25 * _sine(f * 2.0, t)  # soft octave shimmer
    attack = int(2.0 * sr)
    release = int(3.0 * sr)
    env = np.ones(n, dtype=np.float64)
    env[:attack] = np.linspace(0.0, 1.0, attack) ** 2
    env[-release:] = np.linspace(1.0, 0.0, release) ** 2
    return out * env


def _bell(freq, n, sr=SR, decay=1.4):
    """A bell note: sine + inharmonic partials, exponential decay."""
    t = np.arange(n, dtype=np.float64) / sr
    env = np.exp(-t / decay)
    return (
        0.6 * _sine(freq, t)
        + 0.25 * _sine(freq * 2.76, t)
        + 0.15 * _sine(freq * 5.40, t)
    ) * env


def build(seconds=60.0):
    n = int(seconds * SR)
    t = np.arange(n, dtype=np.float64) / SR

    # --- Pad: Am - F - C - G, 15 s each, crossfaded 3 s at the joints. ---
    chords = [
        [110.00, 130.81, 164.81, 220.00, 329.63],  # Am
        [87.31, 110.00, 130.81, 174.61, 220.00],   # F
        [130.81, 164.81, 196.00, 261.63, 329.63],  # C
        [98.00, 123.47, 146.83, 196.00, 246.94],   # G
    ]
    chord_len = seconds / len(chords)
    pad = np.zeros(n, dtype=np.float64)
    for i, freqs in enumerate(chords):
        start = int(i * chord_len * SR)
        seg_n = int((chord_len + 3.0) * SR)  # 3 s tail overlaps the next chord
        seg = _pad_chord(freqs, min(seg_n, n - start))
        end = start + len(seg)
        pad[start:end] += seg * 0.16
    # Slow breathing LFO on the pad.
    pad *= 0.85 + 0.15 * np.sin(2.0 * np.pi * t / 12.0)

    # --- Sub-bass root, one octave below each chord root. ---
    roots = [55.00, 43.65, 65.41, 49.00]
    bass = np.zeros(n, dtype=np.float64)
    for i, r in enumerate(roots):
        start = int(i * chord_len * SR)
        seg_n = int((chord_len + 3.0) * SR)
        seg_t = np.arange(min(seg_n, n - start), dtype=np.float64) / SR
        seg = _sine(r, seg_t) + 0.3 * _sine(r * 2.0, seg_t)
        end = start + len(seg)
        bass[start:end] += seg * 0.20

    # --- Pentatonic bell arpeggio, deterministic pattern, every 0.75 s. ---
    scale = [440.00, 523.25, 587.33, 659.25, 783.99, 880.00]
    pattern = [0, 2, 4, 5, 3, 4, 1, 2, 0, 3, 5, 4, 2, 1, 4, 3]
    arp = np.zeros(n, dtype=np.float64)
    step = 0.75
    k = 0
    while k * step < seconds - 2.0:
        start = int(k * step * SR)
        note = scale[pattern[k % len(pattern)]]
        seg_n = int(2.5 * SR)
        seg = _bell(note, min(seg_n, n - start))
        end = start + len(seg)
        arp[start:end] += seg * 0.22
        k += 1

    # --- Stereo: pad detuned L/R, arpeggio alternating sides. ---
    left = pad * 0.98 + bass + arp
    right = pad * 1.02 + bass + arp * 0.92
    # Gentle stereo shimmer on the pad (slow chorus).
    shimmer = 0.05 * np.sin(2.0 * np.pi * 1320.0 * t + 0.4 * np.sin(2.0 * np.pi * t / 9.0))
    left += shimmer
    right += shimmer * 0.8

    stereo = np.stack([left, right], axis=1)
    peak = np.max(np.abs(stereo))
    stereo = stereo / peak * 0.72  # normalize peak to -2.9 dBFS
    # 200 ms fade in / 2 s fade out so the file starts and ends clean.
    fade_in = int(0.2 * SR)
    fade_out = int(2.0 * SR)
    stereo[:fade_in] *= np.linspace(0.0, 1.0, fade_in)[:, None]
    stereo[-fade_out:] *= np.linspace(1.0, 0.0, fade_out)[:, None]
    return (stereo * 32767).astype(np.int16)


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "audio.wav"
    seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    pcm = build(seconds)
    with wave.open(out_path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out_path)


if __name__ == "__main__":
    main()
