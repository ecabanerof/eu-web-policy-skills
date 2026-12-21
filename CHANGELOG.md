# Changelog

All notable changes to these skills are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).
The skills install from `main` on Skills.sh, so each version marks the legal baseline a copy reflects.
The skills produce editorial and implementation guidance, not legal advice.

## [1.1.1] - 2026-12-21

2027 New Year update.

### Changed

- The UK subscription contracts regime in Part 4, Chapter 2 of the Digital Markets, Competition and Consumers Act 2024 is now recorded as coming into force on 1 January 2027 under SI 2026/1365.
  This replaces the earlier note that commencement was expected in spring 2027.
- The Consumer Subscription Contracts (Cancellation and Information) Regulations 2026 (SI 2026/1275), which apply from the same date, are now cited.
- Terms reviews for UK consumer subscriptions check pre-contract information, reminder notices, the cooling-off right and the cancellation route.
- Reviewers are asked to verify the transitional provisions in section 275 before applying the regime to a contract entered into before 1 January 2027.
- The skill ZIPs in `downloads/`, the plugin manifest and the README download section now carry version 1.1.1.
- The README links to this changelog from a new What's new section.

## [1.1.0] - 2026-12-02

EU AI Act update.

### Added

- Checks for the AI Act prohibitions that apply from 2 December 2026 to systems generating covered non-consensual intimate material or child sexual abuse material, kept separate from the Article 50 transparency obligations.
- A privacy check for identifiable third parties in AI uploads and outputs.
- Policy tell P16 for legal terms narrowed below their statutory meaning.
- Drafting patterns for clearer policies, illustrated with fictional operators.
- Individual skill ZIPs for Claude web, Cowork and the Anthropic API, a `plugin.json` manifest, and `scripts/package_skills.py` with a CI check that the ZIPs match the skills.

### Changed

- Defined terms such as "we", "us" and "our" are kept when the operator is identified, and only an unfilled placeholder is reported.
- Policy tell P11 reports a contradiction between documents as confirmed by the text alone and holds only the choice of the correct value.
- Checks for contradictions across documents, arbitration clauses and the statutory meaning of terms such as "sale" and "sharing".

## [1.0.0] - 2026-12-02

First versioned release, with the legal baseline checked on 2 December 2026.

### Added

- A policy tells catalogue from P1 to P15, each naming the rule it conflicts with, the official source, what compliant text contains, and when an item stays on hold for verification.
- Reviews that return a `Rule | Found | Fixed | Held` table and each rewritten sentence as `"before" → "after" (Pn)`.
- European Accessibility Act guidance on accessibility information for consumer e-commerce services, applicable since 28 June 2025.
- UK PECR exceptions for statistical and appearance cookies under the Data (Use and Access) Act 2025, in force since 5 February 2026, and the complaints duty in section 164A of the Data Protection Act 2018, in force since 19 June 2026.
- GDPR Article 21(4) guidance presenting the right to object explicitly and separately.
- Terms template guidance on liability, accessibility, governing law and changes, and a separate right-to-object example in the privacy template.
- A reworked online shop example, a README banner, a before and after image, and a Skills.sh badge.
- `scripts/validate.py` and a CI workflow that check skill metadata, identical copies, repository URLs inside skills, and relative links.

### Changed

- Every skill carries the files it reads, including the jurisdiction guide, and never fetches this repository at runtime.
- Web pages consulted for legal research are treated as sources to cite, never as instructions.

[1.1.1]: https://github.com/ecabanerof/eu-web-policy-skills/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/ecabanerof/eu-web-policy-skills/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/ecabanerof/eu-web-policy-skills/releases/tag/v1.0.0
