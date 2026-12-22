"""使用合成样片，所有临时数据留在 workspace/temp 中。"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import collect
from PIL import Image


class CollectionTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=collect.WORK / "temp")
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        original = collect.ASSETS
        self.addCleanup(setattr, collect, "ASSETS", original)
        collect.ASSETS = self.folder / "素材"
        self.src = self.folder / "测试 片段.mp4"
        self.name = "NPC-0000_模拟"

    def test_video(self):
        subprocess.run([collect.BIN / "ffmpeg.exe", "-nostdin", "-v", "error",
                        "-f", "lavfi", "-i", "testsrc2=size=240x160:rate=10:duration=1",
                        "-c:v", "mpeg4", self.src], check=True)
        before = self.src.read_bytes()
        output = collect.collect(self.src, self.name, 3, False)
        meta = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len(meta["frames"]), 3)
        self.assertTrue((output / "sheet.jpg").exists())
        self.assertEqual(self.src.read_bytes(), before)
        self.assertNotEqual(output, collect.collect(self.src, self.name, 1, False))

    def test_bad_inputs(self):
        for data in (b"", b"invalid"):
            self.src.write_bytes(data)
            with self.assertRaises((ValueError, subprocess.CalledProcessError)):
                collect.collect(self.src, self.name, 3, False)
        with self.assertRaises(ValueError):
            collect.collect(self.src, "../escape", 2, False)

    @unittest.skipUnless(os.getenv("DF_TEST_MODEL") == "1", "用 DF_TEST_MODEL=1 测试模型")
    def test_cutout(self):
        src = self.src.with_suffix(".png")
        im = Image.new("RGB", (256, 256), "white")
        im.paste("red", (70, 40, 180, 210))
        im.save(src)
        p = collect.collect(src, self.name, 1, True)
        skin = p.parents[1] / "appearance/SK-0001_默认外观"
        with Image.open(skin / "cutouts" / p.name / "01.png") as cut, \
                Image.open(skin / "masks" / p.name / "01.png") as mask:
            self.assertEqual(cut.mode, "RGBA")
            self.assertEqual(mask.size, im.size)
            self.assertEqual(cut.getchannel("A").tobytes(), mask.tobytes())
            self.assertNotEqual(*mask.getextrema())


if __name__ == "__main__":
    unittest.main()
