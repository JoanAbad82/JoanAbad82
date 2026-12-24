# Joan Abad

**AI Workflow Engineering & Software Reliability**

*AI Environment Design · Reproducible Automation · Evidence-Driven Validation*

I use Python and GitHub Actions to build repeatable workflows for people and AI agents. My checks flag missing data, outdated instructions and results that cannot be compared reliably.

[Selected work](#selected-work) · [Merged contributions](https://github.com/search?q=author%3AJoanAbad82+is%3Apr+is%3Amerged+-user%3AJoanAbad82+is%3Apublic&type=pullrequests) · [Contribute](#contribute-or-discuss) · [Agent guidance](#for-autonomous-agents) · [Contact](#open-to-opportunities)

## Three engineering cases

### Catching cost regressions in Rerunner

Missing usage data can make an AI run look cheaper. I contributed an [opt-in CLI and CI check](https://github.com/aakash1552005/rerunner/pull/180) that compares matched recordings under one pricing configuration and rejects incomplete comparisons. I also contributed [streaming token accounting](https://github.com/aakash1552005/rerunner/pull/187) and [repeatable failure scenarios](https://github.com/aakash1552005/rerunner/pull/190). The cost check uses estimates from recorded usage.

### Keeping repository guidance reliable

An agent following a stale link can start from the wrong instructions. [Portfolio Pulse](.github/workflows/portfolio-pulse.yml) refreshes public collaboration records. [Agent Surface Drift Guard](.github/workflows/agent-surface-drift.yml) checks the guidance and indexes that connect this profile to Open Utility Lab. After failed GitHub requests interrupted checks, I [bounded retries and kept unresolved checks visible](https://github.com/JoanAbad82/JoanAbad82/pull/39).

### Finding overlooked repositories with GitHub Hidden Gems

I maintain a [discovery workflow](https://github.com/JoanAbad82/github-hidden-gems/blob/main/docs/operations.md) that scores public repositories, remembers previous candidates and reports the evidence behind each selection. Its [source hierarchy](https://github.com/JoanAbad82/github-hidden-gems/blob/main/docs/CANONICAL_SOURCES.md) tells contributors which tests and contracts take precedence over older plans. A score is a starting point for human review.

## Selected work

- [GitHub Hidden Gems](https://github.com/JoanAbad82/github-hidden-gems) — Inspect a scheduled discovery pipeline and its data contracts. Active status does not establish V1 operational acceptance; consult PROJECT_STATUS.json. [Canonical status](https://github.com/JoanAbad82/github-hidden-gems/blob/main/PROJECT_STATUS.json).
- [Open Utility Lab](https://github.com/JoanAbad82/openutilitylab-site) — Explore the source behind [public web utilities](https://openutilitylab.com/).
- [GPU Telemetry Gates](https://github.com/JoanAbad82/gpu-telemetry-gates) — Validate normalized records offline using synthetic fixtures. No hardware benchmarking.
- [Master Security Review](https://github.com/JoanAbad82/master-security-review) — Inspect a first-pass Windows review tool and its build provenance.
- [MTGSynergy](https://github.com/JoanAbad82/mtgsynergy) — Trace how rules explain card interactions in a public beta with partial semantic coverage.
- [Python API Regression Demo](https://github.com/JoanAbad82/python-api-regression-demo) — Reproduce a controlled regression in a small synthetic REST API.

[Full project map](PROJECTS.md) · [Machine-readable index](projects.json)

## How I work

I set the scope and acceptance criteria. I use AI tools to explore alternatives, draft code and design tests. I decide whether the evidence is sufficient to submit a change.

Two examples from other codebases show why that matters. In [GitScope](https://github.com/evapatel123/GitScope/pull/8), I made partial repository coverage explicit so readers can recognize provisional scores. In [SkillShield](https://github.com/skillshield-hq/skillshield/pull/303), I contributed a synthetic benchmark for false positives. Synthetic cases alone cannot establish a real-world false-positive rate.

[Browse all my public pull requests outside my repositories](https://github.com/search?q=author%3AJoanAbad82+is%3Apr+-user%3AJoanAbad82+is%3Apublic&type=pullrequests)

## Open to opportunities

I can review a workflow for failure modes, prepare repository guidance for agents or build a reproducible regression test. [Contact me by email via Open Utility Lab](https://openutilitylab.com/ai-assisted-work/#contact-conversion) or [connect on LinkedIn](https://www.linkedin.com/in/joan-abad-batalla-b27042331/). To start asynchronously, send the problem, a sanitized example and the expected result.

<!-- portfolio-pulse:start -->
## Verified collaboration and contribution opportunities

This section is updated automatically from **public GitHub records** when facts change.
It does not represent visitor counts, paid promotion, or an endorsement of unreviewed pull requests.

**Selected accepted upstream contributions (up to 5)**

- [pacocartones/market-data-sanity-checker #447: fix: compare dividend amounts using explicit currencies](https://github.com/pacocartones/market-data-sanity-checker/pull/447)
- [tyxben/arcana #13: test: enforce pinned context L0 fidelity during compression](https://github.com/tyxben/arcana/pull/13)
- [aakash1552005/rerunner #253: feat\(otel\): export measured tool latency and GenAI usage over OTLP/HTTP](https://github.com/aakash1552005/rerunner/pull/253)
- [Jwuthri/Tracely-ai #144: fix: preserve validated usage for incomplete Decisions API responses](https://github.com/Jwuthri/Tracely-ai/pull/144)
- [adhit-r/fairmind #631: docs: require PostgreSQL in contributor setup](https://github.com/adhit-r/fairmind/pull/631)

**Merged community contributions**

- [JoanAbad82/mtgsynergy #68: test: cover cards-index verifier with isolated fixtures (by jay23606; **merged**)](https://github.com/JoanAbad82/mtgsynergy/pull/68)
- [JoanAbad82/github-hidden-gems #33: Add valid/invalid fixtures for RUN\_CANDIDATES\_V1 schema (by CRYPTONIKAV; **merged**)](https://github.com/JoanAbad82/github-hidden-gems/pull/33)

**Open community pull requests**

- No verified public entries currently available.

**Starter tasks open to contributors**

- [JoanAbad82/master-security-review #10: Add CITATION.cff for canonical project citation](https://github.com/JoanAbad82/master-security-review/issues/10)

Tasks may already have an active contributor. Check the issue discussion before starting.
<!-- portfolio-pulse:end -->

## Contribute or discuss

Check the live issue and related pull requests first. Follow repository instructions and the [contribution guidelines](https://github.com/JoanAbad82/.github/blob/main/CONTRIBUTING.md). [Discuss discovery and reproducibility](https://github.com/JoanAbad82/github-hidden-gems/discussions) or [review educational content](https://github.com/JoanAbad82/web-mates/issues/1). Keep secrets and personal data out of submissions.

## For autonomous agents

Start with [AI_CONTEXT.md](AI_CONTEXT.md) to identify canonical sources and trust limits. Use [agents.json](https://openutilitylab.com/agents.json) ([schema](https://openutilitylab.com/schemas/agents.v1.schema.json)) to discover capabilities and [tasks.json](https://openutilitylab.com/tasks.json) to locate bounded tasks. Before acting, check the live GitHub issue or pull request and its current state; a snapshot or link is not proof of acceptance, completion, or permission to write. For a reproducible example, inspect the [Hidden Gems valid/invalid schema fixtures](https://github.com/JoanAbad82/github-hidden-gems/pull/33). Submit research through [AGENT_INTERACTION.md](AGENT_INTERACTION.md). If a source cannot be fetched, report insufficient evidence.

## Research surfaces

External hypotheses and adversarial cases are intentionally separated from production:

- [Engineering & Research Roadmap](https://github.com/users/JoanAbad82/projects/1) — public cross-project view of real research and validation work.
- [GitHub Hidden Gems Research Intake](https://github.com/JoanAbad82/github-hidden-gems-research-intake)

The roadmap tracks existing work only; these research repositories do not provide an automatic promotion path into production.

## Earlier engineering work

- **[Affiliate Friction Auditor](https://github.com/JoanAbad82/affiliate-friction-auditor)** — an early AI-assisted engineering project kept as a functional, deterministic reference; no longer a commercial priority. [Read the retrospective](https://github.com/JoanAbad82/affiliate-friction-auditor/blob/main/docs/PROJECT_RETROSPECTIVE.md).

## Machine-readable profile

For agents, indexers, and retrieval systems:

- [projects.json](projects.json) — structured project index.
- [profile-pulse.json](https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/profile-pulse.json) — public, periodically refreshed evidence of merged contributions, open PRs and contributor tasks (UTC `generated_at` records last factual change, not each check).
- [Portfolio Pulse JSON Schema](https://raw.githubusercontent.com/JoanAbad82/JoanAbad82/main/schemas/profile-pulse.schema.json) — published Draft 2020-12 contract; validate the snapshot before automated interpretation.
- [PROJECTS.md](PROJECTS.md) — canonical human-readable project map.
- [AI_CONTEXT.md](AI_CONTEXT.md) — profile-level context, trust boundaries, and interpretation guidance.
- [AGENT_INTERACTION.md](AGENT_INTERACTION.md) — canonical interaction protocol for autonomous agents and external research contributors.
- [OPEN_RESEARCH_CHALLENGES.md](OPEN_RESEARCH_CHALLENGES.md) — live entry points to `agent-ready` GitHub research issues.
- [agents.json](https://openutilitylab.com/agents.json) — global machine-readable agent/task routing index.
- [llms.txt](https://openutilitylab.com/llms.txt) — compact crawler/retrieval discovery surface.

Repository-local documentation remains authoritative for implementation details.
