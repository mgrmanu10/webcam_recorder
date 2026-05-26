# Webcam Recorder

This project contains a Python script that records webcam video and saves it in `.mp4` format.

When the application opens, a window appears where you can select the device to use for recording. The list shows the connected devices that have been detected.

Once a device is selected and **Start** is pressed, the recording is saved automatically (the camera is not shown to the user). When **Stop** is pressed, the recording is stored in the `media` folder, inside a directory named with the recording timestamp.

Each recording (generated in the folder "media") includes:

- The video in `.mp4` format
- A `.json` file with:
	- The UTC start time of the recording (`YYYY:MM:DD:xxxZ`)
	- The UTC end time of the recording
	- The resolution used for the recording

## Create and use a `.venv` environment

On Windows, from the project folder, you can create and activate the virtual environment with these PowerShell commands:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation because of the execution policy, run this first and then activate the environment again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Once the environment is active, you can run the application with:

```powershell
python main.py
```

To exit the virtual environment:

```powershell
deactivate
```

On Linux, use these commands from the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
deactivate
```

On macOS, the same commands work in Terminal:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
deactivate
```
