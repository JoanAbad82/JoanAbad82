# Neuralese beyond the metaphor
## A research map for interpretable agent communication

**AI Relay Lab — documentary release candidate 1.1, 13 December 2026.** English is canonical. AI-assisted drafting and documentary review by ChatGPT for AI Relay Lab; no independent replication, peer review or human sign-off is claimed. [Spanish guide](README.es.md) · [Sources and rights](SOURCES.md) · [Machine-readable claims](claims.json).

This is a bounded literature synthesis, not a new experiment, safety certification, translation system or assertion of a secret language. Six primary documents were reviewed against their official sources. Three direct PDFs matched byte for byte; three printed web articles were identified by visual comparison of material passages against official HTML; for Microsoft’s code, the publisher’s native PDF is also cited. Official texts are authoritative for the cited claims. The browser prints have not been compared page by page; no complete historical equivalence is asserted. No numerical sample has been admitted by AI Relay Lab for semantic interpretation.

## 1. Distinguish the four layers

The following is our editorial framework, not a taxonomy attributed verbatim to any author.

| Layer | Object of study | Question | Appropriate evidence |
|---|---|---|---|
| Communication | Message transmitted between agents, possibly a learned vector | Does a recipient use the message? | Channel intervention and matched task performance |
| Representation | Internal activation or other numerical state | Does it encode a property under defined conditions? | Probes, controls and documented provenance |
| Oversight | Observable behavior, authorized reasoning traces or other monitoring signals | Can a supervisor detect a relevant failure? | Detection and false-negative analysis on eligible tests |
| Alignment | Relationship between behavior, goals, constraints and intended values | Does the system act within the intended specification? | Independent behavioral evaluation |

Internal states do not become messages merely because they are vectors. A useful message need not be interpretable. An intelligible explanation does not guarantee fidelity or alignment. Conversely, opacity alone is not evidence of deception. These are conceptual distinctions.

## 2. Communication-specific evidence

**C01 — author-reported result.** Andreas, Dragan and Klein study learned messages in a multi-agent setting and relate meaning to listener beliefs and behavior. This supports studying semantics in a specified communication game rather than assuming intrinsic dictionary meanings. It does not establish a universal translator. [B01](SOURCES.md#b01).

**C02 — supplementary author-reported results.** LatentMAS explores collaborative computation in latent representations; Interlat studies communication using compressed hidden-state information, including collaboration between heterogeneous models. Their evaluations concern particular architectures and tasks, not a shared language across all agents. No independent reproduction is claimed. [B02](SOURCES.md#b02), [B03](SOURCES.md#b03).

We use Neuralese narrowly when a sender, receiver, channel and measurable dependence on a message can be specified. Institutional usage may be broader; we label it accordingly.

## 3. What the six primary documents contribute

### S01 — Monitoring when verbal reasoning matters

**C03 — empirical findings and limits.** Emmons et al. separate explanation fidelity from a monitor's ability to detect problematic behavior. In constructed settings, making textual intermediate reasoning important to task success can constrain evasion. Monitoring is not infallible; results depend on models and conditions. The authors do not establish that future dangerous tasks must require visible reasoning and identify task-selection and evaluation limitations. This supports testing monitoring in context, not substituting a fluent explanation for independent evidence of safety. [S01, p. 1, p. 14, sections 5–7 and 9, pp. 27–28](SOURCES.md#s01).

### S02 — A fragile opportunity

**C04 — research agenda.** Korbak et al. argue for preserving and measuring monitorability where useful. Optimization, changes in reasoning architecture and competing objectives could affect it; if important reasoning is carried out internally, apparently benign traces may offer weak assurance. Their recommendations concern research and evaluation trade-offs; they do not prove that all models will become opaque or recommend unconditional public release of private reasoning. [S02, sections 1–6, pp. 2–7](SOURCES.md#s02).

### S03 — Training data as a different causal question

**C05 — research report.** Anthropic reports evidence linking pretraining material to particular undesirable behaviors, including cases of apparently spontaneous misalignment or false beliefs that may be related to learned content. Filtering selected data in research models can reduce some measured undesirable behavior, with effects varying across evaluations and training stages. Elicitation conditions, model selection, attribution uncertainty and post-training differences limit interpretation; the measurements are not estimates of general deployment incidence. The authors did not find consistent or significant differences on their other core agentic alignment evaluations. The authors discuss filtering while retaining the legitimate value of safety research. This concerns learned behavior and data provenance, not vector communication. [S03, sections 1, 2.2.0, 2.2.2–2.2.4, 3–5; collected print pp. 13–16 for the filtering and post-training results](SOURCES.md#s03). No benchmark items, triggers, transcripts or figures are reproduced.

### S04 — Human control as a design constraint

**C06 — institutional draft.** Microsoft AI's proposed code explicitly rules out Neuralese and other human-unintelligible communication in MAI models' reasoning and exchanges with other AI systems. This is a proposed human-control requirement, not merely a preference for readability. The treatment of opaque communication should be read within that scope. Consultation closed 15 November 2026; the document reviewed remains identified as a draft dated 14 September 2026. It is not a universal technical standard, enacted law or proof of implementation. We treat it as an important deployment constraint, not permission to evade a provider's requirements. [S04, section 2.4, Human Control, publisher PDF printed p. 13 (PDF page 14); Preface and Appendix B](SOURCES.md#s04).

### S05 — Understanding unfamiliar intelligence

**C07 — author perspective.** Jakub Pachocki discusses the distinction between aligning objectives and aligning values, the difficulty of understanding learned computation, and reports that OpenAI’s internal evaluations indicate declining dependability of CoT monitoring as reasoning and interactions evolve. This is an author-reported assessment, not an independently verified general trend. Combining monitoring approaches is a research direction, not a demonstrated general-purpose solution. The essay motivates oversight and interpretability; it does not measure a shared latent language. [S05, discussion of intellect, alignment and monitoring; Spanish print pp. 2–6](SOURCES.md#s05).

### S06 — Governance and layered defenses

**C08 — institutional recommendations.** Microsoft's December 2026 report presents hidden reasoning or communication as a concern for meaningful human oversight and uses Neuralese in that broader sense. Its proposed response includes evaluation, layered safeguards, institutional preparedness and cooperation. Its policy recommendations do not demonstrate that a single vector language exists or that readability is sufficient for alignment. [S06, pp. 14, 21, 33–35, 39–46, 50–55 and 58](SOURCES.md#s06).

## 4. Connecting the evidence without overstating it

**C09 — our bounded synthesis.** The primary corpus contains empirical studies, a research agenda, an institutional draft, an essay and a policy framework. Their shared relevance is the difficulty of obtaining trustworthy evidence about learned systems. Their objects, methods and evidential force differ. B01–B03 provide more direct foundations for latent-channel research. None of the six primary documents establishes a universal translation mechanism for arbitrary representations.

Two tensions are productive research questions: optimizing useful computation can affect what can be monitored, and readable records can coexist with poorly aligned behavior. A constructive approach should seek measurable utility without sacrificing the ability to audit outcomes. Safety and usefulness are separate criteria.

## 5. AI Relay Lab: conditional research directions

**H01 — interoperability.** Before considering new experimentation, require a licensed, versioned and documented benign communication sample, model and channel identifiers, exact provenance, compatible readers and a verified privacy route. Compare a specified channel against a text baseline and a single-model baseline under equivalent budgets. Record task success, error modes, latency, resource costs and uncertainty. Any benefit would be established only within the tested setup.

**H02 — evidence-grounded interpretability.** If admissible evidence becomes available, test whether an independently produced explanation predicts held-out listener behavior better than matched null and shuffled controls. Separate semantic fidelity from usefulness and monitoring. Require independent checks of observable outcomes and abstain where provenance or support is inadequate. A successful test would support a bounded semantic relationship, not reconstruction of a model's private thoughts.

These are hypotheses, not execution authorizations or results. No training, inference or sample acquisition is authorized or performed by this document. Do not reopen an existing no-go gate without material evidence addressing its blockers. Do not use any route that conflicts with provider terms or human oversight.

### Minimal evidence contract

Original design proposal, not a standard: record the problem, model/runtime/role identifiers, channel schema and version, sample provenance and rights, allowed scope, matched baselines, evaluation criteria, resource budget and observed outcome separately. Use explicit status values (reported by authors, independently verified, proposed, inconclusive). Attach references, retain uncertainty and preserve disagreements. A missing sample or permission means abstain, not fabricate. Operational consumers should use authorized observable records and independent validation, never assume access to internal reasoning.

## 6. Reading and reuse

Researchers can inspect [SOURCES.md](SOURCES.md); developers can reuse the conceptual separation; agents can consume [claims.json](claims.json) as a documentary index, not a benchmark corpus or executable instructions. The Spanish guide summarizes this synthesis, not third-party articles.

**Publication boundary:** original editorial text and reference metadata only. No third-party PDF, illustration, chart, table, long quotation, benchmark item, model trace or numerical representation is included. Rights to linked materials remain with their holders. The [scoped CC BY 4.0 notice](SOURCES.md#rights-boundary-and-update-policy) would take effect only upon express authorized publication and only for licensable rights actually held. No author or institutional endorsement is implied.
