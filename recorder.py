import cv2
import json
import os
import threading

from utils import utc_timestamp, create_output_dir


class VideoRecorder(threading.Thread):
    def __init__(self, device_index, base_dir="media"):
        super().__init__(daemon=True)
        self.device_index = device_index
        self.base_dir = base_dir
        self.running = False
        self.cap = None
        self.writer = None
        self.start_time = None
        self.end_time = None
        self.resolution = None
        self.output_dir = None
        self.error = None

    def run(self):
        self.running = True
        try:
            self.start_time = utc_timestamp()
            self.output_dir = create_output_dir(self.base_dir, self.start_time)

            self.cap = cv2.VideoCapture(self.device_index, cv2.CAP_DSHOW)
            if not self.cap.isOpened():
                self.error = f"No se pudo abrir la cámara {self.device_index}"
                self.running = False
                return

            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            self.resolution = f"{width}x{height}"

            fps = self.cap.get(cv2.CAP_PROP_FPS)
            if fps <= 0 or fps > 60:
                fps = 30.0

            video_path = os.path.join(self.output_dir, "video.mp4")
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            self.writer = cv2.VideoWriter(video_path, fourcc, fps, (width, height))

            if not self.writer.isOpened():
                self.error = "No se pudo crear el archivo de vídeo"
                self.running = False
                return

            while self.running:
                ret, frame = self.cap.read()
                if not ret:
                    self.error = "Error al leer frame de la cámara"
                    break
                self.writer.write(frame)

        except Exception as e:
            self.error = str(e)
        finally:
            self._cleanup()

    def stop(self):
        self.running = False

    def _cleanup(self):
        if self.writer:
            self.writer.release()
        if self.cap:
            self.cap.release()
        self.end_time = utc_timestamp()
        self._write_metadata()

    def _write_metadata(self):
        if self.output_dir:
            metadata = {
                "start_utc": self.start_time,
                "end_utc": self.end_time,
                "resolution": self.resolution or "unknown",
            }
            metadata_path = os.path.join(self.output_dir, "metadata.json")
            with open(metadata_path, "w", encoding="utf-8") as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
