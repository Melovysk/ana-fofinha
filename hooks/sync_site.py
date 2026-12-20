from pathlib import Path
import shutil


def on_post_build(config):
    """Garante que site/ contenha apenas o pixel-art.html como index.html limpo."""
    root = Path(config["config_file_path"]).resolve().parent
    site_dir = Path(config["site_dir"]).resolve()
    src_pixel = root / "pixel-art.html"

    if src_pixel.exists():
        for item in list(site_dir.iterdir()):
            if item.is_dir():
                shutil.rmtree(item)
            else:
                item.unlink()
        shutil.copy2(src_pixel, site_dir / "index.html")
        (site_dir / ".nojekyll").write_text("", encoding="utf-8")
