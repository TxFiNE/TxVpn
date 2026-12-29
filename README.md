# TxVPN

<p align="center">
  <img src="app/assets/logo.png" alt="TxVPN logo" width="112" />
</p>

<h1 align="center">TxVPN</h1>
<p align="center"><strong>Android VPN client and configuration-management prototypes</strong></p>
<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Android-3DDC84?logo=android&logoColor=white" />
  <img alt="UI" src="https://img.shields.io/badge/UI-Flutter-02569B?logo=flutter&logoColor=white" />
  <img alt="Languages" src="https://img.shields.io/badge/languages-English%20%7C%20Persian-64748b" />
  <img alt="License" src="https://img.shields.io/badge/license-GPL--3.0-blue" />
</p>

## فارسی

TxVPN پروژه‌ای در حال توسعه برای اندروید است. هویت بصری جدید از دو حالت خنثی تشکیل می‌شود:

- **تیره:** مشکی زغالی، خاکستری گرافیتی و جزئیات نقره‌ای.
- **روشن:** سفید و خاکستری روشن با متن خاکستری تیره.

### اجزای پروژه
- **TxVPN:** کلاینت اندروید مبتنی بر Flutter.
- **CFG Manager:** برنامه جداگانه و فعلاً نمونه اولیه رابط مدیریت سیاست اشتراک.
- **TXVPN-PRODUCT-REQUIREMENTS.md:** الزامات محصول و مواردی که باید پیاده‌سازی و آزمایش شوند.

### وضعیت فعلی
CFG Manager فعلاً فرم محدودیت مدت، حجم و تعداد دستگاه را نمایش می‌دهد و پیش‌نمایش درخواست می‌سازد. هنوز فایل امضاشده TXcfg تولید نمی‌کند و به سرور مرکزی متصل نیست. مصرف مشترک، محدودیت حجم، تعداد دستگاه و تاریخ انقضا باید در بک‌اند واقعی و مجاز اعمال شوند؛ فایل محلی به‌تنهایی این محدودیت‌ها را enforce نمی‌کند.

کلاینت TxVPN بر پایه یک پروژه متن‌باز upstream است. وابستگی فنی، ارائه‌دهنده سرویس و اعلان‌های حقوقی لازم باید شفاف بمانند و مجوزها و اعلان‌های upstream حفظ شوند.

## English

TxVPN is an Android project under development, using a calm neutral visual system:
- **Dark:** charcoal black, graphite surfaces, and silver accents.
- **Light:** white and soft-gray surfaces with dark-gray text.

### Components
- **TxVPN:** Flutter Android VPN client.
- **CFG Manager:** a separate UI prototype for preparing subscription-policy requests.
- **TXVPN-PRODUCT-REQUIREMENTS.md:** implementation requirements and release checks.

### Current status
CFG Manager currently displays validity, quota, and device-limit fields and prepares a request preview. It does not issue signed TXcfg files and is not connected to a central server. Shared usage, quota, device-count, and expiry enforcement require a real backend and an authorized provider integration. A local file cannot enforce those restrictions by itself.

The TxVPN client is based on an upstream open-source project. Provider dependencies and required legal notices must remain transparent, and upstream license notices must be preserved.

## Build both Android apps

1. Open the **Actions** tab.
2. Select **Build TxVPN and CFG Manager Android APKs**.
3. Choose **Run workflow**.
4. After success, download the **TxVPN-Android-APKs** artifact.
5. Extract it. APKs are grouped into **TxVPN/** and **TxVPN-CFG-Manager/**.

The artifact is temporary and retained for 14 days.

## Repository layout
- .github/workflows/android-apk.yml
- cfg-manager/lib/main.dart
- cfg-manager/README.md
- scripts/rebrand_txvpn.py
- TXVPN-PRODUCT-REQUIREMENTS.md
- README.md

## License
See LICENSE for GPL-3.0 terms. Preserve upstream copyright and license notices in source distributions and builds.
