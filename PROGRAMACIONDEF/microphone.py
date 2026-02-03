import sounddevice as sd
import numpy as np


devices = sd.query_devices()
import sounddevice as sd


print(sd.query_devices())
print("Default device:", sd.default.device)
print("=== HOST APIS ===")
for i, api in enumerate(sd.query_hostapis()):
    print(i, api["name"])


print("\n=== DEVICES ===")
for i, dev in enumerate(sd.query_devices()):
    print(
        i,
        dev['name'],
        "| hostapi:", dev['hostapi'],
        "| max_input_channels:", dev['max_input_channels']
    )


for idx, dev in enumerate(devices):
    if dev['max_input_channels'] > 0:
        fs = int(dev['default_samplerate'] or 44100)
        print(f"\nProbando dispositivo {idx}: {dev['name']} (fs={fs})")
        try:
            audio = sd.rec(int(1.0 * fs),
                           samplerate=fs,
                           channels=1,
                           device=idx)
            sd.wait()
            rms = float(np.sqrt(np.mean(audio**2)))
            print("  RMS:", rms)
        except Exception as e:
            print("  ERROR:", e)

