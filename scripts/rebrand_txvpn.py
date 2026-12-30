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


# TxVPN redesign: replace the old dashboard with a clean, mobile-first home.
# Country selection and the upstream connection engine remain unchanged.
home = r'''import 'dart:async';

import 'package:material_ui/material_ui.dart';

import '../app_settings.dart';
import '../core/core_controller.dart';
import '../core/models.dart';
import '../l10n/app_localizations.dart';
import 'browser_signin.dart';
import 'widgets.dart';

class OverviewPage extends StatelessWidget {
  const OverviewPage({
    super.key,
    required this.core,
    required this.settings,
    this.onOpenServers,
    this.onOpenAccounts,
    this.onOpenConnection,
    this.onOpenUpstreamProxy,
    this.onOpenWarp,
    this.phone = false,
  });

  final CoreController core;
  final AppSettings settings;
  final bool phone;
  final VoidCallback? onOpenServers;
  final VoidCallback? onOpenAccounts;
  final VoidCallback? onOpenConnection;
  final VoidCallback? onOpenUpstreamProxy;
  final VoidCallback? onOpenWarp;

  Future<void> _toggle(BuildContext context, CoreStatus status) async {
    if (!status.proxyOn && status.totalAccounts == 0) {
      await startAddAccount(context, core, settings);
      return;
    }
    await runShowingErrors(context, () async {
      await core.setOn(!status.proxyOn);
      if (!status.proxyOn) {
        unawaited(core.runTest().catchError((_) {}));
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    final status = core.status!;
    final theme = Theme.of(context);
    final dark = theme.brightness == Brightness.dark;
    final connected = status.proxyOn &&
        status.state.phase == Phase.running &&
        !status.connectPending;
    final busy = status.connectPending ||
        status.state.phase == Phase.starting;
    final accent = connected
        ? const Color(0xFF42C994)
        : busy
            ? const Color(0xFFE7AE55)
            : const Color(0xFF7E9BFF);
    final location = status.selectionName.isNotEmpty
        ? status.selectionName
        : status.selection.isEmpty
            ? AppLocalizations.of(context).recommendedLocation
            : status.selection.toUpperCase();
    final l = AppLocalizations.of(context);

    return DecoratedBox(
      decoration: BoxDecoration(
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: dark
              ? const [Color(0xFF090D15), Color(0xFF121B2A), Color(0xFF080B12)]
              : const [Color(0xFFF4F7FF), Color(0xFFE8EEFA), Color(0xFFF8FAFF)],
        ),
      ),
      child: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 620),
            child: ListView(
              padding: const EdgeInsets.fromLTRB(22, 18, 22, 30),
              children: [
                Row(
                  children: [
                    Container(
                      width: 42,
                      height: 42,
                      decoration: BoxDecoration(
                        color: accent.withValues(alpha: 0.13),
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: accent.withValues(alpha: 0.35)),
                      ),
                      child: Icon(Icons.shield_rounded, color: accent, size: 25),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text('TxVPN',
                              style: theme.textTheme.titleLarge?.copyWith(
                                fontWeight: FontWeight.w900,
                                letterSpacing: 0.4,
                              )),
                          Text('PRIVATE CONNECTION',
                              style: theme.textTheme.labelSmall?.copyWith(
                                color: theme.colorScheme.onSurfaceVariant,
                                letterSpacing: 1.8,
                                fontWeight: FontWeight.w700,
                              )),
                        ],
                      ),
                    ),
                    IconButton.filledTonal(
                      tooltip: l.navSettings,
                      onPressed: () => onOpenConnection?.call(),
                      icon: const Icon(Icons.tune_rounded),
                    ),
                  ],
                ),
                const SizedBox(height: 34),
                Center(
                  child: Text(
                    connected ? l.stateConnected : busy ? l.stateConnecting : l.tapToConnect,
                    style: theme.textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.w700,
                      color: connected ? accent : theme.colorScheme.onSurface,
                    ),
                  ),
                ),
                const SizedBox(height: 20),
                Center(
                  child: GestureDetector(
                    onTap: core.switchingProxy || busy
                        ? null
                        : () => _toggle(context, status),
                    child: AnimatedContainer(
                      duration: const Duration(milliseconds: 220),
                      curve: Curves.easeOutCubic,
                      width: 218,
                      height: 218,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        gradient: LinearGradient(
                          begin: Alignment.topLeft,
                          end: Alignment.bottomRight,
                          colors: [
                            accent.withValues(alpha: connected ? 0.34 : 0.22),
                            accent.withValues(alpha: 0.05),
                          ],
                        ),
                        border: Border.all(
                          color: accent.withValues(alpha: 0.8),
                          width: 2,
                        ),
                        boxShadow: [
                          BoxShadow(
                            color: accent.withValues(alpha: connected ? 0.25 : 0.10),
                            blurRadius: connected ? 38 : 22,
                            spreadRadius: connected ? 4 : 0,
                          ),
                        ],
                      ),
                      child: Center(
                        child: AnimatedContainer(
                          duration: const Duration(milliseconds: 220),
                          width: 164,
                          height: 164,
                          decoration: BoxDecoration(
                            shape: BoxShape.circle,
                            color: dark ? const Color(0xFF151F30) : Colors.white,
                            border: Border.all(
                              color: accent.withValues(alpha: 0.65),
                              width: 1.5,
                            ),
                          ),
                          child: core.switchingProxy || busy
                              ? Padding(
                                  padding: const EdgeInsets.all(58),
                                  child: CircularProgressIndicator(
                                    strokeWidth: 3,
                                    color: accent,
                                  ),
                                )
                              : Icon(
                                  connected ? Icons.power_settings_new_rounded : Icons.power_rounded,
                                  size: 68,
                                  color: accent,
                                ),
                        ),
                      ),
                    ),
                  ),
                ),
                const SizedBox(height: 16),
                Center(
                  child: Text(
                    connected ? l.tapToDisconnect : l.tapToConnect,
                    style: theme.textTheme.bodySmall?.copyWith(
                      color: theme.colorScheme.onSurfaceVariant,
                    ),
                  ),
                ),
                const SizedBox(height: 34),
                _TxCard(
                  onTap: onOpenServers,
                  child: Row(
                    children: [
                      Container(
                        width: 48,
                        height: 48,
                        decoration: BoxDecoration(
                          color: theme.colorScheme.primary.withValues(alpha: 0.12),
                          borderRadius: BorderRadius.circular(15),
                        ),
                        alignment: Alignment.center,
                        child: status.selection.length == 2
                            ? CountryFlag(code: status.selection, width: 34)
                            : Icon(Icons.public_rounded,
                                color: theme.colorScheme.primary, size: 26),
                      ),
                      const SizedBox(width: 14),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(l.navServers,
                                style: theme.textTheme.labelMedium?.copyWith(
                                  color: theme.colorScheme.onSurfaceVariant,
                                )),
                            const SizedBox(height: 3),
                            Text(location,
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: theme.textTheme.titleMedium?.copyWith(
                                  fontWeight: FontWeight.w800,
                                )),
                          ],
                        ),
                      ),
                      Icon(Icons.chevron_right_rounded,
                          color: theme.colorScheme.onSurfaceVariant),
                    ],
                  ),
                ),
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: _TxCard(
                        onTap: onOpenConnection,
                        child: const _TxShortcut(
                          icon: Icons.network_check_rounded,
                          title: 'Connection',
                          subtitle: 'Network options',
                        ),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: _TxCard(
                        onTap: onOpenWarp,
                        child: const _TxShortcut(
                          icon: Icons.cloud_outlined,
                          title: 'WARP',
                          subtitle: 'Advanced route',
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 24),
                Center(
                  child: Text(
                    'Secure your connection',
                    style: theme.textTheme.bodySmall?.copyWith(
                      color: theme.colorScheme.onSurfaceVariant,
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _TxCard extends StatelessWidget {
  const _TxCard({required this.child, this.onTap});
  final Widget child;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Material(
      color: theme.colorScheme.surface.withValues(alpha: 0.88),
      borderRadius: BorderRadius.circular(20),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(20),
        child: Container(
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(20),
            border: Border.all(
              color: theme.colorScheme.outlineVariant.withValues(alpha: 0.45),
            ),
          ),
          child: child,
        ),
      ),
    );
  }
}

class _TxShortcut extends StatelessWidget {
  const _TxShortcut({
    required this.icon,
    required this.title,
    required this.subtitle,
  });
  final IconData icon;
  final String title;
  final String subtitle;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Row(
      children: [
        Icon(icon, size: 23, color: theme.colorScheme.primary),
        const SizedBox(width: 10),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(title,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: theme.textTheme.labelLarge?.copyWith(
                    fontWeight: FontWeight.w800,
                  )),
              const SizedBox(height: 3),
              Text(subtitle,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: theme.textTheme.labelSmall?.copyWith(
                    color: theme.colorScheme.onSurfaceVariant,
                  )),
            ],
          ),
        ),
      ],
    );
  }
}
'''
(app / "lib/ui/overview_page.dart").write_text(home, encoding="utf-8")


# Remove the account-management destination from navigation. Authentication is
# still initiated only when the user explicitly taps Connect and no valid
# provider account exists; no account credentials are embedded in the app.
replace(app / "lib/ui/app.dart", [
    ("import 'accounts_page.dart';", "import 'browser_signin.dart';"),
    ("enum _Page { overview, servers, accounts, settings, logs, about }",
     "enum _Page { overview, servers, settings, logs, about }"),
    ("        _Page.accounts,\n", ""),
    ("""            _Page.accounts => (
              accountsIcon(Icons.people_outline_rounded),
              accountsIcon(Icons.people_rounded),
              l.navAccounts,
            ),
""", ""),
    ("""                    _Page.accounts => AccountsPage(
                      core: core,
                      settings: widget.settings,
                    ),
""", ""),
    ("                      onOpenAccounts: () =>\n                          setState(() => _page = _Page.accounts),",
     "                      onOpenAccounts: () => startAddAccount(context, core, widget.settings),"),
])
replace(app / "lib/ui/mobile_shell.dart", [
    ("import 'accounts_page.dart';", "import 'browser_signin.dart';"),
    ("""    void openAccounts() => _push(
      l.navAccounts,
      () => AccountsPage(core: core, settings: settings),
    );""",
     """    void openAccounts() => startAddAccount(context, core, settings);"""),
    ("        row(Icons.people_outline_rounded, l.navAccounts, onOpenAccounts),", ""),
])


# Keep the new home screen bilingual using the app's existing localization.
replace(app / "lib/ui/overview_page.dart", [
    ("Text('PRIVATE CONNECTION',", "Text(l.appTitle,"),
    ("title: 'Connection',", "title: l.sectionConnection,"),
    ("subtitle: 'Network options',", "subtitle: l.navSettings,"),
    ("title: 'WARP',", "title: l.warp,"),
    ("subtitle: 'Advanced route',", "subtitle: l.navServers,"),
    ("'Secure your connection',", "l.tapToConnect,"),
    ("child: const _TxShortcut(", "child: _TxShortcut("),
])


# Apply the new midnight-blue / electric-blue visual system across the app,
# including settings, server picker, dialogs, and navigation surfaces.
replace(app / "lib/ui/app.dart", [
    ("seedColor: const Color(0xFF7B8490)", "seedColor: const Color(0xFF7E9BFF)"),
    ("const Color(0xFF101316)", "const Color(0xFF0A0F18)"),
    ("const Color(0xFFF5F6F7)", "const Color(0xFFF3F6FC)"),
    ("const Color(0xFF1C2126)", "const Color(0xFF141E2D)"),
    ("const Color(0xFF171C20)", "const Color(0xFF0D1522)"),
    ("const Color(0xFFE9ECEF)", "const Color(0xFFE6ECF7)"),
    ("BorderRadius.circular(16)", "BorderRadius.circular(20)"),
])
