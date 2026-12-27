import math;
import matplotlib.pyplot as plt;
import numpy as np
from pandas.core.indexes import period;



amplitude = 5;  
frequency = 50;  # in Hz

t = 0.005;
Voltage = amplitude * math.sin(2 * math.pi * frequency * t);
print("At t=",t, "Voltage is =",round(Voltage,2),"V");

print("\nsampling time");

for i in range(11):
    t= i*0.002;                                 
    voltage = amplitude * math.sin(2 * math.pi * frequency * t);
    print("At t=",round(t*1000,1), "Voltage is =",round(voltage,2),"V");

def make_sine(amplitude, frequency, num_samples =101, sampling_time = 0.002):
    samples = [];
    for i in range(num_samples):
        t = i * sampling_time;
        voltage = amplitude * math.sin(2 * math.pi * frequency * t);
        samples.append(round(voltage, 3));
    return samples;


wave1 = make_sine(5, 50);
print("Waveform samples:", wave1);

wave2 = make_sine(3.3, 100);
print("Waveform samples:", wave2);

#step 5: channels and measurements

channel1 = {
    "name": "CH1",
    "amplitude": 5,
    "frequency": 50,
    "samples": make_sine(5, 50, num_samples =101, sampling_time = 0.0002)
}

print(channel1["name"], "settings:", channel1["amplitude"], "V,", channel1["frequency"], "Hz", channel1["samples"]);
print("Vmax", max(channel1["samples"]), "V");
print("Vmin", min(channel1["samples"]), "V");
print("Vpp", max(channel1["samples"]) - min(channel1["samples"]), "V");

#Step 6 — RMS, the measurement that matters

samples = channel1["samples"];
square = [];
for v in samples:
    square.append(v**2);

mean_square = sum(square)/len(square);
Vrms = math.sqrt(mean_square);
print("Vrms", round(Vrms, 3), "V");
print("theory vm/aqrt(2) =", round(5/math.sqrt(2), 3), "V");

#step 7- oscilloscope display

sample= channel1["samples"];
time_ms=[];
for i in range(len(sample)):
    time_ms.append(i*0.2);

plt.plot(time_ms, sample);
plt.title("Oscilloscope Display");
plt.xlabel("Time (ms)");
plt.ylabel("Voltage (V)");
plt.grid(True);
plt.show();

#step 8 - square wave 

def make_square(amplitude, frequency, num_samples =101, sampling_time = 0.0002):
    sample = [];
    period = 1/frequency;
    for i in range(num_samples):
        t = i * sampling_time;
        if (t % period) < (period/2):
                  sample.append(amplitude)
        else:
                  sample.append(-amplitude)
    return sample;
square = make_square(5, 50);
print(square[:15]);  

#step 9 -two channels on one screen 

sine = make_sine(5, 50, num_samples =101, sampling_time = 0.0002);
square = make_square(5, 100, num_samples =101, sampling_time = 0.0002);
time_ms=[]; 
for i in range(len(sine)):
    time_ms.append(i*0.2);

plt.plot(time_ms, sine, label="Sine Wave");
plt.plot(time_ms, square, label="Square Wave");     
plt.title("Oscilloscope Display");
plt.xlabel("Time (ms)");
plt.ylabel("Voltage (V)");
plt.legend();
plt.grid(True);
plt.show();

#step 10 - pwm duty cycle

def make_pwm(amplitude, frequency, num_samples =101, sampling_time = 0.0002, duty = 50):
    sample= [];
    period = 1/frequency;
    for i in range(num_samples):
        t = i * sampling_time;
        if (t % period) < (period * duty / 100):
            sample.append(amplitude);
        else:
            sample.append(0);
    return sample;

pwm = make_pwm(5, 50, num_samples =101, sampling_time = 0.0002, duty = 25);
print("Average voltage of PWM wave:", round(sum(pwm)/len(pwm), 3), "V");
plt.plot(time_ms, pwm, label="PWM Wave");
plt.title("Oscilloscope Display");  
plt.xlabel("Time (ms)");
plt.ylabel("Voltage (V)");
plt.legend();
plt.grid(True);
plt.show();

#step 11 : Numpy 

t = np.linspace(0, 0.02, 101);
sine_np = 5*np.sin(2 * np.pi * 50 * t);

print(t[:5], sine_np[:5]);
print("Max" ,sine_np.max(), "RMS", round(np.sqrt(np.mean(sine_np**2)), 3), "V");

#STEP 12 - Harmonis and noise;

fundamental = 5.0*np.sin(2 * np.pi * 50 * t);
harmonic = 1.0*np.sin(2 * np.pi * 150 * t);
distorted = fundamental + harmonic;

noise = np.random.normal(0,0.1, size = len(t));
distorted_noise = distorted + noise;

plt.plot(t * 1000, distorted, label="With 3rd harmonic")
plt.plot(t * 1000, distorted_noise, label="With noise", alpha=0.7)
plt.xlabel("Time (ms)")
plt.ylabel("Voltage (V)")
plt.grid(True)
plt.legend()
plt.show()

#step 13 - FFT

N = 1000;
t = np.linspace(0, 0.2, N, endpoint=False);
dt = t[1] - t[0];
fundamental = 5.0*np.sin(2 * np.pi * 50 * t);
harmonic = 1.0*np.sin(2 * np.pi * 150 * t);
signal = fundamental + harmonic 
spectrum = np.abs(np.fft.rfft(signal))/(N/2);
frequencies = np.fft.rfftfreq(N, dt);    

peak = np.argmax((spectrum));
print("Dominant frequency:", frequencies[peak], "Hz", "Amplitude:", round(abs(spectrum[peak])/N, 2), "V");

plt.plot(frequencies,spectrum)
plt.xlim(0, 300)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude") 
plt.title("Frequency Spectrum")
plt.grid(True)
plt.show()

#step 14 - RC low pass filter

R = 1000;
C =  C = 2.2e-6;
fc = 1/(2*np.pi*R*C);

print ("Cutoff frequency:", round(fc, 2), "Hz");

alpha = dt/(R*C + dt);
filtered = np.zeros(N);
for i in range(1, N):
    filtered[i] = alpha * signal[i] + (1 - alpha) * filtered[i-1];

plt.plot(t * 1000, signal, label="Input Signal")
plt.plot(t * 1000, filtered, label="Filtered Signal", linewidth=2)
plt.xlabel("Time (ms)")
plt.ylabel("Voltage (V)")
plt.title("RC Low Pass Filter")
plt.legend()
plt.grid(True)
plt.show()

#step 15 - pandas-save and reload captures 

import pandas as pd
capture = pd.DataFrame({
    "Time (ms)": t * 1000,
    "Signal (V)": signal,
    "Filtered (V)": filtered        
}) 
print(capture.head())
print(capture.describe())

capture.to_csv("capture.csv", index=False)

loaded_capture = pd.read_csv("capture.csv")
print("Loaded capture:", len(loaded_capture));
print("Input max:" , round(loaded_capture["Signal (V)"].max(), 2), "V");
print ("Filtered RMS:", round(np.sqrt(np.mean(loaded_capture["Filtered (V)"]**2)), 3), "V");

#step 16 - classes 

import numpy as np

class SignalGenerator:
    def __init__(self, amplitude=5, frequency=50):
        self.amplitude = amplitude
        self.frequency = frequency

    def sine(self, t):
        return self.amplitude * np.sin(2 * np.pi * self.frequency * t)

    def square(self, t):
        period = 1 / self.frequency
        return np.where((t % period) < period / 2, self.amplitude, -self.amplitude)

    def pwm(self, t, duty=0.5):
        period = 1 / self.frequency
        return np.where((t % period) < duty * period, self.amplitude, 0)   
    
class Oscilloscope:
     def measure(self, signal):
        return {
            "Vmax": np.max(signal),
            "Vmin": np.min(signal),
            "Vpp": np.max(signal) - np.min(signal),
            "Vrms": np.sqrt(np.mean(signal**2)),
            "Vmean": np.mean(signal)
        }
     def spectrum   (self, signal, dt):
        N = len(signal)
        spectrum = np.abs(np.fft.rfft(signal)) / (N / 2)
        frequencies = np.fft.rfftfreq(N, dt)
        return frequencies, spectrum




gen1 = SignalGenerator(amplitude=5.0, frequency=50)
gen2 = SignalGenerator(amplitude=3.3, frequency=100)



scope = Oscilloscope()
wave = gen1.sine(t)
print(scope.measure(wave))

#step 18: spike and protection 

# Step 18: Spike and TVS protection
t = np.linspace(0, 0.04, 4000, endpoint=False)
signal = 3.3 * np.sin(2 * np.pi * 50 * t)

spike = np.zeros_like(t)
spike[(t > 0.015) & (t < 0.0155)] = 40   # 40V spike for 0.5 ms
dirty = signal + spike

clamp_level = 3.6
protected = np.clip(dirty, -clamp_level, clamp_level)

print("Max before protection:", dirty.max(), "V")
print("Max after protection:", protected.max(), "V")

plt.plot(t * 1000, dirty, label="With spike, unprotected", alpha=0.6)
plt.plot(t * 1000, protected, label="After TVS clamp 3.6V")
plt.ylim(-6, 12)
plt.xlabel("Time (ms)")
plt.ylabel("Voltage (V)")
plt.grid(True)
plt.legend()
plt.show()