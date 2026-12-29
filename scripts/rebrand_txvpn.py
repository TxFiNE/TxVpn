#!/usr/bin/env python3
"""Apply TxVPN package and visible-brand changes to the pinned upstream source."""
from pathlib import Path
import shutil
import sys
import re

root = Path(sys.argv[1]).resolve()
app = root / "app"
if not (app / "pubspec.yaml").is_file():
    raise SystemExit(f"Flutter project not found: {app}")

def replace(path: Path, pairs):
    if not path.is_file():
        return
    data = path.read_text(encoding="utf-8")
    original = data
    for old, new in pairs:
        data = data.replace(old, new)
    if data != original:
        path.write_text(data, encoding="utf-8")

replace(app / "pubspec.yaml", [
    ("name: arman_vpn", "name: txvpn"),
    ("description: Arman VPN", "description: TxVPN Android client"),
])
# Keep the upstream build number, but emit a valid Flutter version string.
pubspec = app / "pubspec.yaml"
pubspec_text = pubspec.read_text(encoding="utf-8")
def fix_version(match):
    builds = re.findall(r"\\+(\\d+)", match.group(0))
    build = builds[-1] if builds else "1"
    return f"version: 0.1.0+{build}"
pubspec_text, version_count = re.subn(r"(?m)^version:\\s*.*$", fix_version, pubspec_text, count=1)
if version_count != 1:
    raise SystemExit("Could not find a single Flutter version line in pubspec.yaml")
pubspec.write_text(pubspec_text, encoding="utf-8")

for p in (app / "lib").rglob("*.dart"):
    replace(p, [("package:arman_vpn/", "package:txvpn/")])
for p in (app / "lib" / "l10n").glob("app_*.arb"):
    replace(p, [('"appTitle": "Arman VPN"', '"appTitle": "TxVPN"')])
replace(app / "android/app/src/main/res/values/strings.xml", [("Arman VPN", "TxVPN")])
replace(app / "android/app/build.gradle.kts", [("com.arman.firefoxvpn", "com.txfine.txvpn")])
replace(app / "lib/ui/app.dart", [("0xFF5B5BD6", "0xFFC3C8D0")])

old_pkg = app / "android/app/src/main/kotlin/com/arman/firefoxvpn"
new_pkg = app / "android/app/src/main/kotlin/com/txfine/txvpn"
if old_pkg.exists():
    for p in old_pkg.rglob("*.kt"):
        replace(p, [("package com.arman.firefoxvpn", "package com.txfine.txvpn")])
    new_pkg.parent.mkdir(parents=True, exist_ok=True)
    if new_pkg.exists():
        shutil.rmtree(new_pkg)
    shutil.move(str(old_pkg), str(new_pkg))
    for d in [old_pkg, old_pkg.parent, old_pkg.parent.parent, old_pkg.parent.parent.parent]:
        try:
            d.rmdir()
        except OSError:
            pass

for p in (app / "android").rglob("*.pro"):
    replace(p, [("com.arman.firefoxvpn", "com.txfine.txvpn")])

(root / "TXVPN-ANDROID-STATUS.md").write_text(
    "# TxVPN Android build status\n\n"
    "Derived from armanlife/arman-vpn-client v1.0.24. The CI workflow applies "
    "the TxVPN package and visible app-name changes.\n\n"
    "The Android Go core is generated during CI with gomobile into "
    "app/android/app/libs/core.aar; it is not committed.\n\n"
    "This is a rebrand baseline, not the completed CONFIG/account-manager "
    "implementation. Custom quota, device-count, and expiry enforcement require "
    "an authorized provider/backend integration. Preserve the upstream GPL-3.0 "
    "license and notices.\n",
    encoding="utf-8",
)
print(f"Prepared TxVPN source at {root}")
