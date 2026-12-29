# TxVPN

<p align="center">
  <img src="app/assets/logo.png" alt="TxVPN logo" width="112" />
</p>

<h1 align="center">TxVPN</h1>
<p align="center"><strong>A clean, fast and privacy-conscious VPN client for Android</strong></p>
<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white" />
  <img alt="Built with Flutter" src="https://img.shields.io/badge/UI-Flutter-02569B?logo=flutter&logoColor=white" />
  <img alt="Language" src="https://img.shields.io/badge/languages-English%20%7C%20Persian-64748b" />
  <img alt="License" src="https://img.shields.io/badge/license-GPL--3.0-blue" />
  <img alt="Build" src="https://img.shields.io/badge/build-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white" />
</p>

<p align="center">
  <em>Minimal design. Clear server information. Smooth everyday use.</em>
</p>

---

## فارسی | معرفی TxVPN

**TxVPN** یک پروژه کلاینت VPN برای اندروید است که هدف آن ارائه رابطی مدرن، سریع، روان و قابل‌استفاده به زبان فارسی و انگلیسی است. این مخزن بر پایه نسخه مشخصی از پروژه متن‌باز Arman VPN ساخته می‌شود و تغییرات برند و بسته‌بندی اندروید TxVPN را در فرایند CI اعمال می‌کند.

> **وضعیت پروژه:** این پروژه در حال توسعه است. وجود قابلیت در این سند به معنی پیاده‌سازی یا آزمایش موفق آن در نسخه منتشرشده نیست. وضعیت واقعی هر قابلیت باید با کد و خروجی آخرین GitHub Actions بررسی شود.

### اهداف اصلی

- رابط کاربری تیره و روشن با هویت بصری مشکی، نقره‌ای و سفید.
- عملکرد روان و پاسخ‌گویی سریع، حتی روی گوشی‌های اقتصادی.
- پشتیبانی از زبان فارسی (RTL) و انگلیسی (LTR).
- نمایش کشورها و موقعیت‌هایی که سرویس‌دهنده و هسته VPN واقعاً ارائه می‌کنند.
- نمایش پینگ واقعی هر موقعیت بر حسب میلی‌ثانیه؛ بدون عددسازی.
- مدیریت فایل‌های کانفیگ سازگار با هسته VPN.
- ساخت APK اندروید از طریق GitHub Actions، بدون نیاز به نصب Flutter روی رایانه توسعه‌دهنده.

### کشورها و پینگ

TxVPN باید فهرست موقعیت‌ها را از API هسته VPN دریافت کند؛ فهرست کشورها نباید به چند کشور ثابت و از پیش‌نوشته‌شده محدود شود.

برای هر موقعیت، رابط کاربری در صورت وجود داده معتبر باید موارد زیر را نشان دهد:

- نام کشور و پرچم آن
- پینگ واقعی بر حسب ms
- وضعیت دسترس‌پذیری
- زمان آخرین اندازه‌گیری
- امکان تازه‌سازی و مرتب‌سازی بر اساس پینگ

تعداد کشورها به زیرساخت و موقعیت‌هایی بستگی دارد که سرویس‌دهنده واقعاً ارائه می‌کند. TxVPN نمی‌تواند با تغییر رابط کاربری، سرور جدیدی در یک کشور ایجاد کند. اگر اندازه‌گیری پینگ در دسترس نباشد، باید وضعیت «نامشخص» یا «اندازه‌گیری نشد» نمایش داده شود.

### زبان‌ها

- English
- فارسی

زبان برنامه باید از تنظیمات قابل تغییر باشد و انتخاب کاربر ذخیره شود. در حالت پیش‌فرض می‌توان از زبان سیستم استفاده کرد. تمام متن‌های جدید باید در فایل‌های ترجمه انگلیسی و فارسی اضافه شوند.

### طراحی و انیمیشن

- انتقال کوتاه و هدفمند میان صفحات
- بازخورد بصری هنگام انتخاب کشور و تغییر وضعیت اتصال
- انیمیشن‌های سبک برای نمایش بارگذاری و به‌روزرسانی فهرست
- رعایت تنظیمات کاهش حرکت سیستم
- پرهیز از افکت‌های سنگین، تاری گسترده و انیمیشن دائمی غیرضروری

روانی رابط فقط به انیمیشن وابسته نیست: عملیات شبکه و تست پینگ باید غیرهم‌زمان انجام شوند و نباید رابط کاربری را متوقف کنند.

### مدیریت فایل‌های CONFIG

در TxVPN، کانفیگ یک **فایل واقعی** است، نه یک پروفایل خالی با نام دلخواه.

رفتار مورد انتظار:

1. واردکردن فایل از حافظه دستگاه
2. تشخیص فرمت و اعتبارسنجی سازگاری آن با هسته VPN
3. نمایش نام فایل، فرمت، اندازه و زمان ورود
4. انتخاب فایل سازگار برای استفاده
5. خروجی‌گرفتن یا حذف فایل
6. نگهداری امن فایل‌ها در فضای ذخیره‌سازی برنامه

فقط فرمت‌هایی باید پشتیبانی شوند که هسته VPN واقعاً قادر به پردازش آن‌هاست. پیش‌نمایش فایل نباید رمز عبور، توکن، کلید خصوصی یا اطلاعات محرمانه را آشکار کند. تا زمانی که واردسازی و اتصال واقعی پیاده‌سازی و آزمایش نشده‌اند، این موارد قابلیت برنامه‌ریزی‌شده محسوب می‌شوند، نه قابلیت آماده.

### محدودیت حساب‌ها و سرویس‌دهنده

سقف حجم، تعداد دستگاه‌ها و تاریخ انقضا فقط زمانی قابل اعمال واقعی هستند که سرویس‌دهنده یا بک‌اند مجاز از آن‌ها پشتیبانی کند. نمایش گزینه در برنامه به‌تنهایی محدودیت سمت سرور ایجاد نمی‌کند. این مخزن ادعا نمی‌کند که حساب‌های Mozilla/Firefox امکان ساخت اشتراک سفارشی TxVPN را فراهم می‌کنند.

---

## English | About

**TxVPN** is an Android VPN-client project focused on a modern, responsive interface, real server-location information, and English/Persian localization. It is based on a pinned release of the open-source Arman VPN project. The repository applies TxVPN branding and Android package changes during the CI build.

> **Development status:** TxVPN is under development. A feature described here is not necessarily implemented or release-ready. Check the source code and the latest workflow run for verified status.

### Product goals

- A polished dark and light interface with a black, silver and white visual identity.
- Responsive interactions on entry-level Android devices.
- English and Persian localization, including correct LTR/RTL layouts.
- A dynamic list of locations actually supplied by the VPN core/provider.
- Real per-location latency measurements, shown in milliseconds.
- File-based configuration management for formats supported by the VPN core.
- Android APK builds through GitHub Actions.

### Locations and latency

The app should display every location returned by the configured VPN core, rather than relying on a hard-coded country list. Where valid measurements are available, each location should show its country name, flag, latency in milliseconds, availability, and last-test time.

The number of available countries depends on the provider's actual infrastructure. The UI cannot create endpoints in countries where the provider has no servers. Missing measurements must be shown as unavailable—not replaced with invented ping values.

### Localization

TxVPN targets:

- **English**
- **Persian**

Users should be able to change the app language in Settings. The selected language should persist, and the layout must correctly switch between left-to-right and right-to-left. New UI strings must be added to both localization resources.

### Motion and performance

TxVPN aims for subtle, purposeful motion: short page transitions, clear selection feedback, and lightweight loading states. Animations should respect the system's reduced-motion preference.

Network requests and latency tests must run asynchronously. The UI should remain interactive while tests run, keep valid cached results visible during refresh, and avoid unnecessary repeated work. Smoothness must come from efficient rendering and responsive code—not from decorative effects that consume resources.

### File-based CONFIG management

A CONFIG is an actual file, not an empty named profile. The intended workflow is to import a file, validate its format against the VPN core, display safe metadata, select a compatible file, export it, or remove it.

Only formats supported by the selected core should be advertised. Sensitive values such as passwords, tokens and private keys must not be exposed in plain-text previews or logs. File import and connection behavior must be verified before being described as production-ready.

### Provider-side limits

Quota, device-count and expiry enforcement require an authorized provider or backend integration. Client-side settings alone cannot enforce server-side restrictions. This project does not claim that Mozilla/Firefox accounts provide custom TxVPN subscriptions or configurable limits.

---

## Repository structure

```text
TxVpn/
├── .github/
│   └── workflows/
│       └── android-apk.yml       # Manual Android build workflow
├── scripts/
│   └── rebrand_txvpn.py          # Applies TxVPN branding to pinned source
├── TXVPN-PRODUCT-REQUIREMENTS.md # Product requirements and implementation targets
├── TXVPN-ANDROID-STATUS.md       # Build baseline and known limitations
└── README.md
```

The Flutter application source is downloaded from the pinned upstream release during the workflow. It is not currently stored as a complete Flutter source tree in this repository.

## Build an Android APK with GitHub Actions

The repository includes a manually triggered workflow:

1. Open the **Actions** tab in this repository.
2. Select **Android APK** (or the workflow named for the Android build).
3. Choose **Run workflow**.
4. Wait for the workflow to finish.
5. Open the completed run and find **Artifacts**.
6. Download the `TxVPN-Android-APK` artifact and extract the APK files.

The workflow prepares the pinned upstream source, applies TxVPN branding, builds the Go mobile core, installs the Android build dependencies, and runs the Flutter release build.

**Important:** An artifact is available only after a successful workflow run. A queued, running, or failed workflow does not mean an APK has been produced. Read the first failing step in the workflow log when a build fails.

## Build prerequisites and technical notes

The CI workflow currently uses:

- Flutter stable
- Java 21
- Go
- Android SDK and the NDK version required by the pinned source
- gomobile to generate the Android core library (`core.aar`)

The generated `core.aar` is created during CI and is not committed to this repository.

## Upstream project and license

TxVPN is derived from **armanlife/arman-vpn-client**, pinned to release **v1.0.24**. The upstream project is licensed under **GNU General Public License v3.0 (GPL-3.0)**.

- Upstream source: https://github.com/armanlife/arman-vpn-client
- Upstream release: https://github.com/armanlife/arman-vpn-client/releases/tag/v1.0.24
- License: see the upstream `LICENSE` file and preserve all required copyright and license notices in redistributed builds.

TxVPN is an independent, unofficial project and is not affiliated with or endorsed by Mozilla or Firefox. Product names and trademarks remain the property of their respective owners.

## Security and privacy principles

- Never commit account passwords, access tokens, private keys, signing keys, or production secrets.
- Do not print sensitive configuration contents in build logs.
- Validate imported files before passing them to the VPN core.
- Keep provider authentication and quota enforcement on authorized services.
- Review dependencies and upstream changes before updating the pinned source.

## Current development checklist

This checklist describes the intended work and must be updated as features are implemented and tested.

- [x] TxVPN branding script and Android package rename
- [x] Manual GitHub Actions Android build workflow
- [x] Product requirements for locations, latency, localization, motion and CONFIG files
- [ ] Verify a complete successful Android APK build
- [ ] Implement and test the final TxVPN visual redesign
- [ ] Verify English/Persian language switching throughout the app
- [ ] Verify real location and per-location ping behavior on supported providers
- [ ] Implement and test persistent file-based CONFIG import/export/selection
- [ ] Add reduced-motion support and performance tests
- [ ] Integrate authorized provider-side quota/device/expiry controls, if available

## Contributing

Before proposing a change:

1. Keep the upstream license and notices intact.
2. Avoid claiming an unimplemented feature is available.
3. Add translations for both English and Persian UI strings.
4. Keep network work asynchronous and UI animations lightweight.
5. Test Android builds through the repository workflow.
6. Document provider/API requirements and any unsupported formats.

---

<p align="center">
  <strong>TxVPN</strong><br/>
  <sub>Built with a focus on clarity, responsiveness and honest connection information.</sub>
</p>
