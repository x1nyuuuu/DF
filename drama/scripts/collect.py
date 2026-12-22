"""从单张图片或旋转录像生成一批待审核的参考素材。"""
import argparse
import json
import math
import os
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "workspace"
BIN = WORK / "tools/ffmpeg/bin"
MODEL = WORK / "models/segmentation"
ASSETS = WORK / "drama/assets"


def extract(src, frames, count):
    from PIL import Image, ImageOps
    if src.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}:
        with Image.open(src) as im:
            ImageOps.exif_transpose(im).convert("RGBA").save(frames / "01.png")
        return [None]
    duration = float(subprocess.check_output([
        BIN / "ffprobe.exe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", src]))
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("无法取得有效片长")
    times = []
    for i in range(count):
        t = duration * (i + 0.5) / count
        out = frames / f"{i+1:02}.png"
        subprocess.run([BIN / "ffmpeg.exe", "-nostdin", "-v", "error", "-n",
                        "-ss", str(t), "-i", src, "-map", "0:v:0", "-frames:v",
                        "1", "-update", "1", out], check=True)
        if out.exists():
            times.append(t)
    if not times:
        raise ValueError("未抽取到画面，请检查片长和视频流")
    return times


def collect(src, character, count, cut):
    from PIL import Image, ImageDraw
    if not 1 <= count <= 32:
        raise ValueError("抽帧数量必须在 1 到 32 之间")
    if not src.is_file() or not src.stat().st_size:
        raise ValueError("输入文件不存在或为空")
    if not re.fullmatch(r"(?:OP|BS|NPC)-[0-9]{4}_[\w-]{1,40}", character):
        raise ValueError("人物目录应采用 OP-0001_名称、BS 或 NPC 格式")
    if cut and not (MODEL / "birefnet-general.onnx").is_file():
        raise ValueError("缺少 BiRefNet 模型，可先使用 --frames-only")
    ref = ASSETS / "reference/characters" / character
    prod = ASSETS / "production/characters" / character
    skin = ref / "appearance/SK-0001_默认外观"
    batch = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    preview = ref / "preview" / batch
    preview.mkdir(parents=True, exist_ok=False)
    frames = skin / "fullbody" / batch
    frames.mkdir(parents=True)
    times = extract(src, frames, count)
    for folder in [ref / "original" / k for k in ("screenshots", "recordings", "audio")] + [
        ref / "voice/samples", prod / "appearance", prod / "voice",
        skin / "portrait", skin / "details"]:
        folder.mkdir(parents=True, exist_ok=True)
    if cut:
        os.environ["U2NET_HOME"] = str(MODEL)
        os.environ["NUMBA_CACHE_DIR"] = str(WORK / "cache/numba")
        os.environ["OMP_NUM_THREADS"] = "4"
        from rembg import new_session, remove
        session = new_session("birefnet-general", providers=["CPUExecutionProvider"])
        for kind in ("cutouts", "masks"):
            (skin / kind / batch).mkdir(parents=True)
    sheet = Image.new("RGB", (320 * min(4, len(times)), 280 * math.ceil(len(times)/4)), "#23252b")
    draw = ImageDraw.Draw(sheet)
    entries = []
    for i, (file, t) in enumerate(zip(sorted(frames.glob("*.png")), times, strict=True)):
        with Image.open(file) as original:
            im = original.convert("RGBA")
        if cut:
            im = remove(im, session=session)
            im.save(skin / "cutouts" / batch / file.name)
            im.getchannel("A").save(skin / "masks" / batch / file.name)
        im.thumbnail((314, 250))
        x, y = i % 4 * 320, i // 4 * 280
        sheet.paste(im, (x + (320-im.width)//2, y + (250-im.height)//2), im)
        draw.text((x+8, y+254), file.name, fill="white")
        entries.append({"file": file.name, "seek_seconds": t})
    sheet.save(preview / "sheet.jpg", quality=92)
    record = {"source": src.name, "batch": batch, "frames": entries,
              "model": "birefnet-general" if cut else None, "review": "待人工核对视角、遮挡与装备边缘"}
    (preview / "manifest.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    return preview


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path, nargs="?")
    p.add_argument("character", nargs="?")
    p.add_argument("--count", type=int, choices=range(1, 33), default=8, metavar="1-32")
    p.add_argument("--frames-only", action="store_true")
    args = p.parse_args()
    try:
        source = args.source or Path(input("图片或录像路径：").strip().strip('"'))
        person = args.character or input("人物编号及名称（如 NPC-0001_名称）：").strip()
        print(collect(source.resolve(), person, args.count, not args.frames_only))
    except (OSError, ValueError, subprocess.CalledProcessError, ImportError) as exc:
        p.exit(1, f"采集失败：{exc}\n")
