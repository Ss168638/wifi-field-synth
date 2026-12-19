import numpy as np

# C minor pentatonic across octaves 3–5
C_MINOR_PENTATONIC = (
    130.81, 155.56, 174.61, 196.00, 233.08,
    261.63, 311.13, 349.23, 392.00, 466.16,
    523.25, 622.25, 698.46, 783.99,
)


def map_to_note(
    rssi_delta: float, spread_delta: float, pkts: int
) -> tuple[float, float, float, float]:
    """Return (freq_hz, amplitude, decay_rate, pan) for a short musical bit."""
    energy = rssi_delta * 0.65 + spread_delta * 0.35
    norm = float(np.clip(energy / 10.0, 0.0, 1.0))
    idx = int(round(norm * (len(C_MINOR_PENTATONIC) - 1)))
    freq = C_MINOR_PENTATONIC[idx]

    amp = 0.25 + 0.50 * norm
    # High decay gives crisp ~120–220 ms plucks instead of continuous overlap
    decay = 15.0 + 13.0 * float(np.clip(pkts / 25.0, 0.0, 1.0))
    pan = 0.2 + 0.6 * (((idx + pkts) % 5) / 4.0)
    return freq, amp, decay, pan