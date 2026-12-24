from pathlib import Path
import base64
from PIL import Image

root = Path(__file__).resolve().parents[1]
encoded = (root / "app-assets/taiga-icon.jpg.b64").read_text().strip()
source_path = root / "app-assets/taiga-icon-source.jpg"
source_path.write_bytes(base64.b64decode(encoded))
source = Image.open(source_path).convert("RGB")

# Web/PWA icons
web_icons = root / "www/icons"
web_icons.mkdir(parents=True, exist_ok=True)
for size in (192, 512):
    source.resize((size, size), Image.Resampling.LANCZOS).save(
        web_icons / f"taiga-app-icon-{size}.png", optimize=True
    )

# Android legacy launcher icons
res = root / "android/app/src/main/res"
legacy_sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}
for folder, size in legacy_sizes.items():
    target = res / folder
    target.mkdir(parents=True, exist_ok=True)
    icon = source.resize((size, size), Image.Resampling.LANCZOS)
    icon.save(target / "ic_launcher.png", optimize=True)
    icon.save(target / "ic_launcher_round.png", optimize=True)

# Android adaptive-icon foreground (Android 8+)
foreground_sizes = {
    "mipmap-mdpi": 108,
    "mipmap-hdpi": 162,
    "mipmap-xhdpi": 216,
    "mipmap-xxhdpi": 324,
    "mipmap-xxxhdpi": 432,
}
for folder, size in foreground_sizes.items():
    target = res / folder
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    # Keep the full square artwork inside the adaptive icon safe area.
    margin = round(size * 0.12)
    artwork = source.resize((size - 2 * margin, size - 2 * margin), Image.Resampling.LANCZOS)
    canvas.alpha_composite(artwork.convert("RGBA"), (margin, margin))
    canvas.save(target / "ic_launcher_foreground.png", optimize=True)

print("Taiga 4x4 Android and web icons generated.")
