# Use a Fast Fourier Transform (FFT) to reveal the dominant frequencies.

from scipy.io import wavfile
import numpy as np
import matplotlib.pyplot as plt

sample_rate, audio = wavfile.read(r"C:\Users\is_olson\Music\focus-mix\ambient_trimmed.wav"
)

audio = audio.mean(axis=1)

fft = np.fft.rfft(audio)

freqs = np.fft.rfftfreq(
    len(audio),
    d=1/sample_rate
)

magnitude = np.abs(fft)

plt.figure(figsize=(12,6))
plt.plot(freqs, magnitude)

plt.xlim(0,1000)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.title("Ambient Spectrum")

plt.show()