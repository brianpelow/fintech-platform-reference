# ADR-008: Use a multi-agent chain for incident response

**Status**: Accepted
**Date**: 2026-03-01
**Authors**: @brianpelow
**Amended**: 2026-12-30. This record named LangGraph. IncidentPilot never used it: it runs its agents as a plain chain, with severity decided by rules. The text now describes what is built.

## Context

Incident response is slow, inconsistent, and dependent on individual
engineer knowledge. Mean time to acknowledge and mean time to restore
are above FFIEC resilience targets. Post-mortems are inconsistently
documented.

## Decision

Adopt multi-agent incident response via IncidentPilot. Agents triage
severity from rules, look up runbooks, propose who to page and draft
post-mortems. Human engineers retain final authority.

## Rationale

- Reduces MTTA from minutes to seconds for alert classification
- Consistent runbook retrieval regardless of on-call experience level
- Automated post-mortem drafts improve documentation compliance
- Rule-based severity gives the same answer for the same alert

## Consequences

Easier:
- Consistent incident response regardless of on-call engineer
- Automated post-mortem evidence for compliance audits
- Faster MTTA improves FFIEC resilience metrics

Harder:
- AI agent outputs require human review before action
- Optional language model dependency for prose

## Compliance implications

Reviewed post-mortems can support FFIEC incident documentation. They
are inputs to a control, not proof that the control operates.

## References

- github.com/brianpelow/IncidentPilot
- github.com/brianpelow/mcp-incident-intel
