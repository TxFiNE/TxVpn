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
print(f"Prepared TxVPN source at {root}")
