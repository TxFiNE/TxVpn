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
    from PIL import Image, ImageDraw, ImageFont, ImageFile
except ImportError as exc:
    raise SystemExit("Pillow is required to generate TxVPN launcher icons") from exc

# Some uploaded PNGs have a damaged/truncated image-data stream. Do not let a
# broken artwork file abort the entire Android build: try Pillow's tolerant
# decoder, then create a clean TxVPN fallback mark if the file is unrecoverable.
try:
    with Image.open(target_logo) as opened:
        opened.load()
        source = opened.convert("RGBA")
except OSError:
    try:
        ImageFile.LOAD_TRUNCATED_IMAGES = True
        with Image.open(target_logo) as opened:
            opened.load()
            source = opened.convert("RGBA")
    except OSError:
        size = 512
        source = Image.new("RGBA", (size, size), (16, 19, 22, 255))
        draw = ImageDraw.Draw(source)
        draw.rounded_rectangle((36, 36, 476, 476), radius=104,
                               fill=(35, 43, 49, 255),
                               outline=(154, 164, 174, 255), width=10)
        draw.text((size // 2, size // 2), "TX",
                  anchor="mm", fill=(235, 239, 242, 255),
                  font=ImageFont.truetype("DejaVuSans-Bold.ttf", 190))
        draw.rounded_rectangle((162, 354, 350, 390), radius=18,
                               fill=(154, 164, 174, 255))
        source.save(target_logo, format="PNG", optimize=True)

res = app / "android/app/src/main/res"
with source:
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


# Rebuild the actual phone and desktop UI palette. The home screen has a
# separate palette from ThemeData; changing only app.dart leaves most of the
# visible app in the upstream purple/navy colors.
replace(app / "lib/ui/app.dart", [
    ("Color(0xFF5B5BD6)", "Color(0xFF7B8490)"),
    ("Color(0xFF111218)", "Color(0xFF101316)"),
    ("Color(0xFFF5F5FA)", "Color(0xFFF4F6F7)"),
    ("Color(0xFF1A1B23)", "Color(0xFF1A2025)"),
    ("Color(0xFF15161D)", "Color(0xFF20262B)"),
    ("Color(0xFFECECF4)", "Color(0xFFE8ECEF)"),
])
replace(app / "lib/ui/widgets.dart", [
    ("static const top = Color(0xFF141B3D);", "static const top = Color(0xFF252B31);"),
    ("static const bottom = Color(0xFF070A18);", "static const bottom = Color(0xFF101316);"),
    ("static const connected = Color(0xFF10D9A0);", "static const connected = Color(0xFF54B88A);"),
    ("static const busy = Color(0xFFFFB547);", "static const busy = Color(0xFFD5A75A);"),
    ("static const error = Color(0xFFFF5C7A);", "static const error = Color(0xFFD97878);"),
    ("static const idle = Color(0xFF7C83FF);", "static const idle = Color(0xFF9AA4AE);"),
    ("static const muted = Color(0xFF9AA3C7);", "static const muted = Color(0xFFB2BAC2);"),
])
replace(app / "lib/ui/overview_page.dart", [
    ("second: Color(0xFF2EA8FF)", "second: Color(0xFF77838E)"),
    ("third: Color(0xFFB45CFF)", "third: Color(0xFFABB4BC)"),
    ("discOff: [Color(0xFF262E5A), Color(0xFF161C3C)]", "discOff: [Color(0xFF303840), Color(0xFF1B2228)]"),
    ("top: Color(0xFFE9EEFF)", "top: Color(0xFFF0F2F4)"),
    ("bottom: Color(0xFFF9FAFF)", "bottom: Color(0xFFFAFBFC)"),
    ("text: Color(0xFF151A35)", "text: Color(0xFF252B31)"),
    ("muted: Color(0xFF646C92)", "muted: Color(0xFF68727C)"),
    ("cardBorder: Color(0x12202A66)", "cardBorder: Color(0x1A303840)"),
    ("idle: Color(0xFF6A5CF0)", "idle: Color(0xFF77838E)"),
    ("connected: Color(0xFF0DB37C)", "connected: Color(0xFF2F8C68)"),
    ("busy: Color(0xFFF08C00)", "busy: Color(0xFFB98235)"),
    ("error: Color(0xFFE5484D)", "error: Color(0xFFC95C5C)"),
    ("second: Color(0xFF38B6FF)", "second: Color(0xFF9AA4AE)"),
    ("third: Color(0xFFFF7EB6)", "third: Color(0xFFBEC5CB)"),
    ("discOff: [Colors.white, Color(0xFFF0F2FF)]", "discOff: [Colors.white, Color(0xFFE8ECEF)]"),
    ("discOffEdge: Color(0x336A5CF0)", "discOffEdge: Color(0x33303840)"),
    ("_UpdateNotice(core: core, settings: settings, palette: p),", "const SizedBox.shrink(),"),
])
# Config terminology in English and Persian. Provider identity remains disclosed
# in the onboarding/attribution copy; the UI does not pretend the service is
# independent of its upstream provider.
for language, pairs in {
    "en": [
        ('"appTitle": "Arman VPN"', '"appTitle": "TxVPN"'),
        ('"navAccounts": "Accounts"', '"navAccounts": "Config"'),
        ('"addAccount": "Add account"', '"addAccount": "Add config"'),
        ('"accountsGuide": "Each Firefox Account has {size} of data a month. You can add several: when one runs out, the app moves to the next one by itself."', '"accountsGuide": "Each linked provider account has {size} of data a month. You can add several: when one runs out, the app moves to the next one by itself."'),
        ('"accountsGuideUnlimited": "Firefox Accounts have unlimited data at the moment."', '"accountsGuideUnlimited": "Linked provider accounts have unlimited data at the moment."'),
        ('"createAccountTitle": "Don\'t have a Firefox Account?"', '"createAccountTitle": "Need a provider account?"'),
        ('"createAccountHint": "Create one for free at accounts.firefox.com, then come back and press Add account."', '"createAccountHint": "Create an account with the service provider at accounts.firefox.com, then return and choose Add config."'),
    ],
    "fa": [
        ('"appTitle": "Arman VPN"', '"appTitle": "TxVPN"'),
        ('"navAccounts": "حساب‌ها"', '"navAccounts": "Config"'),
        ('"addAccount": "افزودن حساب"', '"addAccount": "افزودن کانفیگ"'),
        ('"accountsGuide": "هر حساب Firefox ماهی {size} حجم دارد. می‌توانید چند حساب اضافه کنید؛ وقتی حجم یکی تمام شود، برنامه خودش به حساب بعدی می‌رود."', '"accountsGuide": "هر حساب متصل به ارائه‌دهنده سرویس ماهانه {size} حجم دارد. می‌توانید چند مورد اضافه کنید تا پس از اتمام سهمیه، برنامه به مورد بعدی برود."'),
        ('"accountsGuideUnlimited": "حجم ماهانه حساب‌های Firefox در حال حاضر نامحدود است."', '"accountsGuideUnlimited": "حجم ماهانه حساب‌های متصل به ارائه‌دهنده سرویس در حال حاضر نامحدود است."'),
        ('"createAccountTitle": "حساب Firefox ندارید؟"', '"createAccountTitle": "به حساب ارائه‌دهنده سرویس نیاز دارید؟"'),
        ('"createAccountHint": "در accounts.firefox.com یک حساب رایگان بسازید، بعد برگردید و «افزودن حساب» را بزنید."', '"createAccountHint": "در وب‌سایت ارائه‌دهنده سرویس یک حساب بسازید، سپس برگردید و «افزودن کانفیگ» را انتخاب کنید. نشانی سرویس: accounts.firefox.com"'),
    ],
}.items():
    replace(app / f"lib/l10n/app_{language}.arb", pairs)

# Remove the visible sign-in-method selector and the top-right backup overflow
# menu from the Config page. Keep provider account controls and required
# service attribution intact.
replace(app / "lib/ui/accounts_page.dart", [
    ("            BackupMenuButton(core: core),", "            const SizedBox.shrink(),"),
    ("          _SignInMethodRow(settings: settings),", "          const SizedBox.shrink(),"),
])


# The old app's About page exposes a manual update-check/download control.
# This product build intentionally removes that UI entry point as requested.
about_path = app / "lib/ui/about_page.dart"
if about_path.is_file():
    import re
    about = about_path.read_text(encoding="utf-8")
    about, removed = re.subn(
        r"\n\s*// The result and the Download button under the title, so a\n"
        r"\s*// phone's narrow screen keeps the text readable\.\n"
        r".*?(?=\n\s*const Divider\(height: 24\),\n\s*Row\()",
        "\n              const SizedBox.shrink(),",
        about,
        count=1,
        flags=re.S,
    )
    if removed:
        about_path.write_text(about, encoding="utf-8")

# Replace account-card overflow menus with visible refresh/remove actions.
# This removes the three-dot control without taking away either operation.
replace(app / "lib/ui/accounts_page.dart", [
    ("""              PopupMenuButton<String>(
                tooltip: l.more,
                enabled: !busy,
                onSelected: (v) => switch (v) {
                  'refresh' => runShowingErrors(
                    context,
                    () => core.refreshQuota(a),
                  ),
                  'remove' => _remove(context),
                  _ => null,
                },
                itemBuilder: (_) => [
                  PopupMenuItem(
                    value: 'refresh',
                    child: ListTile(
                      leading: const Icon(Icons.sync_rounded),
                      title: Text(l.refreshQuota),
                    ),
                  ),
                  PopupMenuItem(
                    value: 'remove',
                    child: ListTile(
                      leading: const Icon(Icons.delete_outline_rounded),
                      title: Text(l.remove),
                    ),
                  ),
                ],
              ),""", """              IconButton(
                tooltip: l.refreshQuota,
                onPressed: busy
                    ? null
                    : () => runShowingErrors(
                        context,
                        () => core.refreshQuota(a),
                      ),
                icon: const Icon(Icons.sync_rounded),
              ),
              IconButton(
                tooltip: l.remove,
                onPressed: busy ? null : () => _remove(context),
                icon: const Icon(Icons.delete_outline_rounded),
              ),"""),
])


# Config-first copy in the account/config screens. The underlying supported
# provider sign-in and its Mozilla attribution remain intact.
replace(app / "lib/l10n/app_en.arb", [
    ('"navAccounts": "Accounts"', '"navAccounts": "Config"'),
    ('"addAccount": "Add account"', '"addAccount": "Add config"'),
    ('"noAccounts": "No accounts yet"', '"noAccounts": "No configs yet"'),
    ('"noAccountsHint": "Add a Firefox Account to connect."', '"noAccountsHint": "Add a config to connect."'),
    ('"waitingForAccount": "Add a Firefox Account on the Accounts page to connect."', '"waitingForAccount": "Add a config on the Config page to connect."'),
    ('"waitingForEnabledAccount": "All accounts are turned off. Turn one on in Accounts."', '"waitingForEnabledAccount": "All configs are turned off. Turn one on in Config."'),
    ('"signInIntro": "Sign in with a Firefox Account."', '"signInIntro": "Sign in with your Mozilla account."'),
    ('"createAccountTitle": "Don\\'t have a Firefox Account?"', '"createAccountTitle": "Need a Mozilla account?"'),
    ('"createAccountHint": "Create one for free at accounts.firefox.com, then come back and press Add account."', '"createAccountHint": "Create an account at accounts.firefox.com, then return and choose Add config."'),
])
replace(app / "lib/l10n/app_fa.arb", [
    ('"navAccounts": "حساب‌ها"', '"navAccounts": "Config"'),
    ('"addAccount": "افزودن حساب"', '"addAccount": "افزودن کانفیگ"'),
    ('"noAccounts": "هنوز حسابی نیست"', '"noAccounts": "هنوز کانفیگی اضافه نشده"'),
    ('"noAccountsHint": "برای اتصال یک Firefox Account اضافه کنید."', '"noAccountsHint": "برای اتصال، یک کانفیگ اضافه کنید."'),
    ('"waitingForAccount": "برای اتصال، در بخش حساب‌ها یک Firefox Account اضافه کنید."', '"waitingForAccount": "برای اتصال، از بخش Config یک کانفیگ اضافه کنید."'),
    ('"waitingForEnabledAccount": "همه حساب‌ها خاموش هستند. یکی را در صفحه حساب‌ها روشن کنید."', '"waitingForEnabledAccount": "همه کانفیگ‌ها خاموش هستند. یکی را در بخش Config روشن کنید."'),
    ('"signInIntro": "با Firefox Account وارد شوید."', '"signInIntro": "با حساب Mozilla وارد شوید."'),
    ('"createAccountTitle": "حساب Firefox ندارید؟"', '"createAccountTitle": "حساب Mozilla ندارید؟"'),
    ('"createAccountHint": "در accounts.firefox.com یک حساب رایگان بسازید، بعد برگردید و «افزودن حساب» را بزنید."', '"createAccountHint": "در accounts.firefox.com حساب بسازید، سپس برگردید و «افزودن کانفیگ» را انتخاب کنید."'),
])
# Use a config-document symbol for the empty state instead of the upstream
# generic group/account glyph.
replace(app / "lib/ui/widgets.dart", [
    ("Icons.group_add_outlined,", "Icons.description_outlined,"),
])

print(f"Prepared TxVPN source and applied repository branding at {root}")
