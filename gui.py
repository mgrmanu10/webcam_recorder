import tkinter as tk
from tkinter import ttk, messagebox

from utils import enumerate_cameras
from recorder import VideoRecorder


class RecorderApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Webcam Recorder")
        self.root.resizable(False, False)

        self.recorder = None
        self.cameras = {}

        self._build_ui()
        self._refresh_cameras()

    def run(self):
        self.root.mainloop()

    def _build_ui(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Dispositivo:").pack(anchor=tk.W)

        self.camera_var = tk.StringVar()
        self.camera_combo = ttk.Combobox(
            frame, textvariable=self.camera_var, state="readonly", width=40
        )
        self.camera_combo.pack(fill=tk.X, pady=(5, 10))

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X)

        self.start_btn = ttk.Button(btn_frame, text="Start", command=self._start_recording)
        self.start_btn.pack(side=tk.LEFT, padx=(0, 5))

        self.stop_btn = ttk.Button(
            btn_frame, text="Stop", command=self._stop_recording, state=tk.DISABLED
        )
        self.stop_btn.pack(side=tk.LEFT)

        self.refresh_btn = ttk.Button(btn_frame, text="Refresh", command=self._refresh_cameras)
        self.refresh_btn.pack(side=tk.RIGHT)

        self.status_var = tk.StringVar(value="Ready")
        self.status_label = ttk.Label(frame, textvariable=self.status_var, foreground="gray")
        self.status_label.pack(anchor=tk.W, pady=(10, 0))

    def _refresh_cameras(self):
        self.cameras = enumerate_cameras()
        names = list(self.cameras.values())
        self.camera_combo["values"] = names
        if names:
            self.camera_var.set(names[0])
            self.status_var.set("Ready")
        else:
            self.camera_var.set("")
            self.status_var.set("No se detectaron cámaras")

    def _start_recording(self):
        selection = self.camera_combo.current()
        if selection < 0:
            messagebox.showwarning("Sin selección", "Selecciona una cámara primero.")
            return

        device_index = list(self.cameras.keys())[selection]

        self.recorder = VideoRecorder(device_index)
        self.recorder.start()

        self.start_btn.config(state=tk.DISABLED)
        self.camera_combo.config(state=tk.DISABLED)
        self.refresh_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_var.set("Grabando...")

        self._poll_recorder()

    def _stop_recording(self):
        if self.recorder:
            self.recorder.stop()
            self.stop_btn.config(state=tk.DISABLED)
            self.status_var.set("Finalizando...")

    def _poll_recorder(self):
        if self.recorder and self.recorder.is_alive():
            self.root.after(500, self._poll_recorder)
        else:
            self._on_recording_done()

    def _on_recording_done(self):
        self.stop_btn.config(state=tk.DISABLED)
        self.start_btn.config(state=tk.NORMAL)
        self.camera_combo.config(state="readonly")
        self.refresh_btn.config(state=tk.NORMAL)

        if self.recorder:
            if self.recorder.error:
                messagebox.showerror("Error", self.recorder.error)
                self.status_var.set("Error en la grabación")
            elif self.recorder.output_dir:
                self.status_var.set(f"Guardado en {self.recorder.output_dir}")
            else:
                self.status_var.set("Ready")
