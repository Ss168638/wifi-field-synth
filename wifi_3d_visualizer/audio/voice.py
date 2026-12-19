import numpy as np


class SynthVoice:
    """Short phase-continuous musical bit with fast attack and tight decay."""

    def __init__(self, freq: float, amp: float, decay: float, pan: float) -> None:
        self.freq = freq
        self.amp = amp
        self.decay = decay
        self.pan = pan
        self._phase = 0.0
        self._age = 0

    def render(self, frames: int, sample_rate: int) -> np.ndarray:
        t = np.arange(frames, dtype=np.float32)
        phases = self._phase + (2.0 * np.pi * self.freq / sample_rate) * (t + 1.0)
        self._phase = float(phases[-1] % (2.0 * np.pi))

        elapsed = (self._age + t) / sample_rate
        attack = np.minimum(elapsed / 0.004, 1.0)
        env = self.amp * attack * np.exp(-self.decay * elapsed)
        self._age += frames

        tone = 0.72 * np.sin(phases) + 0.28 * np.sin(2.0 * phases)
        return (tone * env).astype(np.float32)

    def is_alive(self, sample_rate: int) -> bool:
        level = self.amp * np.exp(-self.decay * (self._age / sample_rate))
        return bool(level > 0.006)