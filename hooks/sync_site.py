from pathlib import Path
import shutil


def on_post_build(config):
    """Garante que site/index.html sempre reflita pixel-art.html."""
    root = Path(config["config_file_path"]).resolve().parent
    site_dir = Path(config["site_dir"]).resolve()
    src_pixel = root / "pixel-art.html"
    src_ascii = root / "index.html"

    if src_pixel.exists():
        shutil.copy2(src_pixel, site_dir / "index.html")
        shutil.copy2(src_pixel, site_dir / "pixel-art.html")
    if src_ascii.exists():
        shutil.copy2(src_ascii, site_dir / "ascii.html")
