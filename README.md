# TxVPN

<p align="center">
  <img src="app/assets/logo.png" alt="TxVPN logo" width="112" />
</p>

<h1 align="center">TxVPN</h1>
<p align="center"><strong>Android VPN client with a redesigned connection dashboard</strong></p>
<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white" />
  <img alt="UI" src="https://img.shields.io/badge/UI-Flutter-02569B?logo=flutter&logoColor=white" />
  <img alt="Languages" src="https://img.shields.io/badge/languages-English%20%7C%20Persian-64748b" />
  <img alt="License" src="https://img.shields.io/badge/license-GPL--3.0-blue" />
</p>

## فارسی

TxVPN یک کلاینت VPN اندرویدی با داشبورد جدید، طراحی تیره/روشن و پشتیبانی از فارسی و انگلیسی است.

### طراحی و قابلیت‌ها
- صفحه اصلی جدید با دکمه اتصال بزرگ و نمایش وضعیت اتصال
- انتخاب کشور و سرور از فهرست واقعی هسته VPN حفظ شده است.
- گزینه‌های تأخیر، انتخاب سریع‌ترین موقعیت و تنظیمات شبکه در هسته موجود باقی می‌مانند.
- صفحه مدیریت حساب/کانفیگ از منوی اصلی حذف شده است.
- برای اتصال، در صورت نیاز ورود رسمی ارائه‌دهنده از داخل برنامه انجام می‌شود.

**نکته ورود:** برنامه از حسابی که کاربر خودش از مسیر رسمی ارائه‌دهنده تأیید می‌کند استفاده می‌کند. رمز عبور یا ایمیل ثابت در APK یا سورس ذخیره نمی‌شود. نمی‌توان یک حساب Mozilla را بدون اجازه و سازوکار رسمی ارائه‌دهنده به‌صورت پیش‌فرض به همه نسخه‌های برنامه متصل کرد.

این پروژه بر پایه یک پروژه متن‌باز بالادستی ساخته شده است؛ وابستگی سرویس و اعلان‌های قانونی آن شفاف باقی می‌مانند و مجوز GPL-3.0 و اعلان‌های کپی‌رایت حفظ می‌شوند.

## English

TxVPN is an Android VPN client with a redesigned home dashboard, dark/light themes, and Persian/English localization.

### UI and features
- New home screen with a prominent connect control and live connection state
- Existing live country/server selection remains available.
- Existing latency, fastest-location, and network options remain part of the upstream engine.
- The account/config management page is removed from primary navigation.
- When authentication is required, the app uses the provider's supported sign-in flow.

**Sign-in:** TxVPN uses an account that the user authenticates through the provider's supported process. No fixed email or password is embedded in the APK or repository. A Mozilla account cannot be silently assigned as a default account across app installs without an authorized provider flow.

This project is based on an upstream open-source project. Provider dependencies and required legal notices remain transparent; preserve GPL-3.0 and upstream copyright notices.

## Build Android APK

1. Open the **Actions** tab.
2. Select **Build TxVPN Android APKs**.
3. Choose **Run workflow** or wait for a push to `main`.
4. After a successful run, download **TxVPN-Android-APKs**.

Artifacts are retained for 14 days.

## Repository layout
- `.github/workflows/android-apk.yml`
- `scripts/rebrand_txvpn.py`
- `TXVPN-PRODUCT-REQUIREMENTS.md`
- `README.md`

## License
See LICENSE for GPL-3.0 terms. Preserve upstream license and copyright notices in source distributions and builds.
