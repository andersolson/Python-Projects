# Inspect a WAV file for metadata and fade in/out timing based on volume

import wave
import numpy as np
import matplotlib.pyplot as plt


wav_file = r"C:\Users\is_olson\Music\river-ambient\03 Restful, Flowing Mountain Stream.wav"

with wave.open(wav_file, "rb") as wf:
    print("Channels:", wf.getnchannels())
    print("Sample Width:", wf.getsampwidth())
    print("Sample Rate:", wf.getframerate())
    print("Frames:", wf.getnframes())
    print("Duration (sec):", wf.getnframes() / wf.getframerate())

'''
Example:

Channels: 2
Sample Width: 2
Sample Rate: 44100
Frames: 26107200
Duration (sec): 592.0

'''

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

window_size = int(sample_rate * 0.25)

rms = []

for i in range(0, len(data), window_size):
    chunk = data[i:i+window_size]

    if len(chunk):
        rms.append(
            np.sqrt(np.mean(chunk.astype(np.float64)**2))
        )

rms = np.array(rms)

plt.figure(figsize=(14,5))
plt.plot(rms)
plt.title("Volume Profile")
plt.xlabel("0.25 Second Windows")
plt.ylabel("RMS")
plt.grid(True)
plt.show()

