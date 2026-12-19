import queue
import time
from typing import List, Optional, Tuple
import numpy as np
import sounddevice as sd

from audio.scales import map_to_note
from audio.voice import SynthVoice
from config.settings import (
    AUDIO_BLOCK_SIZE,
    AUDIO_MASTER_GAIN,
    AUDIO_MAX_VOICES,
    AUDIO_MIN_BIT_GAP_S,
    AUDIO_SAMPLE_RATE,
)

SpikeEvent = Tuple[float, float, int]  # (rssi_delta, spread_delta, pkts)


class WifiSynthEngine:
    """Plays short stereo bits only when triggered by visible 3D wave spikes."""

    def __init__(self) -> None:
        self._sr = AUDIO_SAMPLE_RATE
        self._gain = AUDIO_MASTER_GAIN
        self._voices: List[SynthVoice] = []
        self._events: "queue.SimpleQueue[SpikeEvent]" = queue.SimpleQueue()
        self._last_trigger = 0.0
        self._stream: Optional[sd.OutputStream] = None

    def start(self) -> None:
        self._stream = sd.OutputStream(
            samplerate=self._sr,
            blocksize=AUDIO_BLOCK_SIZE,
            channels=2,
            dtype="float32",
            callback=self._callback,
        )
        self._stream.start()
        print("Audio synth started (spike-triggered bits).")

    def stop(self) -> None:
        if self._stream is not None:
            self._stream.stop()
            self._stream.close()
            self._stream = None

    def trigger_bit(self, rssi_delta: float, spread_delta: float, pkts: int) -> None:
        """Queue one short note synced to a rendered 3D spike."""
        now = time.monotonic()
        if now - self._last_trigger < AUDIO_MIN_BIT_GAP_S:
            return
        self._last_trigger = now
        self._events.put_nowait((rssi_delta, spread_delta, pkts))

    def _drain_events(self) -> None:
        while True:
            try:
                rssi_delta, spread_delta, pkts = self._events.get_nowait()
            except queue.Empty:
                break
            freq, amp, decay, pan = map_to_note(rssi_delta, spread_delta, pkts)
            self._voices.append(SynthVoice(freq, amp, decay, pan))
            self._voices = self._voices[-AUDIO_MAX_VOICES:]

    def _callback(self, outdata: np.ndarray, frames: int, _t: object, _status: object) -> None:
        self._drain_events()
        if not self._voices:
            outdata.fill(0.0)
            return

        left = np.zeros(frames, dtype=np.float32)
        right = np.zeros(frames, dtype=np.float32)
        alive: List[SynthVoice] = []

        for voice in self._voices:
            sig = voice.render(frames, self._sr)
            left += sig * (1.0 - voice.pan)
            right += sig * voice.pan
            if voice.is_alive(self._sr):
                alive.append(voice)

        self._voices = alive
        outdata[:, 0] = np.tanh(left * self._gain)
        outdata[:, 1] = np.tanh(right * self._gain)