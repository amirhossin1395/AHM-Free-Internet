# Changelog

## 0.1.1 — Local prototype hardening
- Added local Host and Origin checks to reduce cross-origin and DNS-rebinding risks.
- Added browser security headers and no-store responses.
- Rejected non-object JSON request bodies safely.
- Added security regression tests.
- Windows app now opens the local dashboard in the default browser.
- Android app now provides a user-facing project guide and safety status.
- Android CI artifact is explicitly a test APK, not a production release.
- Clarified platform status and current limitations.

## 0.1.0 — Initial prototype
- Local Python gateway registry API.
- Explicit-consent volunteer gateway records and bandwidth metadata.
- Responsive dark dashboard.
- Unit tests.
- Windows standalone EXE workflow.
- Initial Android debug APK project.
- Clear documentation that real Internet traffic forwarding is not implemented.
