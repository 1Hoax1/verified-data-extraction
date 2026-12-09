# CR-P6-004 and CR-P6-005 validation report

The project owner closed R3/B3 as **CLOSED / PASS** on 9 December 2026 for the exact IR commit `0f796a1ca149e062c80192c2a85e75cc09d444e5`, tree `2c096c8438844696df568d0d8d43221b225cf7ad`, and sole parent B1R `2c02465688bf7d530cf7dea028f58b6d44ac6bbf`. Attempt `IR-01-20261208T182134Z` supplied the validation evidence. This evidence-only publication records B3 results for IR. Runtime tests on the evidence commit are `NOT_RUN`. Independent review and owner acceptance of the publication remain separate gates. Merge and Pilot release require separate authorization.

| Authority | SHA-256 |
|---|---|
| CR-P6-004 Integration Recovery v0.1 | `5318bd07373229d22cab699f59ed2074c00081c18717deb6e33def8ffe91aeed` |
| CR-P6-005 P5-T76 Governance Conflict Admission v0.1 | `859f4b886dd37c506a5c5a7f3195c5c2f7b49c8efc889a94a527dbe5cac3c5b3` |
| Original G4R receipt | `3c6dcc0a4427c916b6607315cc99ee5f8ac1f2158b75f8a7332a0e1821637cf2` |
| Original B3 evidence archive | `a23c915c0d598d1c06b4d59ca98a76c374d8a48befeb9b139243a476dcb43ad8` |

## B3 execution on IR

The full accepted R2 tree matched the 2,349 tracked IR paths. P4 governance verification and V3R candidate-mode controls passed in the committed checkout and the extracted scratch tree. The audit checked 1,461 START paths, 2,341 protected published P6 paths, and both historical manifests with 439 and 433 entries. The frozen install exited 0 with uv 0.12.19, Python 3.12.14 and 45 packages. The P0 checks covered 20 schemas, 121 positive validations, 24 negative specimens inspected and 116 of 129 expected original files. The P-A golden remained 277 bytes. The original P3 and P4 fixture entrypoints passed. Thirteen original P-C files remain unavailable under the documented limitation.

| Original suite | Unique IDs | Raw PASS | Raw FAIL | Pytest exit |
|---|---:|---:|---:|---:|
| P1–P4 | 212 | 205 | 7 | 1 |
| P5 | 76 | 75 | 1 | 1 |
| P6 | 20 | 20 | 0 | 0 |
| Total | 308 | 300 | 8 | |

All 308 IDs ran with zero errors or skips. The existing recorder ran each suite separately. The combined P6 runner is `NOT_RUN`. The unchanged legacy classifier accepted the following seven raw failures under CR-P6-004 §7.1. Both nested proofs passed their admission conditions. Nested P2 had 54 IDs, 52 raw PASS and 2 raw FAIL. Nested P0–P3 had 148 IDs, 144 raw PASS and 4 raw FAIL. Both nested processes exited 1.

- `P2-T01`, `P2-T40`, `P3-T50`, `P3-T51`, `P4-T61`, `P4-T62`, `P4-T63`.

### P5-T76

The raw P5-T76 result remains **FAIL** with `AssertionError: Protected file changed: DECISIONS.md` at the original baseline comparison. The unchanged predicate classifies that assertion as `BLOCKING_BEHAVIORAL_REGRESSION`. CR-P6-005 authorizes a separate admission as `EXPECTED_HISTORICAL_SCOPE_CONFLICT`, subtype `CR_P6_005_GOVERNANCE_APPEND`. The original receipt retains `CONDITIONAL_ADMISSION_PENDING_REVIEW` as its historical disposition. The independent reviewer recommended the precise admission, and the owner subsequently accepted it at B3 closure. All 75 other P5 cases passed.

C005-01 and C005-02 verified the exact original assertion and proved that the first mismatch was the approved 1,456-byte governance append after an unchanged `.gitignore` entry. C005-03 recorded 17 separate mutations with the exact required rejections and successful controls. C005-04 recorded one duplicate-result injection, `STORAGE_ERROR`, eight equal logical table snapshots, and restored test patches. The separate adjudicator exercised 18 `TEST_ONLY` acceptance fixtures. The original suite records and separate adjudication are retained privately.

### Stress, scope and T19

The P5 stress run passed both 100,000×200 outputs, the expanded-text refusal, and the separate budget denial. P6-T17 checked a 40,500,998-byte result, HTTP 200 result and QA transfers, 419 RSS samples, and 119,996,416 bytes of incremental peak RSS. The tightened budget returned `P6_DOWNLOAD_RESOURCE_LIMIT`, and the URL created before the allocation fault returned HTTP 404. P6-T18 recorded all 30 original negative labels and all 15 recovery IDs across 27 recovery cases. All 57 mutations rejected at the intended boundaries and all five clean group controls passed. The 17 CR-P6-005 mutations were separate executions.

Fresh Linux T19 on IR recorded two HTTP 200 launches and retained the same workspace state after restart. The independent reviewer accepted the evidence supporting `HISTORICAL_MAC_ADMITTED_BY_EXACT_EQUIVALENCE`, and the owner confirmed that admission. The original Mac archive tested `245b1ccf5d4212d3f34973e526172f20a4928539` at tree `0db696f5e14284849f969310fadf4ee585713045`. Its SHA-256 is `af0f6d484e59a4a3a5ea493db87a5fcd0f81616e7c2196b190dc7e941a8f513b`. The original T19 JUnit had one PASS, with both recorded exits 0. The comparison covered all 183 required T19 paths, and all 39 archived input fixtures matched. The outer host manifest verified 129 of 129 entries. Two older inner-manifest rows and three older supporting-receipt rows matched exact prefixes of the final archived logs. Fresh Mac execution on IR is `NOT_RUN`.

## Historical records and closure

The previous CR-P6-003 B3 failure remains reported with its original raw evidence unavailable. Historical corrected P6 Linux validation remains 19 PASS and 1 FAIL, with Mac execution unavailable at the time of that run. The later historical Mac acceptance remains a separate record. The original B3 handoff was pending independent review and owner storage confirmation. The independent technical review, the two owner storage readbacks, and the verbatim owner decision followed. The owner accepted the documented limitations and then closed B3 for the exact IR.

The evidence index identifies the verified private archives by SHA-256 and uses archive-relative member paths. The private handoff supplies the durable storage mapping to the owner and authorized reviewer. The public files contain the scoped report, review summary, original governance receipt and integrity metadata.
