# Video to Frames

A simple, reliable utility that extracts sequential image frames from a video file using **ffmpeg**.

This tool is designed to be:
- easy to run
- portable across systems
- explicit about what it does
- friendly to both technical and non-technical users

It takes a video file, samples frames at a chosen FPS, and saves them as numbered images in a clean, timestamped folder.

---

## What it does

- Prompts the user for a video file path (paste from anywhere)
- Extracts frames at a configurable frames-per-second rate
- Names frames sequentially (`frame_000001.png`, `frame_000002.png`, …)
- Creates a unique output folder per run (timestamped)
- Uses `ffmpeg` if available on PATH
- If not, asks once for the ffmpeg path and saves it for future runs
- Prints a clear summary of what was generated

---

## Requirements

- **Python 3.10+**
- **ffmpeg**

### Installing ffmpeg (Windows)
Download a static build from:
https://www.gyan.dev/ffmpeg/builds/

Extract it somewhere permanent (for example):
C:\ffmpeg\bin\ffmpeg.exe


You can either:
- add ffmpeg to your system PATH, or
- paste the full path when the tool asks (it will remember it)

---

## Usage

From the folder containing `extract_frames.py`:

```bash
python extract_frames.py

You will be prompted to paste the full path to a video file, for example:
C:\Users\YourName\Videos\example.mov

On first run, if ffmpeg is not found on PATH, you will also be prompted for the path to ffmpeg.exe.

---

## Output Structure

output/
  frames/
    example_2026-01-01_21-43-12/
      frame_000001.png
      frame_000002.png
      frame_000003.png
      ...
Each run creates a new time stamped folder to prevent overwriting previous output.

---

## Configuration

-Frame rate is controlled in the script via the fps variable.
-ffmpeg location is stored in config.json after first setup.
-Both files are intentionally simple and easy to inspect.

---

## Common Use Cases

-Thumbnail selection
-Frame-by-frame video analysis
-GIF and meme creation pipelines
-Animation and rotoscoping reference
-Dataset generation and sampling

---

## License

MIT License
