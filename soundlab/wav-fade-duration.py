import wave
import numpy as np
import matplotlib.pyplot as plt

wav_file  = r"C:\Users\is_olson\Music\river-ambient\02 Calming Babbling Brook for Stress Relief.wav"
# wav_file = r"C:\Users\is_olson\Music\river-ambient\03 Restful, Flowing Mountain Stream.wav"
# wav_file = r"C:\Users\is_olson\Music\river-ambient\06 A Murmuring Sound of a Mountain Stream for Deep Relaxation.wav"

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
#
# trim_start = 10.0  # example
# trim_end   = 10.0    # example
trim_start = 4.0  # example
trim_end   = 6.0    # example

trimmed = data[
    int(trim_start * sample_rate):
    len(data) - int(trim_end * sample_rate)
]

# Compare the loop point beginning and ending
loop_check_sec = 3

samples = loop_check_sec * sample_rate

start = trimmed[:samples]
end = trimmed[-samples:]

print(
    "Start RMS:",
    np.sqrt(np.mean(start.astype(np.float64)**2))
)

print(
    "End RMS:",
    np.sqrt(np.mean(end.astype(np.float64)**2))
)

'''
Example:
Start RMS: 6036.7182166958255
End RMS: 6143.390693436284
'''

seconds = 5
samples = seconds * sample_rate

plt.figure(figsize=(12,4))

plt.plot(trimmed[:samples], label="Beginning")
plt.plot(trimmed[-samples:], label="End")

plt.legend()
plt.title("Loop Point Comparison")
plt.show()
