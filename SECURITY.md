# Security Policy

## Current security status

AHM Free Internet 0.1.0 is an early local prototype, not a production network service. It must not be exposed to the public Internet or used as an open proxy. It does not forward user traffic.

## Reporting a vulnerability

Do not publish exploitable details in a public issue. Contact the repository maintainer privately through GitHub's security reporting feature if enabled, or request a private reporting channel before sharing sensitive details.

## Deployment rules

- Keep the prototype bound to 127.0.0.1.
- Do not set up public port forwarding for this version.
- Never share a gateway without the connection owner's explicit authorization.
- Do not store ISP credentials, Wi-Fi passwords, or private keys in the repository.
- Future traffic-relay releases require authentication, encrypted transport, quotas, abuse monitoring, and an independent security review.
