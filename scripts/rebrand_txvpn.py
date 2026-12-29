#!/usr/bin/env python3
"""Apply TxVPN package identity and neutral visual branding."""
from pathlib import Path
import shutil, sys, re
root=Path(sys.argv[1]).resolve()
app=root/"app"
if not (app/"pubspec.yaml").is_file(): raise SystemExit(f"Flutter project not found: {app}")
def replace(path,pairs):
    if not path.is_file(): return
    data=path.read_text(encoding="utf-8"); original=data
    for old,new in pairs: data=data.replace(old,new)
    if data!=original: path.write_text(data,encoding="utf-8")
replace(app/"pubspec.yaml",[("name: arman_vpn","name: txvpn"),("description: Arman VPN","description: TxVPN Android client")])
pubspec=app/"pubspec.yaml"; data=pubspec.read_text(encoding="utf-8")
def fix_version(match):
    builds=re.findall(r"\+(\d+)",match.group(0)); build=builds[-1] if builds else "1"
    return f"version: 0.1.0+{build}"
data,count=re.subn(r"(?m)^version:\s*.*$",fix_version,data,count=1)
if count!=1: raise SystemExit("Could not find a single Flutter version line")
pubspec.write_text(data,encoding="utf-8")
for p in (app/"lib").rglob("*.dart"): replace(p,[("package:arman_vpn/","package:txvpn/")])
for p in (app/"lib"/"l10n").glob("app_*.arb"): replace(p,[('"appTitle": "Arman VPN"','"appTitle": "TxVPN"')])
replace(app/"android/app/src/main/res/values/strings.xml",[("Arman VPN","TxVPN")])
replace(app/"android/app/build.gradle.kts",[("com.arman.firefoxvpn","com.txfine.txvpn")])
# Graphite/silver presentation palette; preserve required provider disclosures and upstream attribution.
replace(app/"lib/ui/app.dart",[
("0xFF5B5BD6","0xFF7B8490"),("0xFF111218","0xFF101316"),
("0xFFF5F5FA","0xFFF5F6F7"),("0xFF1A1B23","0xFF1C2126"),
("0xFF15161D","0xFF171C20"),("0xFFECECF4","0xFFE9ECEF")])
old=app/"android/app/src/main/kotlin/com/arman/firefoxvpn"
new=app/"android/app/src/main/kotlin/com/txfine/txvpn"
if old.exists():
    for p in old.rglob("*.kt"): replace(p,[("package com.arman.firefoxvpn","package com.txfine.txvpn")])
    new.parent.mkdir(parents=True,exist_ok=True)
    if new.exists(): shutil.rmtree(new)
    shutil.move(str(old),str(new))
    for d in [old,old.parent,old.parent.parent,old.parent.parent.parent]:
        try: d.rmdir()
        except OSError: pass
for p in (app/"android").rglob("*.pro"): replace(p,[("com.arman.firefoxvpn","com.txfine.txvpn")])
(root/"TXVPN-ANDROID-STATUS.md").write_text(
"# TxVPN Android build status\n\n"
"This client is based on the upstream project identified in the build workflow. "
"TxVPN applies its own package identity and neutral graphite/silver palette. "
"Required upstream attribution, license notices, and provider disclosures are retained.\n\n"
"The Android Go core is generated during CI with gomobile into app/android/app/libs/core.aar; it is not committed.\n\n"
"This is a branded development baseline, not a completed TXcfg subscription system. "
"Quota, device-count, and expiry enforcement require an authorized provider/backend integration. "
"Preserve the upstream GPL-3.0 license and notices.\n",encoding="utf-8")

# Apply the repository-owned TxVPN logo to the actual downloaded Flutter project.
# The build downloads upstream into RUNNER_TEMP, so changing only the repository
# README/assets would otherwise never affect the APK.
repo_root = Path(__file__).resolve().parents[1]
brand_logo = repo_root / "app" / "assets" / "logo.png"
target_logo = app / "assets" / "logo.png"
if not brand_logo.is_file():
    raise SystemExit(f"TxVPN logo is missing: {brand_logo}")
target_logo.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(brand_logo, target_logo)

# The phone home screen has its own palette in widgets.dart and overview_page.dart.
# Change those actual mobile colors, not only the desktop Material theme.
replace(app / "lib/ui/widgets.dart", [
    ("0xFF141B3D", "0xFF252B31"),
    ("0xFF070A18", "0xFF101316"),
    ("0xFF7C83FF", "0xFF9AA4AE"),
    ("0xFF9AA3C7", "0xFFB2BAC2"),
])
replace(app / "lib/ui/overview_page.dart", [
    # Dark phone-home palette
    ("0xFF141B3D", "0xFF252B31"),
    ("0xFF070A18", "0xFF101316"),
    ("0xFF9AA3C7", "0xFFB2BAC2"),
    ("0xFF7C83FF", "0xFF9AA4AE"),
    ("0xFF2EA8FF", "0xFF77838E"),
    ("0xFFB45CFF", "0xFFABB4BC"),
    ("0xFF262E5A", "0xFF303840"),
    ("0xFF161C3C", "0xFF1B2228"),
    # Light phone-home palette
    ("0xFFE9EEFF", "0xFFF0F2F4"),
    ("0xFFF9FAFF", "0xFFFFFFFF"),
    ("0xFF151A35", "0xFF242A30"),
    ("0xFF646C92", "0xFF68727C"),
    ("0xFF6A5CF0", "0xFF77838E"),
    ("0xFF38B6FF", "0xFF9AA4AE"),
    ("0xFFFF7EB6", "0xFFBEC5CB"),
    ("0xFFF0F2FF", "0xFFE8ECEF"),
])

# Generate Android launcher icons from the TxVPN logo for all densities.
# The upstream launcher assets are otherwise retained and would show the
# original upstream mark even when the in-app logo was replaced.
try:
    from PIL import Image, ImageDraw
except ImportError as exc:
    raise SystemExit("Pillow is required to generate TxVPN launcher icons") from exc

res = app / "android/app/src/main/res"
with Image.open(target_logo).convert("RGBA") as source:
    for density, scale in [("mdpi", 1), ("hdpi", 1.5), ("xhdpi", 2),
                           ("xxhdpi", 3), ("xxxhdpi", 4)]:
        size = round(108 * scale)
        folder = res / f"mipmap-{density}"
        folder.mkdir(parents=True, exist_ok=True)
        # Adaptive foreground: contain the complete logo inside the safe area.
        foreground = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        icon = source.copy()
        icon.thumbnail((round(size * 0.72), round(size * 0.72)), Image.Resampling.LANCZOS)
        foreground.alpha_composite(icon, ((size-icon.width)//2, (size-icon.height)//2))
        foreground.save(folder / "ic_launcher_foreground.png", optimize=True)
        Image.new("RGBA", (size, size), (16, 19, 22, 255)).save(
            folder / "ic_launcher_background.png", optimize=True
        )
        legacy_size = round(48 * scale)
        legacy = Image.new("RGBA", (legacy_size, legacy_size), (16, 19, 22, 255))
        tile = source.copy()
        tile.thumbnail((round(legacy_size * 0.82), round(legacy_size * 0.82)), Image.Resampling.LANCZOS)
        legacy.alpha_composite(tile, ((legacy_size-tile.width)//2, (legacy_size-tile.height)//2))
        legacy.save(folder / "ic_launcher.png", optimize=True)

print(f"Prepared TxVPN source and applied repository branding at {root}")
