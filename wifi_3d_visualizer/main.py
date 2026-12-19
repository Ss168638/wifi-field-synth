from audio.synth import WifiSynthEngine
from config.settings import AUDIO_ENABLED, BAUD_RATE, SERIAL_PORT
from serial_io.reader import SerialReader
from visualizer.renderer import Wifi3DRenderer


def main() -> None:
    reader = SerialReader(port=SERIAL_PORT, baud_rate=BAUD_RATE)
    reader.start()

    synth = WifiSynthEngine() if AUDIO_ENABLED else None
    if synth is not None:
        try:
            synth.start()
        except Exception as exc:
            print(f"Audio synth unavailable: {exc}")
            synth = None

    try:
        renderer = Wifi3DRenderer(
            data_source=reader.get_latest,
            on_spike=synth.trigger_bit if synth is not None else None,
        )
        renderer.run()
    finally:
        if synth is not None:
            synth.stop()
        reader.stop()


if __name__ == "__main__":
    main()