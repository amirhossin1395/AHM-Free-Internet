# AHM Free Internet

**Open-source community network software for voluntary, permission-based Internet sharing.**

Copyright © 2026 AHM — C-2026

> **Status: early prototype 0.1.0.** The current build is a local gateway registry and dashboard. It does **not** route Internet traffic, create VPN tunnels, or provide free global Internet access.

## Current prototype
- Lightweight Python control server using the standard library.
- SQLite storage for volunteer gateway records.
- Explicit consent, bandwidth metadata, heartbeat endpoint, and stop-registration control.
- Persian RTL dashboard.
- Automated API tests.
- Windows standalone EXE workflow.
- Initial Android APK project (dashboard/status placeholder only).

## Important limitations
Gateway registration is metadata only; it does not share the gateway's connection. Real packet forwarding, secure peer tunnels, NAT, public coordination, production authentication, abuse prevention, and end-to-end testing are not implemented. Do not advertise this version as a working free-Internet service.

A gateway needs an actual Internet connection. Its owner and ISP/network administrator must permit public sharing. The software cannot generate Internet access from nothing or make a paid connection free. The project's goal is no AHM subscription fee; free connectivity depends on volunteers or sponsors providing permitted Internet access.

## Windows 10/11 — run from source
Requires Python 3.9+:
```powershell
py server.py
```
Open http://127.0.0.1:8765

The server binds to localhost only. Do not expose this prototype directly to the public Internet.

## Tests
```powershell
py -m unittest discover -s tests -v
```

## Windows EXE
The Windows workflow runs tests, packages the prototype as a standalone EXE, and uploads an Actions artifact. On a version tag it also publishes the verified build artifact to a GitHub Release. The EXE bundles Python; end users do not need a separate Python installation.

## Android APK
The Android project currently builds a **debug prototype APK** showing project status. It is not yet a mesh node and cannot share or receive Internet traffic. The APK workflow uploads a debug artifact for testing. A production APK needs a native networking client, secure protocol, tests, and a managed signing key.

## iOS
Not in scope. This project targets Windows EXE and Android APK only.

## Responsible use
Only share a connection you own or are explicitly authorized to share. Check ISP terms, local laws, data caps, and network-owner policies. Never run an unauthenticated public proxy or open relay. Any future gateway relay must include authenticated peers, quotas, monitoring, abuse response, and an immediate stop switch.

## Roadmap
1. **0.1.x — Control plane:** gateway registry, consent, dashboard, tests, reproducible builds.
2. **0.2.x — Trusted overlay:** authenticated node identities and encrypted peer links on a private test network.
3. **0.3.x — Controlled relay:** opt-in traffic forwarding with strict peer authorization, quotas, abuse controls, and security review.
4. **1.0 — Community deployment:** independent audit, signed releases, and end-to-end tests with explicitly authorized connections.

## Languages
Python, JavaScript, HTML, CSS, Kotlin, and Gradle.

## فارسی

### هدف پروژه
ساخت شبکه‌ای اجتماعی که افراد بتوانند با رضایت و مجوز لازم، بخشی از اتصال اینترنتشان را برای استفاده عمومی به اشتراک بگذارند.

### وضعیت فعلی
نسخه ۰٫۱ فقط Gatewayهای داوطلبانه را ثبت و مدیریت می‌کند. هنوز ترافیک اینترنت کاربران را عبور نمی‌دهد، تونل واقعی ندارد و اینترنت رایگان جهانی ارائه نمی‌کند. فایل نصب یا قابلیت غیرواقعی منتشر نمی‌کنیم.

### ویندوز
گردش‌کار GitHub Actions پس از اجرای تست‌ها، فایل مستقل EXE می‌سازد. Python داخل فایل EXE بسته‌بندی می‌شود و کاربر نهایی نیازی به نصب جداگانه Python ندارد.

### اندروید
پروژه فعلی فقط یک APK آزمایشی برای نمایش وضعیت پروژه می‌سازد؛ هنوز گره شبکه نیست و اینترنت را به اشتراک نمی‌گذارد. برای نسخه عملیاتی باید کلاینت بومی، پروتکل امن و موتور انتقال ترافیک ساخته و آزمایش شود.

### iOS
در محدوده این پروژه نیست. فقط Windows و Android هدف هستند.

## License
See [LICENSE](LICENSE).
