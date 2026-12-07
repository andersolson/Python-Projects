import wave
import numpy as np

INPUT_FILE  = r"C:\Users\is_olson\Music\river-ambient\02 Calming Babbling Brook for Stress Relief.wav"
# INPUT_FILE  = r"C:\Users\is_olson\Music\river-ambient\03 Restful, Flowing Mountain Stream.wav"
# INPUT_FILE  = r"C:\Users\is_olson\Music\river-ambient\06 A Murmuring Sound of a Mountain Stream for Deep Relaxation.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\focus-mix\ambient_trimmed.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\relax-mix\ambient_trimmed.wav"
OUTPUT_FILE = r"C:\Users\is_olson\Music\growth-mix\ambient_trimmed.wav"

# Parameters for trimming off fade in/out
TRIM_START_SEC = 4.2
TRIM_END_SEC   = 4.2

with wave.open(INPUT_FILE, "rb") as wf:
    channels = wf.getnchannels()
    sample_width = wf.getsampwidth()
    sample_rate = wf.getframerate()

    data = np.frombuffer(
        wf.readframes(wf.getnframes()),
        dtype=np.int16
    )

if channels == 2:
    data = data.reshape(-1, 2)

start_sample = int(TRIM_START_SEC * sample_rate)
end_sample = int(TRIM_END_SEC * sample_rate)

trimmed = data[
    start_sample:
    len(data) - end_sample
]

with wave.open(OUTPUT_FILE, "wb") as wf:
    wf.setnchannels(channels)
    wf.setsampwidth(sample_width)
    wf.setframerate(sample_rate)
    wf.writeframes(trimmed.astype(np.int16).tobytes())

print("Saved:", OUTPUT_FILE)