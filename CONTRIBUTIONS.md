# Selected open source contributions

I work on a question that cuts across AI systems and developer tools. What can we still conclude when a measurement is missing, a response is incomplete or a test checks the wrong thing?

The linked pull requests were merged by the upstream projects, except for Bise, where the maintainer adapted my contribution and credited me in the commit.

## Measuring AI systems

### SkillShield · Keeping a benchmark honest

In a two-skill regression test, confirming a valid finding made the reported alert rate fall from 1/2 to 0/1. The benchmark had excluded the flagged skill. I separated the scan observations from the reviewer's classification so both scans remain in the denominator.

I contributed the [measurement core in #303](https://github.com/skillshield-hq/skillshield/pull/303). The maintainer [extended it to a public corpus](https://github.com/skillshield-hq/skillshield/pull/330). My [follow-up fix in #359](https://github.com/skillshield-hq/skillshield/pull/359) preserves those observations during review.

### Rerunner · Measuring tool latency and cost

A fixed 150 ms duration made tool calls with different runtimes look identical. I added measured timings for live calls and kept unknown durations out of the histogram. I also added checks to prevent cost comparisons when usage data is incomplete.

[Tool timing #253](https://github.com/aakash1552005/rerunner/pull/253) · [Cost comparisons #180](https://github.com/aakash1552005/rerunner/pull/180) · [Deterministic fault injection #190](https://github.com/aakash1552005/rerunner/pull/190)

### Tracely AI · Preserving usage on partial responses

An API could return HTTP 200 and omit a requested answer. The client raised an error before recording token usage. My change preserves validated usage while still reporting the incomplete response. [Tracely AI #144](https://github.com/Jwuthri/Tracely-ai/pull/144)

## Context and knowledge engineering

### Arcana · Testing what survives compression

I turned a requirement for pinned context into a regression test. It checks that active instructions survive compression word for word and that expired or explicitly removed instructions disappear. The change adds test coverage without changing runtime policy. [Arcana #13](https://github.com/tyxben/arcana/pull/13)

### GitScope · Distinguishing missing evidence from missing files

A failed README lookup could look like evidence that a repository lacked documentation. I separated unavailable evidence from confirmed absence, exposed incomplete coverage and tightened technology matching to avoid recommendations based on partial names.

[README evidence #7](https://github.com/evapatel123/GitScope/pull/7) · [Coverage #8](https://github.com/evapatel123/GitScope/pull/8) · [Token matching #17](https://github.com/evapatel123/GitScope/pull/17)

## Runtime behavior and developer tools

### bpftrace · Checking that a probe actually fires

Listing a Rust function's symbol leaves a question unanswered. Does calling the function trigger the probe? I added a runtime regression test that checks event delivery when the Rust helper runs. [bpftrace #5398](https://github.com/bpftrace/bpftrace/pull/5398)

### Docket · Respecting Python calling conventions

Python requires positional-only arguments to be passed by position. I fixed dependency injection for tasks with those parameters so the call respects the function signature. [Docket #678](https://github.com/chrisguidry/docket/pull/678)

### Bise · Clarifying what context compaction retains

I documented what compaction keeps and where reset commands apply. The maintainer adapted the wording, moved terminal-specific guidance into the terminal section and credited me as co-author. [Original proposal #14](https://github.com/gvergnaud/bise/pull/14) · [Accepted documentation change](https://github.com/gvergnaud/bise/commit/bb4df5fc2cc15a3d0cd7795926721211d1a66591)

[Back to my profile](https://github.com/JoanAbad82)
