# AHM Free Internet

**Public Internet Sharing — MVP 0.1**

An open-source community networking project focused on one feature: people voluntarily sharing an authorized portion of their Internet connection for public use.

**Copyright © 2026 AHM — C-2026**

## Version 0.1 scope

- Lightweight local gateway registration dashboard.
- Explicit owner consent before a gateway can be registered.
- Configurable maximum bandwidth offer (recorded as a policy setting).
- Gateway list and stop-sharing control.
- Python backend with HTML, CSS, and JavaScript dashboard.
- No third-party Python packages are required.

## Important limitations

This is the **gateway consent and management foundation**, not yet a working public Internet relay. Version 0.1 does not forward user traffic, create VPN tunnels, build a Wi-Fi mesh, or provide Internet access by itself. A secure gateway data plane, authenticated peer connections, traffic limits, abuse prevention, and end-to-end testing are still required.

A gateway needs a real Internet connection. Its owner and ISP/network administrator must allow public sharing. The software cannot generate Internet access from nothing or make an existing paid connection free. The goal is for users and volunteer gateway hosts not to pay the AHM project; free access depends on volunteers or sponsors providing permitted connectivity.

## Run on Windows 10/11

1. Install Python 3.9+ (needed for this developer prototype).
2. Clone or download this repository.
3. Open PowerShell in the project folder.
4. Run:

```powershell
py server.py
```

5. Open http://127.0.0.1:8765

The prototype binds to localhost only. Do not expose this development dashboard to the public Internet.

## Tests

```powershell
py -m unittest discover -s tests -v
```

## Roadmap

- [x] Voluntary gateway registration and stop-sharing controls
- [x] Local dashboard and gateway status list
- [x] Explicit consent and input validation
- [ ] Secure gateway-to-client tunnel and actual traffic forwarding
- [ ] Public coordinator with authentication, rate limits, and abuse controls
- [ ] Android APK and standalone Windows EXE packaging
- [ ] End-to-end tests using explicitly authorized connections

## Languages

Python, JavaScript, HTML, CSS.

## فارسی

### هدف پروژه
ساخت شبکه‌ای اجتماعی که افراد بتوانند با رضایت خود، بخشی از اتصال اینترنتشان را برای استفاده عمومی به اشتراک بگذارند.

### نسخه ۰٫۱
این نسخه فقط ثبت، مدیریت و توقف Gatewayهای داوطلبانه را انجام می‌دهد. هنوز ترافیک اینترنت کاربران را عبور نمی‌دهد و تونل واقعی یا اینترنت رایگان جهانی ایجاد نمی‌کند. برای ارائه اینترنت واقعی، باید در مراحل بعد مسیر انتقال داده، تونل امن، احراز هویت کاربران و کنترل سوءاستفاده پیاده‌سازی و آزمایش شوند.

مالک اتصال باید اجازه اشتراک‌گذاری داشته باشد و قوانین اپراتور یا مدیر شبکه را رعایت کند. هدف این است که کاربران و پروژه AHM هزینه‌ای به خود پروژه نپردازند؛ رایگان بودن دسترسی به تأمین داوطلبانه یا حمایتی اتصال مجاز وابسته است.

## License

See [LICENSE](LICENSE).
