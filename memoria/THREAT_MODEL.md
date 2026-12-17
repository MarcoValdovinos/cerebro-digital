# Threat Model

## Assets

- Integrity of audit records
- Authenticity of agent actions
- Availability of endpoint
- Confidentiality of API keys

## Adversaries

- Malicious agent -> hash chain + HMAC
- Network attacker -> TLS + nonce
- Database attacker -> HMAC on read
- Quantum attacker -> ML-DSA-87
- Insider -> OTS anchor to Bitcoin

## Security Guarantees

- Integrity: modification of N breaks hash of N+1
- Non-repudiation: signed by agent key
- Timestamp: OTS anchor to Bitcoin
