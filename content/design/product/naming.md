# Product Naming and Decision Record

## 1. Final Decision

The final application name is `Typologue`.

- Status: Accepted; explicitly confirmed by the product owner on 2026-12-06.
- Scope: Product documentation, application titles, navigation branding, wireframes, generated assets, and future implementation across all supported platforms.
- Canonical spelling: `Typologue`, with an initial capital and no spaces or hyphens.
- Design location: Keep the active naming specification and subsequent naming decisions under `design/`, alongside the rest of the product design.

This decision closes the previous `Typologue` / `Typereed` shortlist. Future work must use `Typologue` as the product name and consult this record when producing branded assets.

## 2. Product Identity and Naming Criteria

The initial naming exploration framed the product as immersive language learning through verbatim typing of authentic passages. Keystrokes turn faint ghost text into solid ink, supported by interlinear pronunciation, dictionary lookup, sentence translation, and offline speech. The naming direction connects typing with reading, language, and voice.

The name must remain consistent with the accepted calm, non-competitive learning experience. The source positions the product between long-form typing tools, isolated-vocabulary typing trainers, and contextual language readers: its intended combination is active passage typing with reading assistance and local-first operation. These are the source's positioning arguments, not a newly verified survey of competitors.

The name applies to the whole cross-platform product rather than a particular operating system, keyboard, or language. Local-first privacy remains a product requirement and appears in one proposed description; it does not need to be encoded in the name itself.

### 2.1 Positioning for Launch

Introduce Typologue as a reader for foreign-language literature and a way to learn a language through the books readers want to finish. A launch story can follow a reader through *I Am a Cat* in the original Japanese. Typing the passage gives them a reason to slow down, work out an unfamiliar expression, and return to the story. That experience gives the name's idea of dialogue with a text a concrete meaning. [Product vision](vision-and-prd.md#1-product-vision-and-core-principles) · Example work (`resources/language-packs/definitions/ja/corpus/README.md`)

## 3. Finalist Meanings and Tradeoffs

### 3.1 Typologue: Accepted

The source combines `Type` / `Typo-`, referring to keystroke typing and movable type, with `-logue`, suggesting discourse, passages, and dialogue as in `dialogue` and `prologue`. The resulting image is a finger-driven dialogue with foreign texts.

The source also notes the French noun `typologue`, corresponding to English `typologist`, and its association with linguistic typology. This adds a multilingual interpretation to the naming rationale. This linguistic observation is retained as part of the original exploration rather than a separately verified dictionary finding.

The design fit is the connection between the physical typing action and engagement with language and meaning. The name emphasizes the learner's dialogue with a passage; a description can make the concrete typing-to-read workflow explicit. Its status as the final name comes from the product owner's confirmation, while these meanings explain the design rationale preserved in the source.

### 3.2 Typereed: Historical Finalist

The source combines `Type` with `Reed`, a homophone of `Read`. It links the reed to both a scribe's ink pen filling faint ghost letters and an acoustic reed resonating through offline speech synthesis.

This candidate brings typing-to-read, tactile ink, and voice into one metaphor. Its tradeoff is the extra explanation needed to connect the reed imagery with the learning workflow. It was a finalist but is not the selected product name.

### 3.3 Decision Summary

| Candidate | Primary emphasis | Tradeoff | Status |
| --- | --- | --- | --- |
| `Typologue` | Typing as dialogue with foreign texts, with a linguistic association. | The metaphor benefits from a concrete product description. | Accepted final name. |
| `Typereed` | Typing to read, with reed-pen ink and acoustic voice imagery. | The layered reed metaphor needs explanation. | Historical finalist; not selected. |

The final name adopts the dialogue-with-text emphasis. The comparison above synthesizes the original metaphors; the source does not contain a scored ranking or a separate explicit rejection rationale for `Typereed`.

## 4. Other Candidates and Recorded Eliminations

### 4.1 Archived Runner-Ups

| Candidate | Rationale or observation recorded in the source | Status |
| --- | --- | --- |
| `Clavire` | Combines `Clavier` and French `Lire`. The source reported no consumer-software collision but noted `CLAVIRE` as an older academic cloud-computing acronym. | Archived runner-up. |
| `Lectype` | Combines `Lectio` and `Type`; the source reported no collision. | Archived runner-up. |
| `Calque`, `Interline`, `Cadence`, `Verbatim`, `Imprint`, `Typogloss`, `Syllakey`, `Inklire` | Listed as runner-ups without individual evaluations. | Archived runner-ups. |

No additional rejection rationale is recorded for these candidates. Their historical inclusion does not reopen the final naming decision.

### 4.2 Candidates Eliminated for Reported Name Collisions

| Candidate | Collision reported in the original notes | Status |
| --- | --- | --- |
| `Typeleaf` | A multilingual typing-speed trainer on the web, Android, and iOS. | Eliminated in the naming exploration. |
| `LingoType` | An offline iOS vocabulary-typing application for Korean and Vietnamese. | Eliminated in the naming exploration. |
| `Verbatype` | An iOS Russian-English code-switching dictation application. | Eliminated in the naming exploration. |
| `TypeWell` | An established classroom accessibility transcription system. | Eliminated in the naming exploration. |

The original notes also reported no competing consumer software or GitHub project for `Typologue`, and no matches across general web search, mobile app stores, and GitHub for `Typereed`. All availability and collision statements in this chapter are historical source claims, without dated search evidence or a fresh verification. They do not establish current availability, ownership, SEO performance, or trademark clearance.

## 5. Historical Description Options

The source proposed conference-style expansions: action phrases associated with `NeurIPS` / `CHI`, and system definitions associated with `ASPLOS` / `OSDI`. These remain wording explorations; choosing the name does not automatically approve a subtitle or tagline.

| Candidate | Style | Historical wording | Status |
| --- | --- | --- | --- |
| `Typologue` | Action phrase | Typologue: Typing into Dialogue with Foreign Passages for Immersive Language Learning | Proposed description; not an approved tagline. |
| `Typologue` | System definition | Typologue: A Local-First Language Learner that Turns Typing into a Dialogue with Foreign Texts | Proposed description; not an approved tagline. |
| `Typereed` | Action phrase | Typereed: Typing to Read Foreign Languages with the Tactile Ink and Vocal Resonance of a Reed | Historical alternative. |
| `Typereed` | System definition | Typereed: A Language-Learning Reader that Pairs Keystroke Typing with Reed-Like Ink and Voice | Historical alternative. |

## 6. Application and Delivery

Use `Typologue` consistently in active design headings and implementation-facing references. Retain alternative names only where documenting naming history. The accepted name does not change the product scope, platform plan, or interaction requirements defined in the PRD.

Phase 1 of the [implementation roadmap](roadmap.md) carries the naming decision into the responsive application shell. Future logo and icon work must follow the accepted visual guidance in [PRD section 3.0](vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions).

## 7. Sources and Decision Boundaries

- Accepted decision: The product owner's explicit confirmation of `Typologue` and instruction to consolidate naming design under `design/` on 2026-12-06.
- Historical provenance: The standalone notes titled `Naming Shortlist and Cross-Platform Architecture Notes` were consolidated into `design/` on 2026-12-06 and removed after coverage review. This chapter preserves the naming material; [PRD sections 1.1 and 1.2](vision-and-prd.md#11-historical-competitive-positioning) preserve the competitive comparisons and cross-platform rationale. See the [consolidation coverage](../architecture/tech-stack.md#61-consolidation-coverage) for the complete destination map.
- Supporting source: The previous two-candidate shortlist and description options in `design/README.md`, now replaced by a link to this chapter.
- Scope boundary: The original technical-stack proposals are consolidated in the [technical-stack specification](../architecture/tech-stack.md), including explicit status for historical alternatives and unresolved proposals.
- Unresolved: No final tagline, localized product name, pronunciation guide, domain choice, or trademark clearance is established by the available sources. These open items do not affect the accepted final name.
