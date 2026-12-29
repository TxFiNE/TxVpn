# TxVPN

<p align="center">
  <img src="app/assets/logo.png" alt="TxVPN logo" width="112" />
</p>

<h1 align="center">TxVPN</h1>
<p align="center"><strong>Android VPN client and ZIP configuration-package manager</strong></p>
<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white" />
  <img alt="UI" src="https://img.shields.io/badge/UI-Flutter-02569B?logo=flutter&logoColor=white" />
  <img alt="Languages" src="https://img.shields.io/badge/languages-English%20%7C%20Persian-64748b" />
  <img alt="License" src="https://img.shields.io/badge/license-GPL--3.0-blue" />
</p>

## فارسی

TxVPN یک پروژه اندرویدی در حال توسعه است؛ با رابط تیره گرافیتی و حالت روشن، و پشتیبانی از فارسی و انگلیسی.

### اجزای پروژه
- **TxVPN:** کلاینت اندرویدی Flutter با هسته VPN پروژه بالادستی.
- **TxVPN Config Manager:** ابزار جداگانه برای ساخت بسته ZIP تنظیمات و اشتراک‌گذاری آن.

### وضعیت بسته ZIP
نسخه فعلی Config Manager یک فایل ZIP با دو فایل `manifest.json` و `profile.conf` نمونه می‌سازد. این بسته فعلاً **قالب و فراداده تنظیمات** است، نه اشتراک فعال و نه اطلاعات اتصال قابل استفاده. برنامه اصلی هنوز واردکننده این قالب اختصاصی را ندارد.

ورود حساب و اتصال موجود در کلاینت حفظ می‌شود. حساب کاربری باید از مسیر رسمی ارائه‌دهنده تأیید شود؛ ایمیل و رمز عبور نباید داخل ZIP ذخیره شوند. فایل محلی به‌تنهایی نمی‌تواند محدودیت حجم، تعداد دستگاه یا تاریخ انقضا را اعمال کند. این محدودیت‌ها به بک‌اند مورد اعتماد و اتصال مجاز ارائه‌دهنده نیاز دارند.

### شفافیت و مجوز
کلاینت بر پایه یک پروژه متن‌باز بالادستی ساخته شده است. وابستگی ارائه‌دهنده و اعلان‌های حقوقی باید شفاف بمانند و مجوزها و اعلان‌های کپی‌رایت بالادستی حفظ شوند.

## English

TxVPN is an Android project in development, with a graphite dark theme, a light theme, and Persian/English localization.

### Components
- **TxVPN:** Flutter Android client built on an upstream VPN core.
- **TxVPN Config Manager:** a separate utility that creates and shares ZIP configuration packages.

### ZIP package status
The current Config Manager creates a ZIP containing `manifest.json` and a placeholder `profile.conf`. This is **configuration metadata/template only**—not an active subscription or usable tunnel profile. The main client does not yet import this custom ZIP format.

The existing supported account sign-in and connection flow remains in the client. Accounts must be authenticated through the provider's supported flow; passwords must never be stored in ZIP files. A local package cannot enforce quota, device count, or expiry. Those require a trusted backend and an authorized provider integration.

### Attribution and license
The client is based on an upstream open-source project. Provider dependencies and required legal notices must remain transparent, and upstream copyright and license notices must be preserved.

## Build Android APKs

1. Open the **Actions** tab.
2. Select **Build TxVPN and CFG Manager Android APKs**.
3. Choose **Run workflow** (the workflow also runs after pushes to `main`).
4. Wait for a successful run, then download **TxVPN-Android-APKs**.
5. Extract the artifact. APKs are grouped into **TxVPN/** and **TxVPN-CFG-Manager/**.

Artifacts are retained for 14 days.

## Repository layout
- `.github/workflows/android-apk.yml`
- `cfg-manager/lib/main.dart`
- `cfg-manager/README.md`
- `scripts/rebrand_txvpn.py`
- `TXVPN-PRODUCT-REQUIREMENTS.md`
- `README.md`

## License
See LICENSE for GPL-3.0 terms. Preserve upstream license and copyright notices in source distributions and builds.
