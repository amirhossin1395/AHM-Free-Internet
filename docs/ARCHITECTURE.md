# AHM Free Internet — Architecture

## Current implementation (0.2.0)

- A local Python control-plane process binds only to 127.0.0.1:8765.
- SQLite stores volunteer gateway metadata on the same computer.
- The dashboard supports explicit-consent enrollment and deactivation.
- Browser heartbeat refreshes the enrolled gateway record every 30 seconds while the dashboard remains open.
- Gateway status is derived from the last heartbeat; it is not proof of Internet reachability.
- A readiness endpoint reports platform information and whether WireGuard CLI tools are discoverable on PATH.
- The Android app is an informational companion.
- No packets are routed, proxied, or forwarded. No tunnel is created.
- The local registry is not shared across computers; it is not a public discovery service.

## Required components for a real network

1. **Coordinator:** public, authenticated API with TLS, abuse controls, durable storage, rate limits and monitoring.
2. **Node identity:** per-device identity, enrollment, key rotation, revocation and owner-controlled consent.
3. **Gateway agent:** runs only on a device whose owner authorized sharing and whose upstream provider permits it.
4. **Secure overlay:** WireGuard-based encrypted links with least-privilege peer configuration.
5. **Gateway directory:** authenticated registration, remote health checks, capacity and availability.
6. **Client application:** user-initiated connection, gateway selection, reconnect and immediate disconnect.
7. **Traffic policy:** bandwidth caps, quotas, DNS policy, abuse controls, logging minimization and clear sharing state.
8. **Operations:** deployment, monitoring, incident response, backup and independently reviewed releases.

## Deployment sequence

- First deploy the coordinator behind HTTPS/TLS and require authenticated node enrollment.
- Add a Linux/OpenWrt gateway agent and verify routing/firewall behavior in an isolated test network.
- Add a client and test only against a gateway explicitly controlled by the project owner.
- Validate DNS behavior, route leaks, disconnect, key revocation, bandwidth limits and failover.
- Only then consider a controlled community pilot.

## Safety gates before real traffic

- No unauthenticated public proxy or open relay.
- Mutual authentication and least-privilege keys.
- Encryption in transit and safe key storage.
- Explicit consent, visible sharing state, and immediate revocation.
- Rate limits, quotas, abuse reporting and gateway owner controls.
- Tests for reconnect, failover, leaks, DNS handling and shutdown.
- Review of ISP terms and applicable laws.
- Independent security review before public beta.

A mesh can route between participating nodes, but it cannot create upstream Internet access. At least one gateway must have a real, authorized Internet connection. The current local registry is only a development control plane and must not be exposed publicly.
