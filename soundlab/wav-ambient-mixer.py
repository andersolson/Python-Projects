import numpy as np
import wave

# ---------------------------------------------------
# Configuration
# ---------------------------------------------------

AMBIENT_FILE = r"C:\Users\is_olson\Music\river-ambient\ambient_trimmed.wav"

# Anxiety / Relaxation Tracks

# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Calm_Alertness_10hz.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Relaxation_8hz.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Anxiety_Reduction_6hz.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Deep_Relaxation_5hz.wav"

# Work / Focus Tracks

# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Relaxed_Focus_10hz.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Deep_Work_14hz.wav"
# OUTPUT_FILE = r"C:\Users\is_olson\Music\river-ambient\Mountain_Stream_Strong_Focus_15hz.wav"

# Anxiety / Relaxation Frequencies

# # Calm Alertness - 10Hz Alpha
# LEFT_FREQ = 100
# RIGHT_FREQ = 110

# # Relaxation - 8Hz Alpha
# LEFT_FREQ = 100
# RIGHT_FREQ = 108

# # Anxiety Reduction - 6Hz Theta
# LEFT_FREQ = 100
# RIGHT_FREQ = 106

# # Deep Relaxation - 5Hz Theta
# LEFT_FREQ = 100
# RIGHT_FREQ = 105

# Work / Focus Frequencies

# # Relaxed Focus - 10Hz
# LEFT_FREQ = 220
# RIGHT_FREQ = 230

# # Deep Work - 14Hz
# LEFT_FREQ = 220
# RIGHT_FREQ = 234

# Strong Focus - 15Hz
LEFT_FREQ = 220
RIGHT_FREQ = 235

# Volume settings for ambient-to-binaural mix
AMBIENT_VOLUME = 0.95
BINAURAL_VOLUME = 0.05
# BINAURAL_VOLUME = 0.02 # Suggested

# ---------------------------------------------------
# Load Ambient File
# ---------------------------------------------------

with wave.open(AMBIENT_FILE, "rb") as wf:

    channels = wf.getnchannels()
    sample_width = wf.getsampwidth()
    sample_rate = wf.getframerate()
    frame_count = wf.getnframes()

    audio = np.frombuffer(
        wf.readframes(frame_count),
        dtype=np.int16
    )

if channels != 2:
    raise ValueError("Ambient WAV must be stereo.")

ambient = audio.reshape(-1, 2).astype(np.float64)

duration = frame_count / sample_rate

print(f"Duration: {duration:.2f} seconds")

# ---------------------------------------------------
# Generate Binaural Tone
# ---------------------------------------------------

t = np.linspace(
    0,
    duration,
    frame_count,
    endpoint=False
)

left_tone = np.sin(
    2 * np.pi * LEFT_FREQ * t
)

right_tone = np.sin(
    2 * np.pi * RIGHT_FREQ * t
)

binaural = np.column_stack(
    (
        left_tone,
        right_tone
    )
)

binaural *= 32767

# ---------------------------------------------------
# Mix
# ---------------------------------------------------

mixed = (
    ambient * AMBIENT_VOLUME
    +
    binaural * BINAURAL_VOLUME
)

# Prevent clipping

peak = np.max(np.abs(mixed))

if peak > 32767:
    mixed *= (32767 / peak)

mixed = mixed.astype(np.int16)

# ---------------------------------------------------
# Save
# ---------------------------------------------------

with wave.open(OUTPUT_FILE, "wb") as wf:

    wf.setnchannels(2)
    wf.setsampwidth(sample_width)
    wf.setframerate(sample_rate)

    wf.writeframes(
        mixed.tobytes()
    )

print("Saved:", OUTPUT_FILE)
