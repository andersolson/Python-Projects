# Script makes a mix file using FFT analysis to find dominant wave frequency in WAV file anc generate
# a beat frequency that matches

import numpy as np
import wave

# FFT analysis
def find_dominant_frequency(audio, sample_rate,
                            min_freq=80,
                            max_freq=750):

    # Convert stereo to mono
    mono = audio.mean(axis=1)

    # Use first 120 seconds for faster analysis
    samples_to_analyze = min(
        len(mono),
        sample_rate * 120
    )

    mono = mono[:samples_to_analyze]

    # FFT
    fft = np.fft.rfft(mono)

    freqs = np.fft.rfftfreq(
        len(mono),
        d=1/sample_rate
    )

    magnitude = np.abs(fft)

    # Restrict search range
    mask = (
        (freqs >= min_freq)
        &
        (freqs <= max_freq)
    )

    filtered_freqs = freqs[mask]
    filtered_mag = magnitude[mask]

    dominant_freq = filtered_freqs[
        np.argmax(filtered_mag)
    ]

    return round(dominant_freq)

# ---------------------------------------------------
# Load Ambient File
# ---------------------------------------------------

# AMBIENT_FILE = r"C:\Users\is_olson\Music\focus-mix\ambient_trimmed.wav"
# AMBIENT_FILE = r"C:\Users\is_olson\Music\relax-mix\ambient_trimmed.wav"
AMBIENT_FILE = r"C:\Users\is_olson\Music\growth-mix\ambient_trimmed.wav"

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

BASE_FREQ = find_dominant_frequency(
    ambient,
    sample_rate
)

print(
    f"Detected dominant ambient frequency: "
    f"{BASE_FREQ} Hz"
)

duration = frame_count / sample_rate

print(f"Duration: {duration:.2f} seconds")

# ---------------------------
# Beat Frequency Presets
# ---------------------------

# BEAT_FREQ = 5   # Deep Relaxation
# BEAT_FREQ = 6   # Anxiety Reduction
# BEAT_FREQ = 8   # Relaxation
# BEAT_FREQ = 10  # Relaxed Focus
# BEAT_FREQ = 14    # Deep Work
BEAT_FREQ = 15  # Strong Focus

# ---------------------------------------------------
# Configuration
# ---------------------------------------------------

# Define frequency for left ear and right ear based on input variables
LEFT_FREQ = BASE_FREQ
RIGHT_FREQ = BASE_FREQ + BEAT_FREQ

# Volume settings for ambient-to-binaural mix
AMBIENT_VOLUME = 0.95
BINAURAL_VOLUME = 0.05
# BINAURAL_VOLUME = 0.02 # Suggested

print(
    f"Left Carrier : {LEFT_FREQ} Hz"
)

print(
    f"Right Carrier: {RIGHT_FREQ} Hz"
)

print(
    f"Beat Frequency: {BEAT_FREQ} Hz"
)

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

# Anxiety / Relaxation Tracks
# OUTPUT_FILE = r"C:\Users\is_olson\Music\relax-mix\Mountain_Stream_Anxiety_Reduction_FFT_6hz.wav"

# Work / Focus Tracks
# OUTPUT_FILE = r"C:\Users\is_olson\Music\focus-mix\Mountain_Stream_Deep_Work_FFT_14hz.wav"

# Growth Stimulation Tracks
OUTPUT_FILE = r"C:\Users\is_olson\Music\growth-mix\Babbling_Brook_Growth_Stimulation_FFT_15hz.wav"

with wave.open(OUTPUT_FILE, "wb") as wf:

    wf.setnchannels(2)
    wf.setsampwidth(sample_width)
    wf.setframerate(sample_rate)

    wf.writeframes(
        mixed.tobytes()
    )

print("Saved:", OUTPUT_FILE)
