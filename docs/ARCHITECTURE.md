# AHM Free Internet — Architecture

## Current 0.1 prototype

The project currently contains a local control plane:

- Python HTTP server bound to 127.0.0.1:8765.
- SQLite database for volunteer gateway metadata.
- Browser dashboard served by the Python process.
- API endpoints for health, gateway registration, listing, heartbeat, and stopping a gateway record.

This is not a data plane. It does not create mesh links, VPN tunnels, routes, NAT rules, or Internet transit.

## Planned architecture

1. **Node identity:** each device receives a cryptographic identity and is enrolled by an authorized coordinator.
2. **Gateway agent:** an owner-operated agent advertises only the bandwidth and availability the owner has chosen.
3. **Secure overlay:** authenticated encrypted peer links connect enrolled nodes.
4. **Traffic relay:** only authorized clients can use an explicitly enabled gateway; quotas, rate limits, DNS policy, logs with privacy safeguards, and immediate revocation are mandatory.
5. **Coordinator:** distributes signed gateway metadata and health information but is not itself an Internet source.
6. **Clients:** Windows and Android clients display network state and establish approved connections.

## Gateway requirements

A gateway must have a real Internet uplink and explicit permission from the connection owner and applicable provider/network administrator. The mesh can share an existing authorized connection; it cannot create Internet connectivity or remove the underlying cost.

## Development order

Implement identity and private test-network connectivity before any public relay. Do not deploy a public traffic relay until authentication, isolation, rate limits, abuse handling, and security review are complete.
