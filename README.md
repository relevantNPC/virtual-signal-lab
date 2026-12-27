# Virtual Signal Analysis Lab

A Python simulation of an electronics bench — signal generator, oscilloscope, spectrum analyser and filter — built to *see* how signals behave while studying electrical engineering, and to approximate voltage behaviour (including spikes) for a hardware clip-on device for electrical maintenance workers.

## What it does
- **Signal generator:** sine, square and PWM waveforms with duty-cycle control
- **Two-channel oscilloscope view** with Vmax / Vmin / Vpp / RMS measurements
- **Distortion & noise:** 3rd-harmonic distortion and Gaussian measurement noise
- **FFT spectrum analyser:** identifies frequency components and amplitudes (e.g. 50 Hz at 5 V, 150 Hz at 1 V)
- **RC low-pass filter simulation:** attenuation and phase lag vs frequency
- **Interactive lab bench** (`labbench.py`): sliders for amplitude, frequency, harmonic and noise with live DSO + FFT views
- **Spike protection simulation:** TVS clamp behaviour on a 40 V transient
- **CSV capture:** save and reload waveforms with Pandas

## Tech
Python · NumPy · Pandas · Matplotlib

## Run
```bash
pip install numpy pandas matplotlib
python labbench.py
