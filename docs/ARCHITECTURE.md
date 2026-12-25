# AHM Free Internet — Architecture

## Current implementation (0.1.1)

- A local Python control-plane process binds to 127.0.0.1:8765.
- SQLite stores volunteer gateway metadata on the same computer.
- The browser dashboard can register and deactivate a volunteer record.
- Host and Origin checks restrict browser access to the local application.
- The Android application is an informational companion.
- No packets are routed, proxied, or forwarded. No tunnel is created.

## Intended network architecture (not implemented)

1. **Identity and enrollment:** each device receives a unique identity after explicit owner consent.
2. **Gateway agent:** runs only on a device whose owner has authorized sharing and whose upstream service permits it.
3. **Secure overlay:** WireGuard-based encrypted links with key rotation and revocation.
4. **Gateway directory:** authenticated registration, health checks, capacity and availability.
5. **Client selection:** select an available gateway according to health, latency, capacity and policy.
6. **Traffic policy:** explicit bandwidth caps, fair-use quotas, abuse controls and a clear disconnect action.
7. **Operations:** monitoring, audit logs, incident response and independently reviewed releases.

## Required safety gates before real traffic

- No unauthenticated public proxy or open relay.
- Mutual authentication and least-privilege keys.
- Encryption in transit and safe key storage.
- Explicit consent, visible sharing state, and immediate revocation.
- Rate limits, quotas, abuse reporting and gateway owner controls.
- Tests for reconnect, failover, leaks, DNS handling and shutdown.
- Review of ISP terms and applicable laws.
- Security review before any public beta.

A mesh can route between participating nodes, but it cannot create upstream Internet access. At least one gateway must have a real, authorized Internet connection.
