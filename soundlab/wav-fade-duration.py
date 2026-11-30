import wave
import numpy as np
import matplotlib.pyplot as plt

wav_file = r"C:\Users\is_olson\Music\river-ambient\03 Restful, Flowing Mountain Stream.wav"

with wave.open(wav_file, "rb") as wf:
    sample_rate = wf.getframerate()
    channels = wf.getnchannels()

    data = np.frombuffer(
        wf.readframes(wf.getnframes()),
        dtype=np.int16
    )

if channels == 2:
    data = data.reshape(-1, 2)
    data = data.mean(axis=1)

window_sec = 0.25
window_size = int(window_sec * sample_rate)

rms = []

for i in range(0, len(data), window_size):
    chunk = data[i:i+window_size]

    if len(chunk):
        rms.append(
            np.sqrt(np.mean(chunk.astype(np.float64)**2))
        )

rms = np.array(rms)

nominal_level = np.median(rms)

fade_in_idx = np.where(rms >= nominal_level * 0.95)[0][0]
fade_out_idx = np.where(rms[::-1] >= nominal_level * 0.95)[0][0]

fade_in_sec = fade_in_idx * window_sec
fade_out_sec = fade_out_idx * window_sec

print(f"Fade in ≈ {fade_in_sec:.1f} sec")
print(f"Fade out ≈ {fade_out_sec:.1f} sec")

'''
Example:
Fade in ≈ 4.0 sec
Fade out ≈ 6.0 sec
'''

seconds = 5
samples = seconds * sample_rate

plt.figure(figsize=(12,4))

plt.plot(trimmed[:samples], label="Beginning")
plt.plot(trimmed[-samples:], label="End")

plt.legend()
plt.title("Loop Point Comparison")
plt.show()
