"""將 assets/images/og/og-image.svg 轉為 og-image.jpg（1200×630）。

使用本機 Chrome 或 Edge 的無頭模式算圖，再以 Pillow 存成 JPG。
需安裝 Noto Serif TC 字體，否則會改用微軟正黑體。

用法：python scripts/build_og_image.py
瀏覽器不在預設路徑時，以環境變數 CHROME_PATH 指定執行檔。
"""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "assets/images/og/og-image.svg"
JPG = SVG.with_suffix(".jpg")
SIZE = (1200, 630)
SCALE = 2  # 先以 2 倍算圖再縮小，文字邊緣較清晰

BROWSERS = [
    os.environ.get("CHROME_PATH"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome"),
    shutil.which("chromium"),
]


def main():
    browser = next((b for b in BROWSERS if b and Path(b).exists()), None)
    if not browser:
        raise SystemExit("找不到 Chrome 或 Edge，請以 CHROME_PATH 指定路徑")

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        png = Path(tmp) / "og.png"
        subprocess.run(
            [
                browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--allow-file-access-from-files",
                f"--user-data-dir={Path(tmp) / 'profile'}",
                f"--force-device-scale-factor={SCALE}",
                f"--window-size={SIZE[0]},{SIZE[1]}",
                f"--screenshot={png}", SVG.as_uri(),
            ],
            check=True, capture_output=True, timeout=60,
        )
        with Image.open(png) as image:
            expected = (SIZE[0] * SCALE, SIZE[1] * SCALE)
            if image.size != expected:
                raise SystemExit(f"算圖尺寸為 {image.size}，預期 {expected}")
            image.convert("RGB").resize(SIZE, Image.Resampling.LANCZOS).save(
                JPG, quality=90, optimize=True, progressive=True, subsampling=0
            )
    print(f"已輸出 {JPG.relative_to(ROOT)}（{JPG.stat().st_size // 1024} KB）")


if __name__ == "__main__":
    main()
