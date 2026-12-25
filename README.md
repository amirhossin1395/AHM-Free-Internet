# AHM Free Internet

**نرم‌افزار متن‌باز برای مدیریت گره‌های داوطلبانه و آماده‌سازی یک شبکه اشتراک‌گذاری اینترنت با رضایت صاحبان اتصال.**

Copyright © 2026 AHM — C-2026

> **نسخه 0.2.0 — کنترل‌پلین محلی و پایش Gateway.** این نسخه ثبت داوطلب، ضربان سلامت گره‌ها و بررسی اولیه وجود ابزار WireGuard را فراهم می‌کند. هنوز تونل VPN، هماهنگ‌کننده عمومی یا انتقال واقعی ترافیک اینترنت فعال نیست.

## قابلیت‌های نسخه 0.2.0

- داشبورد فارسی و راست‌چین با طراحی AHM.
- ثبت Gateway فقط با رضایت صریح مالک اتصال.
- ذخیره محلی اطلاعات Gateway در SQLite.
- توقف ثبت مشارکت توسط کاربر.
- heartbeat مرورگر برای Gateway ثبت‌شده روی همان رایانه و نمایش آنلاین/آفلاین.
- API وضعیت و تشخیص اولیه سیستم‌عامل و وجود ابزارهای WireGuard.
- محدودسازی سرویس به 127.0.0.1 و کنترل Host/Origin.
- هدرهای امنیتی، محدودیت اندازه JSON و تست‌های خودکار.
- برنامه Android همراه برای نمایش وضعیت و راهنمای ایمنی.

## راهنمای ویندوز

1. نسخه EXE را از [GitHub Actions](https://github.com/amirhossin1395/AHM-Free-Internet/actions) یا بخش [Releases](https://github.com/amirhossin1395/AHM-Free-Internet/releases) دریافت کنید.
2. برنامه را اجرا کنید؛ داشبورد محلی در مرورگر باز می‌شود.
3. برای ثبت Gateway، نام نمایشی، نوع دستگاه، نوع اتصال و سقف پهنای باند را وارد کنید.
4. فقط در صورت مالکیت اتصال یا داشتن اجازه صریح، گزینه رضایت را فعال کنید.
5. برای توقف مشارکت، دکمه «توقف» را بزنید.

تا وقتی داشبورد در مرورگر باز است، heartbeat گره ثبت‌شده در همان مرورگر هر ۳۰ ثانیه تازه می‌شود. «آنلاین» فقط به معنی پاسخ‌گویی رکورد محلی است و سلامت اینترنت یا تونل را تأیید نمی‌کند.

## دانلود نسخه 0.2.0

- [دانلود مستقیم نسخه Windows (EXE)](https://github.com/amirhossin1395/AHM-Free-Internet/releases/download/v0.2.0/AHM-Free-Internet.exe)
- [دانلود مستقیم نسخه Android (APK)](https://github.com/amirhossin1395/AHM-Free-Internet/releases/download/v0.2.0/app-debug.apk) — پس از اجرای موفق گردش‌کار پیوست APK در GitHub Actions فعال می‌شود.
- [صفحه رسمی Release](https://github.com/amirhossin1395/AHM-Free-Internet/releases/tag/v0.2.0)

## برنامه Android

نسخه Android 0.2.0 یک برنامه همراه و راهنمای پروژه است؛ هنوز VPN، Gateway، سرویس پس‌زمینه شبکه یا کلاینت دریافت اینترنت نیست.

## وضعیت فنی و مسیر تکمیل

| بخش | وضعیت |
|---|---|
| ثبت و مدیریت Gateway محلی | آماده در 0.2.0 |
| heartbeat و نمایش وضعیت | آماده در 0.2.0 |
| بررسی اولیه WireGuard CLI | آماده در 0.2.0 |
| هماهنگ‌کننده عمومی با TLS و احراز هویت | پیاده‌سازی نشده |
| کشف گره بین رایانه‌های مختلف | پیاده‌سازی نشده |
| ایجاد و مدیریت تونل WireGuard | پیاده‌سازی نشده |
| مسیریابی و انتقال ترافیک اینترنت | پیاده‌سازی نشده |
| کلاینت مصرف‌کننده Windows/Android | پیاده‌سازی نشده |
| انتشار رسمی و امضای تولیدی APK/EXE | نیازمند پیکربندی و بررسی انتشار |

### چرا هنوز اینترنت منتقل نمی‌شود؟

شبکه مش یا تونل، اینترنت جهانی را از هیچ تولید نمی‌کند. حداقل یک Gateway باید اتصال بالادستی واقعی و مجاز داشته باشد. برای سرویس عمومی نیز به میزبان هماهنگ‌کننده قابل‌دسترسی، TLS، احراز هویت و سیاست‌های دسترسی نیاز است. ابزار WireGuard به‌تنهایی این زیرساخت را ایجاد نمی‌کند.

## امنیت

- سرویس فعلی فقط روی loopback (127.0.0.1) گوش می‌دهد.
- آن را با Port Forwarding یا روی اینترنت عمومی منتشر نکنید.
- هیچ اتصال اینترنتی را بدون اجازه مالک به اشتراک نگذارید.
- اطلاعات ورود Wi-Fi، سیم‌کارت یا حساب ISP را در برنامه وارد نکنید.
- قبل از فعال‌سازی relay عمومی باید احراز هویت، محدودسازی مصرف، ثبت رویدادهای امنیتی، مدیریت سوءاستفاده و بررسی مستقل امنیتی پیاده‌سازی شوند.

## توسعه و تست

نیازمندی زمان اجرا: Python 3.10+؛ کتابخانه‌های زمان اجرا از Python Standard Library هستند.

برای اجرای تست‌ها و داشبورد:

    python -m unittest discover -s tests -v
    python server.py

داشبورد محلی: http://127.0.0.1:8765

## فناوری‌ها

Python · JavaScript · HTML · CSS · Kotlin · Gradle

## English

AHM Free Internet 0.2.0 is a local-only gateway control plane. It supports explicit-consent gateway enrollment, local SQLite storage, browser heartbeat monitoring, basic WireGuard CLI detection, and a Persian dashboard. It does **not** yet establish tunnels, discover remote nodes, route packets, or provide Internet access. Real Internet sharing requires an authorized upstream gateway, a publicly reachable authenticated coordinator, secure tunnel provisioning, routing/firewall policy, and end-to-end security testing.

## License

See LICENSE.
