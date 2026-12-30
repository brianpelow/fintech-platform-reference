# Changelog

## 2026-12-30

### Fixed
- ADR 008 said incident response runs on LangGraph. It does not; the record is amended.

### Changed
- PCI DSS references updated to v4.0.1.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.

## [Unreleased]

### Added
- CI, with tests that every catalog entry is a valid Backstage entity, every cited ADR exists and is indexed, and component names are unique.
- A security policy.

### Changed
- PCI DSS references updated to v4.0.1.
- `.env` files are ignored by git.

## [0.1.0] - 2026-04-17

### Added
- Reference architecture overview
- 8 Architecture Decision Records
- Backstage catalog definitions for 6 core services
- SLO specifications for all P0 services
- Runbook templates for common operational scenarios
- Compliance mapping for PCI-DSS, SOX, and FFIEC
