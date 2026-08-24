import wave
import math
import struct
import random
import os

os.makedirs(r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\audio\effects", exist_ok=True)
SAMPLE_RATE = 44100

def write_wav(filename, samples, sample_rate=SAMPLE_RATE):
    filepath = os.path.join(r"C:\Users\Kenny\.gemini\antigravity\scratch\bexruz-birthday\audio\effects", filename)
    with wave.open(filepath, 'w') as wav_file:
        wav_file.setnchannels(2) # Stereo
        wav_file.setsampwidth(2) # 16-bit
        wav_file.setframerate(sample_rate)
        
        packed_data = bytearray()
        for left, right in samples:
            # Clamp to 16-bit signed integer
            left_int = max(-32767, min(32767, int(left * 32767)))
            right_int = max(-32767, min(32767, int(right * 32767)))
            packed_data.extend(struct.pack('<hh', left_int, right_int))
        wav_file.writeframes(packed_data)
    print(f"Generated {filename}: {len(samples)} frames")

# 1. Generate 6 distinct Juicy ASMR Bubble/Balloon Pops (Kalimba/Water Drop/Plop)
def gen_pop(base_freq, filename):
    duration = 0.38
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        # Fast organic pitch drop
        freq = base_freq * math.exp(-t * 14.0) + base_freq * 0.4
        
        # Soft transient pop click
        pop_click = math.sin(2 * math.pi * 3200 * t) * math.exp(-t * 220) * 0.4 if t < 0.03 else 0
        
        # Resonant cavity tone (Sine + 2nd Harmonic + Warm Sub)
        main_tone = math.sin(2 * math.pi * freq * t) * math.exp(-t * 12.0) * 0.7
        harmonic = math.sin(2 * math.pi * freq * 2.01 * t) * math.exp(-t * 22.0) * 0.25
        sub = math.sin(2 * math.pi * freq * 0.5 * t) * math.exp(-t * 10.0) * 0.15
        
        env = math.exp(-t * 11.0)
        signal = (pop_click + main_tone + harmonic + sub) * env
        
        # Slight stereo spread
        left = signal * (0.9 + 0.1 * math.sin(t * 50))
        right = signal * (0.9 - 0.1 * math.sin(t * 50))
        samples.append((left, right))
    write_wav(filename, samples)

gen_pop(620, "pop_1.wav")
gen_pop(740, "pop_2.wav")
gen_pop(880, "pop_3.wav")
gen_pop(1040, "pop_4.wav")
gen_pop(1200, "pop_5.wav")
gen_pop(1380, "pop_6.wav")

# 2. Generate Magic Celestial Fairy Chime (Unbox & Grand Fireworks)
def gen_magic_chime(filename):
    duration = 2.4
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    
    # Harp glissando frequencies
    notes = [523.25, 659.25, 783.99, 1046.50, 1318.51, 1567.98, 2093.00, 2637.02]
    
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        sig_l = 0
        sig_r = 0
        
        for idx, f in enumerate(notes):
            note_start = idx * 0.08
            if t >= note_start:
                nt = t - note_start
                env = math.exp(-nt * 3.5) if nt < 1.8 else 0
                chime = math.sin(2 * math.pi * f * nt) * env * 0.2
                # Overtone bell ring
                bell = math.sin(2 * math.pi * f * 2.76 * nt) * math.exp(-nt * 8.0) * 0.08
                
                pan = idx / (len(notes) - 1) # Pan left to right
                sig_l += (chime + bell) * (1 - pan * 0.7)
                sig_r += (chime + bell) * (0.3 + pan * 0.7)
                
        # Add subtle sparkle shimmer
        if t < 1.6:
            sparkle = (random.random() - 0.5) * 0.03 * math.exp(-t * 2.0)
            sig_l += sparkle
            sig_r += sparkle
            
        samples.append((sig_l * 0.85, sig_r * 0.85))
    write_wav(filename, samples)

gen_magic_chime("magic_chime.wav")

# 3. Generate ASMR Candle Blow & Warm Singing Bowl
def gen_candle_blow(filename):
    duration = 2.2
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    
    # Generate smoothed breath noise + singing bowl
    last_noise = 0
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        
        # Soft breath whoosh (lowpass noise)
        white = (random.random() * 2 - 1)
        last_noise = last_noise * 0.85 + white * 0.15 # Lowpass filter
        breath_env = math.sin(math.pi * min(1.0, t / 0.45)) if t < 0.45 else math.exp(-(t - 0.45) * 6.0)
        breath = last_noise * breath_env * 0.28
        
        # Tibetan bowl harmonic tone (starts at 0.15s)
        bowl = 0
        if t > 0.1:
            bt = t - 0.1
            f_bowl = 330.0 # E4 warm soothing
            bowl_env = math.exp(-bt * 1.8)
            bowl = (math.sin(2 * math.pi * f_bowl * bt) * 0.35 + 
                    math.sin(2 * math.pi * f_bowl * 2.02 * bt) * 0.1 +
                    math.sin(2 * math.pi * f_bowl * 3.01 * bt) * 0.04) * bowl_env
                    
        sig = breath + bowl
        samples.append((sig * 0.9, sig * 0.9))
    write_wav(filename, samples)

gen_candle_blow("candle_blow.wav")

# 4. Generate Cheering Applause & Whistles (Celebration sound)
def gen_applause(filename):
    duration = 2.6
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    
    claps = []
    for _ in range(80):
        claps.append((random.uniform(0.1, 2.0), random.uniform(0.05, 0.15), random.uniform(0.2, 0.8)))
        
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        total_l = 0
        total_r = 0
        
        for c_time, c_dur, c_pan in claps:
            if c_time <= t < c_time + c_dur:
                ct = t - c_time
                env = math.exp(-ct * 50.0)
                clap_sound = (random.random() * 2 - 1) * env * 0.08
                total_l += clap_sound * (1 - c_pan)
                total_r += clap_sound * c_pan
                
        # Overall volume envelope
        master_env = math.sin(math.pi * min(1.0, t / 0.5)) if t < 0.5 else math.exp(-(t - 0.5) * 1.2)
        samples.append((total_l * master_env, total_r * master_env))
    write_wav(filename, samples)

gen_applause("applause.wav")

# 5. Generate Real ASMR Scratch sound
def gen_scratch(filename):
    duration = 0.18
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    last_val = 0
    
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        raw = random.random() * 2 - 1
        last_val = last_val * 0.65 + raw * 0.35 # Bandpass-ish
        env = math.sin(math.pi * t / duration)
        sig = last_val * env * 0.22
        samples.append((sig, sig))
    write_wav(filename, samples)

gen_scratch("scratch.wav")

# 6. Generate Zen Click
def gen_click(filename):
    duration = 0.08
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        freq = 1400 * math.exp(-t * 55)
        sig = math.sin(2 * math.pi * freq * t) * math.exp(-t * 60) * 0.25
        samples.append((sig, sig))
    write_wav(filename, samples)

gen_click("click.wav")
