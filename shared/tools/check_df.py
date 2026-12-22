"""离线核对第一阶段文件、Python 依赖和 FFmpeg 命令。"""
import hashlib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
workspace = root / "workspace"
tools = workspace / "tools"
failed = []


def report(key, ok, detail=""):
    print("[OK]" if ok else "[FAIL]", key, detail)
    if not ok:
        failed.append(key)


report("Python", sys.version_info[:2] == (3, 11) and Path(sys.prefix) == workspace / "envs/df",
       sys.executable)
for name in ["openchatcut/OpenChatCut.exe", "openchatcut/resources/app.asar",
             "obs/bin/64bit/obs64.exe", "obs/portable_mode.txt", "krita/bin/krita.exe",
             "comfyui/python_embeded/python.exe", "comfyui/ComfyUI/main.py"]:
    report(name, (tools / name).is_file())
for exe, flag in [("uv/uv.exe", "--version"), ("ffmpeg/bin/ffmpeg.exe", "-version"),
                  ("ffmpeg/bin/ffprobe.exe", "-version")]:
    try:
        result = subprocess.check_output([tools / exe, flag], timeout=15)
        report(exe, True, result.decode(errors="replace").splitlines()[0])
    except (OSError, subprocess.SubprocessError) as err:
        report(exe, False, str(err))
lock = root / "drama/scripts/requirements-win-py311.txt"
mismatch = []
for line in lock.read_text(encoding="utf-8").splitlines():
    name, expected = line.split("==")
    try:
        if version(name) != expected:
            mismatch.append(name)
    except PackageNotFoundError:
        mismatch.append(name)
report("Python packages", not mismatch, ", ".join(mismatch))
model = workspace / "models/segmentation/birefnet-general.onnx"
if model.is_file():
    with model.open("rb") as f:
        report("BiRefNet", hashlib.file_digest(f, "md5").hexdigest() == "7a35a0141cbbc80de11d9c9a28f52697")
else:
    report("BiRefNet", False, "missing")
sys.exit(int(bool(failed)))
