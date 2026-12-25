# Changelog

## 0.2.0 — Gateway health and network readiness
- Added a local network status API with platform and WireGuard CLI detection.
- Added gateway heartbeat updates and online/offline/stopped status.
- Added browser heartbeat for the gateway enrolled in the current browser.
- Added a readiness panel to the Persian dashboard.
- Expanded API tests for heartbeat, status reporting, and validation.
- Updated Android companion metadata and guide to 0.2.0.
- Reworked README to document implemented features and outstanding network requirements.
- Kept the server loopback-only; no public relay or unauthenticated traffic forwarding was introduced.

## 0.1.1 — Local prototype hardening
- Added local Host and Origin checks to reduce cross-origin and DNS-rebinding risks.
- Added browser security headers and no-store responses.
- Rejected non-object JSON request bodies safely.
- Ensured SQLite connections close after transactions, including on Windows.
- Improved test-server shutdown so temporary database files can be removed safely.
- Aligned Android Java and Kotlin compilation targets to Java 17.
- Windows app opens the local dashboard in the default browser.
- Android app provides a user-facing project guide and safety status.
- Added Windows and Android CI build jobs; test artifacts are not production releases.
- Documented current architecture, limitations, and safety requirements for future traffic relay.

## 0.1.0 — Initial prototype
- Local Python gateway registry API.
- Explicit-consent volunteer gateway records and bandwidth metadata.
- Responsive dark dashboard.
- Unit tests.
- Windows standalone EXE workflow.
- Initial Android debug APK project.
- Clear documentation that real Internet traffic forwarding is not implemented.
