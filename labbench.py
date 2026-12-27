# lab_bench.py — interactive virtual lab
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

t = np.linspace(0, 0.04, 2000, endpoint=False)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7))
plt.subplots_adjust(bottom=0.30, hspace=0.5)

def make_wave(amp, freq, harm, noise):
    wave = amp * np.sin(2 * np.pi * freq * t)
    wave = wave + harm * np.sin(2 * np.pi * 3 * freq * t)
    wave = wave + np.random.normal(0, noise, size=len(t))
    return wave

wave = make_wave(5, 50, 0, 0)
line1, = ax1.plot(t * 1000, wave)
ax1.set_xlabel("Time (ms)")
ax1.set_ylabel("Voltage (V)")
ax1.set_title("DSO view")
ax1.grid(True)
ax1.set_ylim(-8, 8)

dt = t[1] - t[0]
freqs = np.fft.rfftfreq(len(t), d=dt)
mag = np.abs(np.fft.rfft(wave)) / (len(t) / 2)
line2, = ax2.plot(freqs, mag)
ax2.set_xlim(0, 400)
ax2.set_ylim(0, 6)
ax2.set_xlabel("Frequency (Hz)")
ax2.set_ylabel("Amplitude (V)")
ax2.set_title("Spectrum (FFT)")
ax2.grid(True)

ax_amp = plt.axes([0.2, 0.20, 0.6, 0.03])
ax_freq = plt.axes([0.2, 0.15, 0.6, 0.03])
ax_harm = plt.axes([0.2, 0.10, 0.6, 0.03])
ax_noise = plt.axes([0.2, 0.05, 0.6, 0.03])

s_amp = Slider(ax_amp, "Amplitude (V)", 0.1, 10, valinit=5)
s_freq = Slider(ax_freq, "Frequency (Hz)", 10, 200, valinit=50)
s_harm = Slider(ax_harm, "3rd harmonic (V)", 0, 3, valinit=0)
s_noise = Slider(ax_noise, "Noise (V)", 0, 1, valinit=0)

def update(val):
    wave = make_wave(s_amp.val, s_freq.val, s_harm.val, s_noise.val)
    line1.set_ydata(wave)
    mag = np.abs(np.fft.rfft(wave)) / (len(t) / 2)
    line2.set_ydata(mag)
    fig.canvas.draw_idle()

s_amp.on_changed(update)
s_freq.on_changed(update)
s_harm.on_changed(update)
s_noise.on_changed(update)

plt.show()