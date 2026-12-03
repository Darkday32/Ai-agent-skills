# Security policy

Treat skills as supply-chain inputs. Instructions, helper scripts, dependencies and fetched content can all change agent behavior. A skill does not grant permission to read secrets, send messages, spend money or publish work.

Do not place tokens, personal data, client exports or production credentials in issues or fixtures. Use de-identified or synthetic inputs unless a permitted test requires otherwise. Review executable resources and external destinations before use. Keep business and personal accounts distinct.

For a suspected exposed secret, revoke or rotate it through the owning service and stop affected workflows. Preserve a minimal redacted record. For a malicious skill, disable it, record the pinned revision, inspect affected actions and notify the responsible project owner.

GitHub private vulnerability reporting is enabled. [Report a vulnerability privately](https://github.com/Darkday32/Ai-agent-skills/security/advisories/new) through the repository Security tab; do not publish an exploit or secret in a public issue. No response-time commitment is made.

Security checks are version-specific. Passing a catalogue review is not a security certification.
