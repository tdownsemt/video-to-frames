from pathlib import Path
import subprocess
from datetime import datetime
import json
import shutil

config_path = Path(__file__).with_name("confic.json")

def get_ffmpeg_path(config_path: Path) -> Path:
    #1) TRY PATH first
    found = shutil.which("ffmpeg")
    if found:
        return Path(found)
    
    #2) If PATH fails, try config,json
    if config_path.exists():
        try:
            data = json.loads(config_path.read_text(encoding="utf-8"))
            saved = data.get("ffmpeg_path", "")
            if saved and Path(saved).exists():
                return Path(saved)
        except json.JSONDecodeError:
            pass #bad config file, we'll re-ask

    #3) Ask user once, then save
    user_path = input("ffmpeg not found, Paste full path to ffmpeg.exe\n").strip().strip('""')
    if not user_path or not Path(user_path).exists():
        print(f'Invalid ffmpeg path: {user_path}')
        raise SystemExit
    
    config_path.write_text(json.dumps({"ffmpeg_path": user_path}, indent=2), encoding="utf-8")
    return Path(user_path)



raw_input_path = Path(input("Input video file path:\n").strip().strip('"'))
video_path = Path(raw_input_path)
fps = 10
output_dir = Path("output/frames")


ffmpeg_exe = get_ffmpeg_path(config_path)

if not ffmpeg_exe.exists():
    raise SystemExit

if not video_path.exists():
    print(f'Video file not found: {video_path}')
    raise SystemExit


output_dir.mkdir(parents = True, exist_ok = True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
job_dir = output_dir / f"{video_path.stem}_{timestamp}"
job_dir.mkdir(parents = True, exist_ok = True)

frame_pattern = job_dir / "frame_%06d.png"

command = [
    str(ffmpeg_exe),
    "-i", str(video_path),
    "-vf", f"fps={fps}",
    str(frame_pattern)
]

result = subprocess.run(command, capture_output = True, text = True)
if result.returncode != 0:
    print(result.stderr)
    raise SystemExit

print(f'Frame extraction complete.\n')
print(f"Video: {video_path}")
print(f"Saved to: {job_dir.resolve()}")
print(f"FPS: {fps}")
frame_count = len(list(job_dir.glob("frame_*.png")))
print(f"Frames extracted: {frame_count}")
