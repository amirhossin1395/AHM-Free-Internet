# AHM Free Internet

**Public Internet Sharing — MVP 0.1**

An open-source community networking project focused on one feature: people voluntarily sharing an authorized portion of their Internet connection for public use.

**Copyright © 2026 AHM — C-2026**

## Current status — read before installing

The current prototype is a **local gateway-consent and management dashboard**. It records a volunteer gateway, its offered bandwidth limit, and the owner's explicit consent. It can stop that registration.

**It does not yet relay Internet traffic, create VPN tunnels, build a Wi-Fi mesh, or provide free global Internet.** Do not advertise this prototype as a working free-Internet service. A real data plane, authenticated peer connections, fair-use controls, abuse prevention, and end-to-end testing are still required.

A gateway needs a real Internet connection. Its owner and ISP/network administrator must permit public sharing. The software cannot generate Internet access from nothing or make a paid connection free. The project's goal is no AHM subscription fee; free connectivity depends on volunteers or sponsors providing permitted Internet access.

## Run the developer prototype on Windows 10/11

1. Install Python 3.9+.
2. Clone or download this repository.
3. In PowerShell, run `py server.py`.
4. Open `http://127.0.0.1:8765`.

The server binds to localhost only. Do not expose this development dashboard to the public Internet.

## Tests

`py -m unittest discover -s tests -v`

## Windows EXE

Pushing a version tag such as `v0.1.0` runs the Windows GitHub Actions workflow. It runs tests, packages the prototype as a standalone EXE with PyInstaller, and attaches the EXE to a GitHub Release. The workflow can also be started manually from the Actions tab; manual runs upload an Actions artifact.

## Android and iOS

- **Android APK:** not yet available. A real Android client needs native networking integration and a secure gateway protocol; wrapping the current dashboard in an APK would not provide Internet sharing.
- **iOS:** a web app/PWA can be offered for compatible dashboard functions, but iOS does not permit an ordinary web page to act as a persistent system-wide VPN/router. A native network extension and Apple's signing/distribution requirements are needed for that.
- **No fake installer files:** releases will contain only binaries that were actually built and tested.

## Roadmap

- [x] Voluntary gateway registration and stop-sharing controls
- [x] Local dashboard and gateway status list
- [x] Explicit consent and input validation
- [x] Automated API tests
- [x] Automated Windows EXE build workflow
- [ ] Secure gateway-to-client tunnel and actual traffic forwarding
- [ ] Public coordinator with authentication, rate limits, and abuse controls
- [ ] Native Android client and signed APK
- [ ] iOS-compatible client / PWA for supported features
- [ ] End-to-end tests using explicitly authorized connections

## Languages

Python, JavaScript, HTML, CSS.

## فارسی

### هدف
ساخت شبکه‌ای اجتماعی که افراد بتوانند با رضایت خود، بخشی از اتصال اینترنتشان را برای استفاده عمومی به اشتراک بگذارند.

### وضعیت فعلی
نسخه فعلی فقط ثبت، مدیریت و توقف Gatewayهای داوطلبانه را انجام می‌دهد. هنوز ترافیک اینترنت کاربران را عبور نمی‌دهد و تونل واقعی یا اینترنت رایگان جهانی ایجاد نمی‌کند. فایل نصب جعلی منتشر نمی‌کنیم.

### نسخه ویندوز
با انتشار یک تگ مانند `v0.1.0`، گیت‌هاب تست‌ها را اجرا می‌کند، فایل مستقل EXE می‌سازد و آن را به GitHub Release اضافه می‌کند.

### اندروید و iOS
APK اندروید هنوز ساخته نشده؛ چون باید کلاینت بومی و ارتباط امن واقعی پیاده‌سازی شود. در iOS می‌توان برای قابلیت‌های داشبورد وب‌اپ ساخت، اما وب‌اپ به‌تنهایی نمی‌تواند اینترنت کل دستگاه را مانند VPN به اشتراک بگذارد. توزیع مستقیم اپ بومی iOS نیز محدودیت‌های امضا و مجوزهای اپل دارد.

## License

See [LICENSE](LICENSE).
