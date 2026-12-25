# Security Policy

## Current security status

AHM Free Internet 0.2.0 is an early local control-plane prototype, not a production network service. It must not be exposed to the public Internet or used as an open proxy. It does not forward user traffic.

The local HTTP interface binds only to 127.0.0.1. Host and Origin checks plus browser security headers reduce common local-web attack risks, but they are not a substitute for a security audit. Gateway online status only reflects a recent local browser heartbeat.

## Reporting a vulnerability

Do not publish exploitable details in a public issue. Contact the repository maintainer privately through GitHub's security reporting feature if enabled, or request a private reporting channel before sharing sensitive details.

## Deployment rules

- Keep the prototype bound to 127.0.0.1.
- Do not set up public port forwarding for this version.
- Never share a gateway without the connection owner's explicit authorization.
- Do not store ISP credentials, Wi-Fi passwords, access tokens, or private keys in the repository.
- Do not install untrusted gateway configuration files.
- Future traffic-relay releases require mutual authentication, encrypted transport, quotas, abuse monitoring, revocation, secure key storage, and independent security review.
- A real public deployment must comply with local law and the upstream Internet provider's terms.
