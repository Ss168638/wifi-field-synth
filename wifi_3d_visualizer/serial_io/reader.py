import threading
import serial

from config.settings import SERIAL_TIMEOUT
from serial_io.parser import WifiSample, parse_csv_line


class SerialReader:
    """Reads ESP8266 CSV telemetry on a daemon thread."""

    def __init__(self, port: str, baud_rate: int) -> None:
        self._port = port
        self._baud_rate = baud_rate
        self._latest = WifiSample()
        self._lock = threading.Lock()
        self._stop_event = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True)

    def start(self) -> None:
        self._thread.start()

    def stop(self) -> None:
        self._stop_event.set()

    def get_latest(self) -> WifiSample:
        with self._lock:
            return self._latest

    def _run(self) -> None:
        try:
            ser = serial.Serial(self._port, self._baud_rate, timeout=SERIAL_TIMEOUT)
            print(f"Connected to {self._port} at {self._baud_rate} baud.")
        except serial.SerialException as exc:
            print(f"Could not open {self._port}: {exc}")
            return

        with ser:
            while not self._stop_event.is_set():
                raw = ser.readline().decode("utf-8", errors="ignore")
                sample = parse_csv_line(raw)
                if sample is not None:
                    with self._lock:
                        self._latest = sample