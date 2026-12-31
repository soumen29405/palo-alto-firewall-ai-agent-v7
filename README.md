# Palo Alto Firewall AI Agent V7 — Human Approval Demonstration

A standalone Python prototype illustrating integrity protection for human-labelled firewall change proposals using HMAC-SHA256. Standard library only; no live firewall, LLM, configuration changes, deployment or production identity system.

## Run

```bash
export APPROVAL_DEMO_KEY="replace-with-a-random-demo-secret"
python agent.py approve sample_proposal.json --reviewer reviewer-1 > approval.json
python agent.py verify approval.json
python -m unittest discover -s tests -v
```

On Windows PowerShell, set the environment variable with `$env:APPROVAL_DEMO_KEY = 'your-demo-secret'`. Keep the secret private and never commit it. Use synthetic data only.

## Architecture

Proposal JSON → Human-labelled review (manual CLI input) → HMAC signing → Integrity verification → External review

## Limitations

The reviewer name is self-declared, not authenticated. A shared secret does not prove individual identity or authorization. No RBAC, MFA, timestamps, expiration, replay protection, separation of duties, durable audit trail, approval state machine or execution. Verification only checks integrity under the supplied key; it is not authorization. Use an enterprise identity provider, server-side authorization, secure key management, durable audit and independent security review before any production implementation.

Not affiliated with Palo Alto Networks. Intended for educational use only.
