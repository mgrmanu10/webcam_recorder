import os
from datetime import datetime, timezone


def _get_device_names():
    try:
        from pygrabber.dshow_graph import FilterGraph

        graph = FilterGraph()
        return graph.get_input_devices()
    except ImportError:
        return []


def enumerate_cameras(max_index=10):
    import cv2

    names = _get_device_names()

    cameras = {}
    for i in range(max_index):
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            label = names[i] if i < len(names) else f"Camera {i}"
            cameras[i] = label
            cap.release()

    return cameras


def utc_timestamp():
    now = datetime.now(timezone.utc)
    ms = f"{now.microsecond // 1000:03d}"
    return now.strftime("%Y-%m-%dT%H:%M:%S.") + ms + "Z"


def timestamp_dir_name(ts):
    return ts.replace("T", "_").replace(":", "").replace(".", "_")[:-1]


def create_output_dir(base_dir, timestamp):
    dir_name = timestamp_dir_name(timestamp)
    path = os.path.join(base_dir, dir_name)
    os.makedirs(path, exist_ok=True)
    return path
