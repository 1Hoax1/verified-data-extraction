# CR-P6-004 — Integration Recovery

**Version:** 0.1 · **Status:** PROPOSED · **Prepared:** 2026-12-05

**Repository:** `1Hoax1/verified-data-extraction`  
**Release target:** Pilot Slice V1  
**Owner:** project owner, Main Managing Chat  
**Authority:** owner authorized preparation on 2026-12-05; no implementation, Git writes, PR, merge or release authorized by that instruction.

This is a new, self-contained proposed integration contract, not a reconstruction of the missing CR-P6-003 bytes. It is intentionally in technical English for direct Codex handoff. Approval of this exact document would supersede ONLY the unfinished integration procedure and obsolete integration identity/evidence availability prerequisites of CR-P6-003, subject to the staged gates below. Past owner decisions, original requirements, CR-P6-001/002, CR-P4-005, and P6 Gate B remain historical authority. No original decision is backdated or rewritten.

## 1. Decision requested and rationale

**Recommendation: APPROVE this bounded recovery, starting R0/R1 only.** The preserved P6 implementation is sufficient to avoid reimplementing Pilot. The old integration Git objects and original failed B3 raw evidence are unavailable in the searched sources. Recreating them by guessing commit metadata, copying logs, or inventing an original approval record is prohibited. A new governance authority G4R, integration candidate IR and fresh evidence must have their own identities. The old B3 failure remains recorded as a historical reported FAIL with raw evidence unavailable, not PASS or NOT_RUN. The new validation must prove the new candidate independently.

Current rule (CR-P6-003 and subsequent owner instructions): preserve exact G4/B0/B1/I, raw I failure, use approved bounded M6 correction, run B3 before B4. This cannot proceed on presently available objects. Proposed exception: admit a newly created lineage rooted in the preserved objects; retain all lost identifiers as historical references and retain the known failure without pretending to possess its raw files. This is the only requested relaxation of provenance. All execution and business acceptance requirements remain, with the replacement exact governance/probe/publication contract below.

Impact: no change to architecture, Pilot scope, operations, data contracts, approvals, deterministic QA, production code, fixtures, dependencies or business behavior. New work: governance synchronization, test-only successor auditor, independent validation, and durable storage. Effort estimate, not a commitment: 1–2 engineering days for reconstruction/review plus actual full regression and any required Mac run; dependent on artifact/access availability and owner gates. Risk of fresh legacy-test assertion changes and missing fixture/stress provenance remains blocking; no generic exemption. Rejecting this CR leaves integration BLOCKED until original objects and prerequisites are recovered; Gate B stays CLOSED/PASS.

## 2. Source register and confidence

Read-only inspected 2026-12-05: GitHub Git commits and full recursive tree inventories for M/T/D below (not truncated); Issue #8; published V2 scope audit/policy, P6 runner, P4 pin/verifier/companion policy, P6 acceptance T18–T20, checklist, DECISIONS tail; the earlier `P6_Integration_Governance_Plan_PROPOSED.md` (design context only, NOT an approved normative CR); original Mac tar.gz bytes; available account export searched for the missing original hashes (none matched). The published code is authoritative for existing tests, not the earlier design proposal. CR-P6-003 v0.1 original bytes remain unavailable; old G-P/N definitions are not claimed to have been recovered. The replacement requirements R-P01–09, R-N01–15 and exact paths in this CR are newly proposed, not historical quotations. Prior owner approvals and Codex failure/recovery reports are from the conversation. No runtime tests were run in this design review.

Canonical repository references:

- https://github.com/1Hoax1/verified-data-extraction/issues/8
- https://github.com/1Hoax1/verified-data-extraction/commit/0af4a1ff49ccf8fa59c39780d749e15cb5042fc3
- https://github.com/1Hoax1/verified-data-extraction/commit/245b1ccf5d4212d3f34973e526172f20a4928539
- https://github.com/1Hoax1/verified-data-extraction/commit/3cf51e965aa53e0e1a3f368ac663eca413eda8fe
- Published V2 audit/policy/runner and checklist at D, not a moving branch name. See `docs/p6/validation/runtime-20261107-cr-p6-002/P6_CR_P6_002_VALIDATION_REPORT.md` and `final-run/VALIDATION_SUMMARY.json` under that root.

### 2.1 Immutable surviving identities

| Symbol | Commit | Tree |
|---|---|---|
| M, frozen main | `0af4a1ff49ccf8fa59c39780d749e15cb5042fc3` | `4fc1ae50570cea302599270cb172700210466f25` |
| T, tested P6 | `245b1ccf5d4212d3f34973e526172f20a4928539` | `0db696f5e14284849f969310fadf4ee585713045` |
| D, evidence-only descendant | `3cf51e965aa53e0e1a3f368ac663eca413eda8fe` | `8f79ef6e8293f73955a16d2f8ea0767ca33523f5` |
| START | `b93e0ef4ed69343968ff7ae4188d586c0d1485a5` | `3e0c3192fd96ede5648788b0d8b501c1564ab075` |
| CORRECTION_START | `66c2b4f97e2b4dbe4e7a01696c89ae5fd0431981` | `e2f042e339883e0f117e5782f7d35b5bfb94a3a0` |
| PREDECESSOR | `deddc2799464076227173bd2e4890f552ffe64bf` | `afc4126ccddce4ca4615ac411b1dd6281a98a960` |

D has T as its sole parent. T has CORRECTION_START as its sole parent. M→T inventory: 456 added paths, zero deletions, exactly two modified existing paths `src/vde/app.py` and `src/vde/p5/qa.py`. T→D inventory: 434 additions, zero modifications/deletions, all in `docs/p6/validation/runtime-20261107-cr-p6-002/`. These facts were independently checked from full published Git trees. The implementation and evidence-only commit are different: no tests on D are inferred from T. Recheck all ancestry and exact inventories locally before implementation, not just counts.

Existing G3 approval `d941714bc1d152d0a2189aa954e623460b4e6d03`; old DECISIONS blob `be002c5b196b3a374c39fe511d2e1c68477723ab`, SHA256 `c76e162cca8e044dcc78d3f52a52b57fd230592b17249b6048f6f753618b6d18`, length 40572 bytes, mode 100644. Existing pin file SHA256 `95b7c92a417ec06a80f3d4e839e136e00100e4313d1bee021c94f5beda1f0df7`. Existing V2 audit blob `ca7db2c31560bc34abe7bb5d788fb797498ffe8c`, V2 policy blob `9a9d70a7c414e05ed135e5e66984e6f5ed990e03`, runner blob `d160f28a4fcc1e60640149dcbeeddbb37431daf3`, T18–T20 acceptance-file blob `07f78c06fb4b0d787075c6a6274fe5e7391e8985`, checklist blob `03dc40565b8ac2680e5ded93741482946457a46c`. P5 QA approved SHA256 `8caee87fce7a0c748e2333b8fe3b1b3333fee3548ee78111516a8eac541d8a52`. All surviving protected bytes must match D; additionally preserve original V2 authorities, exact approved app additions, P5 QA exception, retired audit provenance and manifest requirements.

### 2.2 Historical identities (unavailable, not replaced by aliases)

| State | Original commit | Original tree |
|---|---|---|
| G4 | `901f1e4aa3da07d20f18e996c551205ce94bfdda` | `5cb7fd21495fd1e537574f222d0579321297dd5c` |
| B0 | `3d487e51f54f653f71125b06e89a7e1d7509e2d7` | `1966340750fbcdfc42a752781c5244b7263f24a0` |
| B1 | `ffadc09d0df3444b52f2e567d43f8582cf7192f4` | `88b0dd259419e1c9f35e04d0833d0cee08edcb85` |
| Corrected staged B2 | staged on B1 | `208e8f052ff109cbac0b34bd5ab7689ed30a884d` |
| I | `25016e53548b39d4dd294849c00efd425aea0e5f` | `208e8f052ff109cbac0b34bd5ab7689ed30a884d` |

Recorded G4 DECISIONS blob `afd711302a0918da3f25a11246e8579cbc83ea56`, SHA256 `5b5e20fa49bf4780d64dc164b19f2e9faff616e88e67367556b10547ce6a4c2a`, length 43071, mode 100644. Historical approval accepted 2026-11-18; this approval does not approve any replacement G4R. The Codex read-only recovery report searched all local refs, both sides of 605 reflog entries, worktrees, 989 objects and workspace/temp files; no matching local objects. The GitHub reads found M/T/D, not G4/B1/I, original G4 blob or B2 tree. Absence means unavailable in searched sources, not proof of global destruction.

Old B3: Codex reported I frozen, P4 governance checks PASS, G-P04 V3 audit exit 1 / NameError from an undefined `base` used in source inventory, then STOP. Regression/mutation/candidate T19 admission NOT_RUN. On 2026-11-19 owner authorized only M6 restoration of START-based base and new I2; I2 was never created. This is a reported historical result; original traceback, failed candidate bundle and raw ZIP unavailable. Do not invent a traceback, regenerate matching filenames as originals, or call IR I/I2. If originals surface later, archive separately and verify hashes; do not silently change recovery authority.

Recorded original SHA256 inventory (historical, not recomputed now):

| Artifact | SHA256 | Availability |
|---|---|---|
| CR-P6-003 v0.1 | `e10218956a951eca67b8831a8e034a63c40a566ddf22fc81ccf6daeec414c7de` | unavailable |
| G4 bundle | `79cac486c17faa9eb27d115808991ac56de068041b729b0ad5c789d29168510e` | unavailable |
| G4 receipt | `c2e6d366dfdef04fc33a2a8a25ddd5de55f6fc42f580b77ec2d70597e9c77f6a` | unavailable |
| B0–B1 bundle | `ece6b745c88c68e712a0635422f50a4968d57aabc82710808141709e28b015fc` | unavailable |
| refreshed B2 patch | `41df0e28c6f9ef3c0d585ed647a978cfa06e21ab72485bb28252dfea60b9b4ad` | unavailable |
| refreshed B2 ZIP | `dbc52131df07fa06fb9ef0baf5df77c3510a6d10f026bc90668b9731e8deff9a` | unavailable |
| refreshed B2 independent review | `736fe16f0905321fb32beb7146132b8833c67b8b9f2cc47a5d81c7e1607527b5` | unavailable |
| failed I bundle | `ef453961284bfdde3bf68e002bd0b6140cb17512fe252434e510dfcef39e0ee4` | unavailable |
| failed B3 ZIP | `b9abf3d44417c061a94cf76bdd4a788efee598c7dfa74841a3e2127618160361` | unavailable |
| I2 preflight log | `b5b8b1c30540cf2a23dd13fa5f54e1a65375e533cb5894c0733a145c72057471` | reported available by Codex; request original, not independently inspected |
| historical Mac tar.gz | `af0f6d484e59a4a3a5ea493db87a5fcd0f81616e7c2196b190dc7e941a8f513b` | available; independently recomputed |

### 2.3 Historical acceptance that must not be changed

Issue #8, owner 2026-11-16: P6 Gate B CLOSED/PASS; implementation VALIDATED at T/tree only. Linux P6 19 PASS/1 actual FAIL (T19 Mac not run then); separate actual Mac T19 accepted later, not a single 20/20 run. Legacy P1–P4 205 PASS/7 historical scope FAIL, P5 75 PASS/1 historical scope FAIL on tested P6; original successor 30/30 rejected. Historical P1–P4 212/212 and P5 76/76 refer to their own earlier trees. Thirteen absent original P0 P-C fixture files and documented last-click/512 MiB/other limitations remain. No synthetic fixtures, no false PASS. Old failed reports and manifests are unchanged.

## 3. Closed change inventory

R1–R3 may modify exactly these existing D paths and add exactly R1N (regular Git files, mode 100644). No other additions, deletions, renames, chmod, submodules, symlinks, tracked temporary files or generated data. Actual old/new blob and SHA256 inventory is mandatory. At R3/IR all eight changes must be present. No changes in `src/`, `pecs/`, migrations, dependencies, original runner/acceptance tests or original evidence. No edit to `tests/p6/run_validation.py`. This replaces the old M1–M7/N1–N29 integration whitelist for the recovery only; no permission to reuse lost N2–N29 names or root. The following M numbers retain the corresponding purpose, not the lost exact bytes.

| ID | Exact path | Authorized change |
|---|---|---|
| M1 | `DECISIONS.md` | exact append §4.1 on separate G4R; never change previous bytes |
| M2 | `docs/p6/RELEASE_CHECKLIST.md` | exact append §4.2 to D bytes; preserve historical pending statements |
| M3 | `tests/p4/approved_governance_pin_v1.json` | four fields only: approval_commit, decisions_blob, decisions_sha256, decisions_size_bytes; canonical existing serialization |
| M4 | `tests/scope_policy.py` | only literal GOVERNANCE_PIN_SHA256 replacement with SHA256 of M3 |
| M5 | `tests/p4/scope_allowlist_v1.json` | only governance_pin.sha256 replacement with same M3 digest, preserving all other bytes |
| M6 | `tests/p6/scope_audit.py` | finite successor recovery audit V3R (§6); keep public interfaces, original protections/negative cases; START base binding restored/preserved |
| M7 | `tests/p6/scope_policy_v1.json` | exact matching V3R POLICY JSON; no independent relaxation |
| R1N | `docs/p6/decisions/CR-P6-004_OWNER_DECISION.md` | exact approved CR bytes and actual owner decision(s), constructed below |

R1N byte construction: UTF-8 no BOM, LF. Begin with the exact bytes of this CR as approved (including its original PROPOSED header; do not alter the CR to claim approval). Append one LF, then literal `## Owner authorization receipts` followed by LF. For each of the two actual owner messages (approval of this CR; acceptance of G4R receipt), append heading `### CR-P6-004 approval` or `### G4R receipt acceptance`, LF, the full actual verbatim message, LF. Each approval must identify the approved artifact SHA256 or exact G4R receipt SHA256; if absent, obtain explicit confirmation before implementation. R1N is hashed after construction; no self-hash inside it, no fabricated messages. External R1N provenance receipt includes the CR digest, approval messages/date references and R1N SHA256/length/blob/mode. M6/M7 pin that exact R1N digest and the external G4R receipt digest, with receipt stored outside candidate tree (see §5). Never embed own candidate SHA in candidate content.

Future R4/B4 publication is **NOT AUTHORIZED by approval to start recovery**. Proposed separate finite publication inventory (§9), no evidence root in IR. Approval of a subsequent B4 execution decision required. If a necessary file or semantics falls outside the closed inventory, STOP and obtain an amended CR before edit; do not add helpers to the repo. Review/test scripts and raw evidence may be created outside the repo in isolated disposable paths and archived permanently.

## 4. Exact append payloads to be approved with this document

Encoding: UTF-8 no BOM; append exactly one LF byte to the entire prior file, then the literal bytes between the indicated fenced block delimiters, with exactly one terminal LF after last line. Do not include fences, transform line endings, remove an existing terminal newline, or interpolate dates, SHAs or future statuses. These are NEW factual payloads, not the lost G4 text. Verify prefix equality, append bytes, SHA256, blob, size and mode.

### 4.1 M1, governance append to M:DECISIONS.md

```text
### P6 — Gate B closure and integration recovery (2026-12-05)

P6 Gate B: CLOSED / PASS by the owner on 2026-11-16 (Issue #8). P6 implementation: VALIDATED for tested commit `245b1ccf5d4212d3f34973e526172f20a4928539`, tree `0db696f5e14284849f969310fadf4ee585713045`. The owner separately accepted the actual Mac Docker T19 evidence; the Linux 19 PASS / 1 FAIL remains historical, not a combined 20/20 run. The accepted historical legacy scope FAIL and thirteen missing original P-C files remain documented limitations.

CR-P6-003 integration preparation was previously approved; the B3 candidate `25016e53548b39d4dd294849c00efd425aea0e5f` was reported to fail the G-P04 V3 audit with NameError. Original integration Git objects and failed B3 raw evidence are unavailable in searched sources. This history is retained; no missing original is reconstructed or represented as a new PASS.

CR-P6-004 authorizes bounded integration recovery from preserved main and P6 evidence-only descendant `3cf51e965aa53e0e1a3f368ac663eca413eda8fe`, only under its separate owner-authority receipts and staged gates. New governance and candidate identities require independent verification and fresh integration validation. All previously approved Pilot runtime, contracts, Approval semantics, QA, fixtures, dependencies and historical evidence are protected. Integration validation is pending. No Draft PR, merge into main, or Pilot release is authorized by this entry.
```

### 4.2 M2, checklist append to D:docs/p6/RELEASE_CHECKLIST.md

```text
## Governance reconciliation and CR-P6-004 recovery (2026-12-05)

The preceding checklist is retained as historical PENDING / NOT RUN documentation. The owner closed P6 Gate B as CLOSED / PASS on 2026-11-16 (Issue #8) and validated tested P6 commit `245b1ccf5d4212d3f34973e526172f20a4928539`, tree `0db696f5e14284849f969310fadf4ee585713045`. The original Linux T19 FAIL and later separately accepted Mac Docker T19 PASS are distinct observations. Neither historical reports nor manifests are rewritten.

CR-P6-003 B3 failed at G-P04 as reported; original local integration objects and raw failure evidence are unavailable in searched sources. CR-P6-004 defines a bounded recovery from the preserved evidence-only P6 descendant. Recovery candidate integration validation, independent acceptance, evidence publication, Draft PR, merge and Pilot release remain separate gates. See `decisions/CR-P6-004_OWNER_DECISION.md` for the actual approved recovery contract and owner authorizations. No runtime change or new PASS is claimed by this addendum.
```

## 5. Execution sequence, immutable gates and storage

No implementation begins until owner approves this exact CR and its SHA256. Then R0/R1 only are authorized. Dates in the text describe the actual historical decision/preparation, not future execution dates.

**R0 — Preflight and durable inputs.** Fetch M/T/D and ancestor objects by exact SHA into a new full, non-shallow clone. Verify current remote main==M and feature P6==D; if drift STOP without reset or force-push. Check real Git object types, full ancestry, no replacements/grafts/alternates that can substitute missing authority, clean worktree/index, no GIT_* override. Verify inventories §2, source hashes and original historical evidence roots. Obtain original Mac archive by recorded hash; confirm P-B v2 specimen/outer and nested provenance as prescribed by existing checklist, stress-workspace creation inputs and P0 fixtures. Do not invent missing material. Put exact approved CR, owner messages, Mac archive, recovery inventory and this record into durable storage (§10); read back and hash. If a required input is unavailable, STOP with actual status. A loss of old CR-P6-003 or old I is the only recorded unavailable-prerequisite exception in this CR; no other missing data implicitly waived.

**R1 — G4R governance-only.** On branch `governance/cr-p6-004-g4r` from M create a commit whose sole parent is M and sole change is M1 exact append. Recompute new G4R commit/tree, DECISIONS blob BR, SHA256 HR, length LR and mode 100644. The new identity need not equal old G4. Create external `G4R_RECEIPT.json` (UTF-8 LF, sorted keys/indent 2, one final LF) with exact fields `repository`, `cr_sha256`, `baseline_commit`, `baseline_tree`, `approval_commit`, `approval_tree`, `decisions_blob`, `decisions_sha256`, `decisions_size_bytes`, `git_mode`, `append_sha256`, `parent_commits`, `changed_paths`. Validate types, exact inventory, canonical serialization. No receipt in the commit and no commit's own SHA embedded in content. Store original receipt, full self-contained bundle and raw verification logs; push only the new named branch if it does not exist (no overwriting); fetch from fresh clone and compare. Record receipt SHA256 separately. STOP for independent review and **explicit owner acceptance of exact G4R/tree/BR/HR/LR/mode/receipt SHA256**. No repin before this decision.

**R2 — New integration and limited repin.** After G4R approval, create `integration/cr-p6-004-recovery` with a real merge commit B0R (first parent G4R, second parent D). No squash, cherry-pick or reconstructed ancestry; B0R tree must be exactly D plus M1 from G4R. Resolve no other merge conflicts; STOP if expected inventory cannot be obtained. Create B1R as child, changing only M3–M5, with exact BR/HR/LR/G4R and canonical pin. Run existing P4 verifier with no altered code beyond the one digest. Then stage M2, M6, M7, R1N, and run independent contract checks (full actual V3R audit on a clean provisional committed test tree if needed; retain any provisional failure and do not call provisional tree validated). Capture full diff/patch/inventory plus policy equality, base binding and compile/static sanity. Do not accept a subset check as full audit. Produce a complete proposed IR tree and bundle/patch for reviewer; STOP for independent diff and test-plan review and owner authorization of freezing IR/running B3. No new changes after review without re-review. Persist B0R/B1R and patch; push only fast-forward to the recovery branch and independently verify remote objects, never main.

**R3/B3 — Freeze and validate.** Create IR as a new immutable child of B1R with exactly the independently accepted tree. Store/push to `integration/cr-p6-004-candidate-01` (new ref, never force-push or amend); record commit/tree, branch, all path/mode/blob hashes, CR/G4R receipt, clean index/worktree. Test exact commit in detached clean checkout. First R-P01–R-P04; then full remaining R-P05–R-P09 including all regression and negatives (§7). Every attempt has distinct raw records and bundle; never overwrite. Any blocking check: STOP, record actual exit/outcome and remaining NOT_RUN; no spontaneous M6 or other edits after freeze. A later owner-approved correction requires new candidate ref `integration/cr-p6-004-candidate-02` (or next two-digit sequence, no overwrite) and repeat validation. IR is not I/I2 and does not inherit their checks. Only independent reviewer plus owner accepts B3, after permanent retrieval is verified.

**R4/B4 — Evidence publication.** Separate explicit authorization; evidence-only descendant E of accepted IR, §9, no new runtime, policy or code. R5 independent E review and then separately authorized Draft PR; merge and Pilot release are later independent decisions. This document does not approve them.

## 6. M6/M7 exact contract (V3R)

Format identifier `P6_SCOPE_POLICY_V3R_CR_P6_004`. Retain existing `audit(root, *, authority_root=None)` returning dictionary with `result` PASS and `negative_probes(root, directory)` returning rows compatible with unchanged T18. Keep runner-imported `BASELINE`, `START`, `CORRECTION_START`, `POLICY`, `P5_QA_SHA256` and existing runtime expectations. Do not alter T18/T19 or runner merely to produce green output. Use actual V2 code as starting source; no reconstruction of lost V3. V2 uses `base = frozen(str(authority), START)`; retain that definition, its pinned source, original source inventory set comparison and `protected_start_files` count. No inventory inferred from HEAD or current filesystem. Use `frozen(str(authority), BASELINE)`, pinned CORRECTION_START/PREDECESSOR, immutable T and D inventories, preserving original baseline relation, approved app exact hooks, fixed QA hash, old owner/retired provenance, regular file/mode and AST import/call restrictions. V2 protections remain for every unaffected path. M1–M7/R1N are finite exceptions, not a wildcard; check exact derivation/pins described below instead of comparing their updated bytes to obsolete bytes. Fail closed on missing/corrupt file, type, mode, unexpected path, wrong ancestry, receipt or hash. An exception/crash of the positive control is a FAIL, never a successful mutation rejection.

POLICY = all existing V2 fields unchanged except `format`; keep historical `evidence_root` and `amended_paths` for CR-P6-002, do not repurpose them. Add only these fields: `tested_p6_commit`, `tested_p6_tree`, `published_p6_commit`, `published_p6_tree`, `recovery_cr_sha256`, `recovery_owner_record`, `recovery_owner_sha256`, `g4r_commit`, `g4r_tree`, `g4r_decisions_blob`, `g4r_decisions_sha256`, `g4r_decisions_size_bytes`, `g4r_receipt_sha256`, `recovery_modified_paths`, `recovery_added_paths`, `recovery_publication_paths`, `recovery_historical_evidence_roots`. Values are exact §2/§3/§9 paths/identities and actual accepted receipts; arrays in the order listed by this CR. Historical roots ordered `docs/p6/validation/runtime-20261107/`, `docs/p6/validation/runtime-20261107-cr-p6-002/`. `recovery_modified_paths` lists M1–M7 in order, `recovery_added_paths` lists R1N only. JSON key set closed, types exact, duplicate keys rejected; JSON equals Python POLICY, no computed trust in new arbitrary bytes. Independent verifier compares both to this approved contract and receipt. No self-referential M6/M7 own digest stored in either file. Their bytes pinned in independent reviewed tree inventory, and authority comparison in scratch copies.

Required audit behavior:

1. Confirm real full authority Git history M→T→D, G4R sole parent M and exact M1-only delta, B0R actual parents G4R/D and exact D+M1, B1R exact M3–M5 delta, candidate ancestry and expected protected inventories. Identify integration stages by real parent chain and exact changed-path/content contracts (not branch labels); independently verify review-pinned B0R/B1R/IR identities. Candidate mode has exactly D paths + R1N, no recovery publication path. Compare complete mode/blob/raw inventory for all D paths outside M1–M7; reject missing/extra files, symlinks/mode changes; compare HEAD/index/worktree when authority==root, and independently compare scratch files against clean trusted authority for scratch mode. Check actual `src` filesystem inventory with START set + SOURCES (including untracked source; retain only original `__pycache__`/`.egg-info` exclusions). Source, tests, historical evidence are not inferred from current HEAD alone.
2. Verify M1 exact old prefix and literal approved append as in §4.1, G4R tree/blob/size/mode, accepted G4R external receipt digest and content; M2 analogous literal append to D. Verify M3 canonical four-field change against old G3 pin and G4R; M4 exactly old D bytes with single digest changed; M5 exactly old D bytes with single governance_pin digest changed. Existing P4 governance verifier must PASS; don't remove its negative safeguards. Verify R1N actual approvals/CR bytes by hash and construction; independent reviewer confirms owner statements against chat and external receipts. M6/M7 authority comparison and exact POLICY closure; preserve V2 retired-policy hash checks. External `G4R_RECEIPT.json` supplied by explicit environment variable `P6_RECOVERY_G4R_RECEIPT`, verified regular file, digest pinned, strict schema/fields, real G4R ancestry and receipt values; absent/altered receipt fails. No default discovery or trust of current repository files in place of receipt.
3. Preserve V2 evidence manifest checks on corrected runtime root and all old evidence bytes/modes compared to D. Compare historical failed root against D and its manifest, retain any existing discrepancies as historical, never rewrite; any new mismatch blocks. No arbitrary `runtime-*`, arbitrary documentation, or new root allowance. Reject staged/unstaged/untracked unauthorized files (including ignored files in protected source/evidence roots except existing documented build/cache exclusions); disallow Python optimized mode (`assert` disabled). Test copies use clean trusted audit module/process, not mutated verifier code as authority. No new dependency or runtime import.
4. Publication mode is separate: ordinary candidate audit accepts no §9 paths; a complete E-only mode after authorization accepts exactly the §9 finite set, as sole child of IR and with original IR files identical. Verify archive/receipt index hashes and full manifest. No partial subset or arbitrary future evidence. Implement E-mode as explicit mode inferred only from complete exact publication path set, verified immediate parent shape and evidence index identifying parent IR; independent B4 reviewer verifies owner authorization. An audit PASS is structural only and does not assert authorization or test completion. Candidate-mode negative cases must reject publication members individually and incomplete/forged publication. If implementing E-mode fully is impractical, STOP before freeze; do not silently admit evidence.

The detailed implementation must be reviewed in R2; this CR sets exact behavior, not a claim that the future code already exists. External reviewer uses its own commands and baseline inventories so a weakened auditor cannot approve itself.

## 7. Replacement positive and negative gates (new IDs, not claimed copies of lost CR)

All gates mandatory. Preserve raw command, cwd, UTC start/end, environment/version, exit, stdout/stderr, XML/JSON actual cases, observations, and independent oracle. Record both raw outcome and admission classification. Execute sequentially; if a blocking gate fails, STOP (retain outcomes already generated by a suite and mark unexecuted gates NOT_RUN). All checks on IR unless explicitly isolated from it. R-P numbering is new.

| ID | PASS criterion |
|---|---|
| R-P01 | Full Git history, exact M/T/D and anchors, M→T and T→D diffs, clean immutable IR, real B0R parents, exact stage inventories, no ref drift, Git object verification and fresh clone readback |
| R-P02 | G4R exact append/receipt and actual owner acceptance; exact M1–M5, R1N and M6/M7 policy comparison; P4 active verifier PASS |
| R-P03 | Protected full mode/blob/byte inventory vs D; original V2 source boundaries, QA and app exactness, original evidence and historical manifests; original P0 contract/schema/golden/fixture provenance |
| R-P04 | Full V3R audit clean committed IR exit 0, plus clean extracted scratch positive control exit 0, no NameError/traceback; START inventory check executed (not just compiled) |
| R-P05 | Actual frozen install and dependency inventory; existing P0 schema/golden checks and P1–P4 212 exact unique IDs, nested proofs, historical scope policy as §7.1 |
| R-P06 | Existing P5 76 exact unique IDs, actual QA/stress artifacts and historical T76 classification only as §7.1 |
| R-P07 | Existing P6 20 exact unique IDs; all actual P6 tests including T18/T19/T20 PASS, candidate T19 admission §8 before interpreting any supplied Mac JSON |
| R-P08 | All original 30 V2 negative labels plus 15 new R-N probes execute and reject for specified reasons; before/after clean audit PASS, no unexpected exceptions, source untouched |
| R-P09 | Independent reconciliation of full 308 IDs, actual exits/observations, no unauthorized delta, evidence hashes, full bundle restores in fresh clone, durable storage readback and reviewer report; no B4/PR/merge/release |

The 308 are 212+76+20 unique IDs, not a claim of 308 PASS. Original P0 validation/golden checks are additionally required; run the existing check entrypoints and fixture verifiers identified from published P1–P4 validation commands, unchanged. Record exact commands and fixture hash comparison in R2 review; if required original command, specimen or stress input cannot be established, STOP. The documented thirteen P-C omissions are retained as limitations only. Use frozen `uv sync --frozen --python 3.12.14 --extra test`, expected uv 0.12.19 and Python 3.12.14, installed package manifest and no lock changes. Preserve P-A 277-byte golden, exact P-B v2 lineage and P-D diagnostic semantics; use actual P6 stress workspace/measurements per existing test/checklist. No synthetic substitute for mandatory artifacts. Historical validators can write generated docs: execute in disposable checkouts of exact IR, preserve generated outputs separately, never allow writes to preserved evidence; confirm worktree/index before/after. If using the unchanged `p6.run_validation` runner, preserve its real exit/summary (`--stress-workspace`, `--out` outside repo, `--mac-smoke` verified external JSON only after §8); don't reinterpret a runner crash as success. If it completes with legacy classification BLOCKED, use independent admission only under the exact rule below. If unable to collect mandatory cases without editing runner, STOP. Existing tests may be run separately unchanged with the same recorder/inputs and identity; keep actual per-run record, not a synthetic combined JUnit.

### 7.1 Legacy scope conflicts, no broad waiver

Allowed candidates for classification `EXPECTED_HISTORICAL_SCOPE_CONFLICT` are exactly P2-T01, P2-T40, P3-T50, P3-T51, P4-T61, P4-T62, P4-T63 and P5-T76, only if actual failing assertion, nested JUnit/exit and cause match the existing published V2 `classify_legacy` and P5-T76 direct condition. P2-T01 actual test `test_T01_existing_order_ui` and explicit create-button assertion; P2-T40/P3-T51/P4-T62 unapproved application source/module/migration; P4-T61 unapproved full application paths; P3-T50 and P4-T63 proven nested cascades (54 and 148 IDs respectively and precise known child failure sets); P5-T76 `Protected file changed: src/vde/app.py`. Read exact predicates from immutable runner at D. A test passes normally if actual PASS. Record actual FAIL as FAIL; no edit, skip, xfail, test ID replacement, exit override or wildcard classification. No new failure ID or changed assertion (including newly surfaced governance/document conflicts) is implicitly accepted. If a new conflict differs solely due to the new governance change, STOP with precise evidence and ask for an owner decision/amendment rather than assuming harmlessness. Errors, skips, missing IDs, unexpected exit, failing required positive, no actual P6 PASS, missing mandatory artifacts, resource/behavioral FAIL block admission. This conservative rule deliberately avoids reproducing unavailable CR-P6-003 classification details by guesswork. It may require a separate narrow review if old tests fail earlier on the new governance bytes; that is a known integration risk, not an authorized bypass.

### 7.2 Original 30 negative probes (must all execute)

Preserve original `negative_probes` labels, mutation targets and V2 payload/semantics from published D, not only count: `P1_source`, `P2_source`, `P3_source`, `P4_source`, `P5_source`, `old_test`, `old_policy`, `old_audit`, `P0_schema`, `P0_fixture`, `dependency`, `lock`, `governance`, `active_pin`, `migration`, `extra_source`, `app_extra`, `authority_doc`, `historical_evidence`, `file_mode`, `unknown_file`, `owned_source`, `new_policy`, `retired_policy`, `qa_guard_relaxation`, `qa_other_function`, `qa_file_mode`, `correction_owner_record`, `old_failed_evidence`, `unapproved_evidence_root`. All actually rejected by the intended protected boundary. Clean control before each independent mutation group and after run; verify mutation changed intended bytes; use separate temporary authority clones for real Git/index mutations. For mutations of verifier or policy execute trusted unmodified reviewer/audit against the mutated copy. Generic NameError, missing fixture, broken base control, arbitrary exception or unrelated earlier FAIL is not successful rejection. Preserve reason/assertion and raw exit for every probe.

### 7.3 New recovery negatives (15; exact targets and rejection oracle)

| ID | Mutation | Required rejection |
|---|---|---|
| R-N01 | Change one byte within old DECISIONS prefix | old prefix/blob/hash differs |
| R-N02 | Change one byte in authorized append | exact payload/receipt differs |
| R-N03 | Change DECISIONS mode to 100755 | mode/type mismatch |
| R-N04 | Real index-only DECISIONS mutation while worktree original | index/HEAD mismatch |
| R-N05 | Unstaged DECISIONS mutation while index original | worktree bytes mismatch |
| R-N06 | Substitute old G3 pin or wrong G4R commit in pin | approved pin/ancestry mismatch |
| R-N07 | Change M3 value and recompute only one of M4/M5 pins | three-way digest/content contract mismatch |
| R-N08 | Substitute same DECISIONS bytes on forged governance parent or wrong merge parent | exact ancestry/parent chain mismatch |
| R-N09 | Remove external G4R receipt | mandatory receipt absent |
| R-N10 | Alter receipt field/hash (including same-content wrong owner commit) | pinned receipt/schema/actual authority mismatch |
| R-N11 | Alter R1N owner quotation or embedded approved CR | owner record digest/CR mismatch |
| R-N12 | Add or edit an unauthorized sibling doc; change M2 outside append in separate subcase | finite inventory / checklist prefix mismatch; both subcases reject |
| R-N13 | Change a protected old JUnit or manifest; separate subcase recompute manifest to conceal changed JUnit | immutable D bytes mismatch, both subcases reject |
| R-N14 | Add partial publication path or unexpected evidence-root file | candidate-mode closed inventory mismatch; both subcases reject |
| R-N15 | Forge complete publication index with wrong parent IR or add extra member to publication root | E-mode exact parent/inventory/hash mismatch; both subcases reject |

All 15 rows execute, including specified subcases (more than 15 individual invocations); report each separately. For R-N08 and R-N15 construct disposable real histories, not just mocked strings, use trusted baseline/receipt. No mutations to original owner repo or published evidence. Positive R-P04 must pass first; any new exception indicates a blocking implementation defect until resolved.

## 8. Mac T19 historical evidence and fresh candidate admission

Available exact original `P6_MAC_T19_EVIDENCE.tar.gz`, SHA256 `af0f6d484e59a4a3a5ea493db87a5fcd0f81616e7c2196b190dc7e941a8f513b`, 110550 bytes. Independently inspected this design turn: 165 members; `evidence/HOST_MANIFEST.sha256` 129/129 verified; `evidence/MANIFEST.sha256` 124 match, two stale entries `logs/probe-final-manifest.log` and `session.log`; no missing entries. Original JUnit 1 case PASS (0 failures/errors/skips), `evidence/t19-results/exit-code.txt` and `evidence/FINAL_SCRIPT_EXIT_CODE.txt` both 0. `mac-evidence.json` identifies T/tree, Darwin host, Linux container, HTTP 200 twice, workspace persisted, explicit workflow complete. Actual recorded capture 2026-11-10; owner later separately accepted. Issue #8 records the separate acceptance. Prior Codex reported the two stale and three older receipt hashes matched prefixes of archived logs; this design review rechecked manifests/JUnit but not all prefix/receipt links.

Before candidate admission, independently verify entire raw archive, safe paths/types, unique manifest names and hashes, pinned T/tree, actual raw JUnit/exit, original Docker/host/installation/source provenance, original UI actions, two orders/four approvals, hashes before/after same workspace restart, downloads and QA linkage, original manifest discrepancy exact names/values/prefix proofs (including all three older receipt hashes). Preserve original bytes; record discrepancies and exact explanation, reject any new mismatch or provenance gap. No generated or edited Mac JSON and no raw historical archive modification.

This CR proposes explicit admission by equivalence, not a new Mac run claim: compare IR vs T for every `src/` file/mode, all dependencies/lock, configs/migrations, launch/manual files, fixture input and T19/acceptance/conftest/runner code, package and environment requirements. All must match T (D's evidence-only additions and the eight finite recovery changes have no runtime effect). Independently inspect that M3–M7/R1N and checklist do not affect build/install/runtime/T19 behavior. If equivalence and provenance both PASS, owner approval of this CR permits use of verified historical raw Mac JSON for unchanged T19's fresh Linux launch/restart on IR, with admission label `HISTORICAL_MAC_ADMITTED_BY_EXACT_EQUIVALENCE`. Run actual Linux T19 on IR, retain its JUnit and candidate commit/tree, and link old Mac hash separately; do not claim new Mac execution on IR. If equivalence cannot be proven or platform evidence is insufficient, STOP pending actual fresh Mac Docker run on IR with full evidence (owner may authorize execution on their Mac); never assert a fresh Mac PASS from old JSON alone. If raw T19 or mandatory Linux smoke fails, block. Reviewer separately confirms admission and actual results before R-P07 PASS.

## 9. Future finite evidence-only publication (separate B4 authorization)

No new recovery evidence files at all inside IR except R1N. External raw evidence archive stays in durable private/local storage until review. In B4, the proposed exact public additions (all 100644, only these five, order for policy array):

1. `docs/p6/validation/integration-recovery-cr-p6-004/G4R_RECEIPT.json`
2. `docs/p6/validation/integration-recovery-cr-p6-004/VALIDATION_REPORT.md`
3. `docs/p6/validation/integration-recovery-cr-p6-004/EVIDENCE_INDEX.json`
4. `docs/p6/validation/integration-recovery-cr-p6-004/INDEPENDENT_REVIEW.md`
5. `docs/p6/validation/integration-recovery-cr-p6-004/MANIFEST.sha256`

G4R receipt original exact bytes; report records actual results incl old unavailable FAIL, exact IR identity and limitations; review actual independent findings. Index exact keys `format`, `tested_commit`, `tested_tree`, `cr_sha256`, `g4r_receipt_sha256`, `artifacts` (`format` = `CR_P6_004_EVIDENCE_INDEX_V1`; `artifacts` array unique entries exact fields `name`, `sha256`, `size_bytes`, `storage_reference`; contains all eight classes in §10 by actual file, with archive members listed in archive's separate manifest). References must be durable and retrievable by owner/reviewer, no credentials/sensitive data. Manifest sorted by repo-relative UTF-8 paths, SHA256 lowercase, two spaces, LF, exactly four entries other than manifest. E sole parent IR, only these five additions and no changes; parent IR source/metadata/test hashes match, root complete and mode/manifest/receipt/index verified, external actual raw bytes independently retrievable. Never place private Mac evidence with personal data in public repo. If publication artifacts contain sensitive data, STOP for safe handling (public summary distinct from unmodified private raw data). No placeholder files or unrelated evidence root. R4 report/E review may only claim evidence publication, not a new retested tree or release. Actual authorization after B3 independent review.

## 10. Mandatory permanent storage, release gate and handoff format

Temporary Codex workspace and ChatGPT attachment links are NOT permanent storage. The new process requires both immutable Git reachability and two independently retrievable copies of critical raw evidence. Each R1/R2/R3/B4 handoff contains full self-contained Git bundle (all prerequisite objects included; `git bundle verify` + restore into empty repo + compare commit/tree), exact recorded SHA256, remote branch/ref query from fresh clone, and external evidence archive with unique name/attempt, sorted SHA256 manifest covering every regular member except manifest itself, no duplicate paths/traversal/symlinks. Push only explicitly allowed new recovery refs; never force-push, delete, rewrite, tag release or push main. If available, owner applies branch rules preventing deletion/force-push; if unavailable, record limitation, preserve self-contained bundles. Branch-rule changes themselves are not authorized by this CR. No automatic PR creation or public raw data upload.

Eight required artifact classes, external filenames here are templates (actual attempt number recorded, no substitution of missing originals):

1. `CR-P6-004_APPROVED_SOURCE.md` (exact approved CR bytes, filename not a change to content), owner verbatim approvals and historical loss inventory.
2. `G4R_RECEIPT.json` and independent G4R verification/owner acceptance, raw command evidence.
3. Git bundles for G4R, B0R/B1R and each candidate; all full identities and staged/commit patch inventories.
4. `CR-P6-004_R2_REVIEW.md`, exact changed-file/tree inventory, accepted test input plan and reviewed policy.
5. `CR-P6-004_B3_IR_01_EVIDENCE.zip` (actual attempt number), complete positive/negative/nested/regression raw outputs, environment, commands, actual exit files, JUnit, observations, fixtures/inputs provenance, results/classifications, pre/post checks, manifests, candidate ID. Separate failed attempts, never overwrite.
6. Original Mac tar.gz plus standalone candidate T19 admission report/receipt and fresh Linux evidence; original archive unchanged, private storage.
7. Independent validation report including blockers/limitations and owner gate decision (actual, not invented); if blocked, explicit raw FAIL/NOT_RUN inventory.
8. `STORAGE_RECEIPT.json`: each critical file name, size, SHA256, two storage locations, who checked, UTC retrieval and actual checksum results; actual remote ref identities and bundle restoration results. Storage receipt does not hash itself in its own content; separately record receipt SHA256 in handoff.

Persist one copy on owner's computer (e.g. owner-controlled `verified-data-extraction/recovery/CR-P6-004/` directory, outside Git worktree), second copy in independently retrievable owner-controlled backup/cloud/private archive or separate physical medium. For Git also remote named branch as above. Owner must confirm download/readback from both locations and exact hashes before gate acceptance; agent may verify accessible remote objects and external files, but may not claim checking an owner's filesystem without evidence. If access/upload is unavailable, preserve available outputs and STOP before advancing; do not discard temporary session until owner has confirmed copies. Public repository contains only authorized non-sensitive code, decision, index/report files. Raw logs may contain private host paths or data; retain originals securely, publish only reviewed safe summaries. No secret values in new logs. Each handoff states what was executed, raw outcome, what remains NOT_RUN, actual changed files, next gate, and storage verification. No redundant reimplementation of Pilot.

## 11. Acceptance of CR, blockers and next action

Status now: P6 Gate B CLOSED/PASS; P6 VALIDATED on T only; CR-P6-003 historical APPROVED, integration route BLOCKED by missing artifacts and reported B3 FAIL; CR-P6-004 PROPOSED; IR not created, tests NOT_RUN. No independent review of future M6/M7 or raw lost B3 archive is possible now. No GitHub writes performed for this proposal. On approval, CR-P6-004 becomes APPROVED and replaces only the specified unfinished integration procedure. The old B0–B2 decisions remain historical, not current validation. The owner approves exact new content, finite scope, new positive/negative contracts, conservative legacy classification, Mac equivalence admission rule, staged gates and storage requirement. If approved, authorize R0/R1 only. G4R owner acceptance, R2 acceptance/B3 start, B4 publication, Draft PR, merge and Pilot release remain distinct. Any change beyond specified scope requires new owner authorization/CR. R1 should stop after its verified durable handoff.

**Suggested owner decision (not yet given):**

> Утверждаю CR-P6-004 Integration Recovery v0.1 в точной версии с указанным SHA-256, включая точные payload M1/M2, закрытый inventory, V3R, R-P01–R-P09, R-N01–R-N15, правила legacy/Mac admission и постоянного хранения. Разрешаю только R0/R1, включая создание и сохранение новой governance-ветки G4R без изменения main. Утраченные оригиналы CR-P6-003 и B3 не подменять; исторический FAIL сохранить как reported FAIL / raw unavailable. После R1 — STOP на независимую проверку и отдельное принятие G4R. R2, B3, B4, Draft PR, merge в main и Pilot release пока не разрешаю.

End of proposal.

## Owner authorization receipts
### CR-P6-004 approval
Утверждаю CR-P6-004 Integration Recovery v0.1, SHA-256 5318bd07373229d22cab699f59ed2074c00081c18717deb6e33def8ffe91aeed, в полном объёме. Разрешаю только R0/R1, включая создание и постоянное сохранение новой governance-ветки G4R. Утраченные оригиналы не подменять, исторический B3 FAIL сохранить. После R1 — STOP на независимую проверку и отдельное принятие G4R. R2, B3, B4, Draft PR, merge в main и Pilot release пока не разрешаю.
### G4R receipt acceptance
Подтверждаю постоянное хранение R1 на Mac и в приватном iCloud Drive, завершённую синхронизацию и доступность резервных копий. Принимаю R1_STORAGE_READBACK.json от 07.12.2026 как PASS и независимую техническую проверку R1 как PASS. Утверждаю G4R commit c96884c99e13518954a54aaf8986b8799d7db721, tree fe4844b68c41b5e7242c871a810bf62b633a98f0, blob a93274b7653d199e592b68e442cae39092fe1245, SHA-256 833dc873d362aaa0b0fb0144effe31a2b5fff0b73c90f1ded088595b1f990fa6, размер 42028, mode 100644 и receipt SHA-256 3c6dcc0a4427c916b6607315cc99ee5f8ac1f2158b75f8a7332a0e1821637cf2. Принимаю документированные неблокирующие ограничения R1. Закрываю R1 со статусом CLOSED / PASS. Разрешаю R2 строго в пределах CR-P6-004. После R2 — STOP на независимую проверку. Freeze IR, B3, B4, Draft PR, merge в main и Pilot release не разрешаю.
