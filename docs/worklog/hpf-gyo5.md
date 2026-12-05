# Learner-output lint follow-up for hpf-gyo5

## Red-first baseline

2026-12-05. On base `6705fa057affbf54dedd625b5b44c79f89e6a580`, the learner-output lint exited 1 in both modes across 28 shipped exam files. Default mode found two `L2-HEDGAT` uses. Strict mode found 74 fields, including those two uses, the five formula-style fields named in the bead, and 67 other style findings outside this review.

## Findings and decisions

| Question and field | Learner context | Verdict |
| --- | --- | --- |
| `host-2017-verb2-MEK-025`, `distractors[2].why_wrong` | Explains why the qualifier “i vissa avseenden” fails to convey the emphasis of “rent av”. | Attested pedagogical use. Allow the exact source sentence. |
| `host-2017-verb2-MEK-025`, `steps[2].text` | Classifies the alternatives by function and names “i vissa avseenden” as a qualifier. | Attested pedagogical use. Allow the exact source sentence. |
| `host-2013-kvant2-DTK-040`, `steps[3].text` | The same total cancels when comparing counts by cause of death. | Replace the four improvised variable names with the equivalent relationship between the two quotients. |
| `host-2015-kvant2-DTK-029`, `steps[11].text` | Divide the segment height by the total height in a stacked bar measured in kilotonnes. | Replace the two improvised variable names with Swedish descriptions of the heights. |
| `var-2015-kvant2-NOG-024`, `steps[1].text` | Divide the total area of 0,99 m² by the area of one tile. | Use Swedish for the total area and the defined symbol `A` for one tile's area. |
| `var-2024-kvant1-KVA-014`, `technique` | The nth term equals the first term plus `(n-1)·steg`. | Use “första termen” for the starting term. |
| `var-2026-kvant2-NOG-026`, `steps[1].text` | A 150 kr reduction divided by the original price gives the percentage after multiplying by 100 %. | Use “ordinarie pris” in the formula and prose. |

## Verification

- The new regression file failed seven checks on the baseline and passed the existing taxonomy and formula-style distinction check. The complete gates scripts suite passed on the implementation with 1,416 passed and seven expected failures.
- Default CLI lint passes against both shipped stores. Strict mode found 67 fields after the edit, down from 74. Each remaining finding is outside the seven reviewed uses.
- A comparison against the base revision verified one changed field per exam, byte-identical store mirrors, identical escaped math spans, and valid JSON in all five pairs.
- App `pnpm typecheck` and `pnpm lint` exited 0. Biome reported four informational findings in untouched files.
- The fixture generator reads the changed `var-2026-kvant2-NOG-026` question's prompt from the question bank. Its generated explanations come from `host-2025.json` and `p5-pilot.json`. This change therefore needs no fixture regeneration. An attempted generator run stalled with no output and was interrupted.
- The focused app run with `--maxWorkers=2 --pool=threads` passed all 47 tests in `explanationFences.test.ts`, `typoSweep.test.ts`, and `r2Fixtures.test.ts`.
- The standalone curated typo sweep dry run reported zero replacements and zero files changed.
- The full app run with `--maxWorkers=2 --pool=threads` finished with 6,391 tests passed and one failed across 217 files. The trap-index generator check in `src/lib/trapIndex.test.ts` could not spawn Node in this sandbox. A read-only comparison using the generator's framework-ID mapping and serialization rules found the committed trap index byte-identical across its 2,996 entries.

## Playbook proposal

2026-12-05, `astra-relay`. In the managed sandbox, app Vitest's default fork pool stalled after startup. Use the same Vitest command with `--pool=threads` for sandbox evidence and record the pool used. The fixture generator also stalled while invoking Biome with piped input. Check whether the edited source is actually copied into the fixture before invoking it, and perform required generation on the host if the sandbox stalls. The watched proposals directory was read-only for this worker.

## Handoff

The implementation is ready for coordinator verification. The linked worktree's Git metadata is outside the sandbox's writable roots, so the 13 files remain unstaged and uncommitted. Run the app suite on the host to verify the trap-index child process, then stage the changes for independent review.

## 2026-12-05 coordinator host verification

- Host: lint clean; full app suite 217/217 files, 6392/6392 (the trap-index check passes on the host).
- Parsed review of the 5 changed fields (both stores identical): improvised snake_case variables replaced with Swedish words, maths unchanged. host-2015 kvant2 DTK-029 also corrects "ruta_bredd" to "rutans höjd": a stacked-bar percentage is segment height over total bar height, so this fixes a wrong variable, not only its form. The two "hedgning" uses in host-2017 MEK-025 are kept as legitimate (taught term), allow-listed in the lint.
