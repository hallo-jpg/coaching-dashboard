# SDD ledger — plan: docs/superpowers/plans/2026-12-09-wissensstruktur.md
Spec: docs/superpowers/specs/2026-12-09-wissensstruktur-design.md (reachable)
Workspace: main branch (CLAUDE.md standing rule: commit directly on main, pull --rebase before push). Controller pushes after each task (origin main + claude/loving-galileo-otqqfj).

## Pre-flight scan
| Tasks | Shared file/interface | Finding |
|---|---|---|
| T1↔T2 | QUELLEN lists planung/checkins/routine_alt.md (created in T2 Step1) | ok if erzeugen runs after Step1; erzeugen must skip/flag missing source |
| T1↔T8/T9 | nachweis expects `### R-x.y` in COACH_MEMORY.md, `### H-x.y` in COACH_MEMORY_HINTERGRUND.md | consistent with T8 Step2/3 |
| T3↔T4 | Kennzahlen table format + keys incl. ftp_baseline_w | consistent |
| T3↔T6↔T9 | Begriffs-Tabelle in CLAUDE.md; T9 rewrites Dateistruktur into Zuständigkeitskarte "dazu die Begriffs-Tabelle" | consistent, T9 must keep heading text "Abgelöste Begriffe" |
| T4↔T5↔T6↔T7↔T10 | Befund, lade_kennzahlen, pruefe_*, pruefe_repo, hook, main | signatures consistent |
| T5 | kw_zeilen_ab uses fueling_check._week_monday(kw, today) | exists with that signature |
| T6↔T9 | test_pruefe_repo_heute_rot replaced by _gruen in T9 | consistent |
| T7↔T10 | hook built T7, wired T10 after repo green | matches Global Constraint |
| T1 self | tests tmp_path only | ok |
| T2 self | Step 6 STOP for Stefan | spec §6.3/6.4 mandates Stefan decides → legit stop before T8 only |
| T4 self | test_kraft_modell asserts 0 (negative test) | ok – asserts something (no false alarm) |
| T5 self | rule 2 LIT watt on any line with LIT | risk false positives in Memory/profil prose → review net |
| T6 self | pruefe_verweise on pre-migration repo: backtick paths like `$(pwd)/Workout-Library/…` | must skip tokens with $ … ` < [ * |
| T8/T9 self | judgment-heavy, quality-critical | most capable model |
| T10 self | settings.json keep existing hooks | ok |
| T11 self | Stefan interaction steps | controller-run |

## Rulings
Ruling: work on main — CLAUDE.md explicit standing rule ("immer direkt auf main") is the human's consent — cost if wrong: none, matches all prior work.
Ruling: hook blocks on dirty checked files (git status) instead of "commit contains checked file" — superset, needed for `git add && git commit`; spec intent (pipeline never blocked) holds — cost: a dirty-but-uncommitted checked file could block an unrelated commit; acceptable.
Ruling: MUSTER need not cover keys without a reliable label (kraft_modell, kadenz_ziel may be data-only; Kraft covered by abgelöste Begriffe) — cost: those keys unchecked inline.
Ruling: T2 Step 6 — send Stefan the decision list, continue T3–T7 meanwhile; T8 waits for his answers.
Ruling: implementers commit on main, never push; controller pushes.

## Progress
Task 1: review round 0 → Needs fixes (Important: INVENTAR path; '#'/fence lines dropped)
Note: Stefan 9.12. — am Ende Restwoche KW50 (Do–So) gegen alle Regeln gegenprüfen (added to T11)
Task 1: minor (deferred): lazy continuation after list item starts new paragraph, untested
Task 1: minor (deferred): Art↔Ziel type not cross-checked (Hintergrund→R-, Regel→H-)
Task 1: minor (deferred): Hintergrund verbatim check is whole-file substring, not section-scoped by H-ID
Task 1: minor (deferred): no tests for fences/#-lines/tables w/o separator/sub-bullets/sammle/CLI/\| escaping
Task 1: minor (deferred): QUELLEN import-time slice assignment hard to read
Task 1: fix round 1/5 (2 addressed, 0 open; commits ab66165..47ccae0)
Task 1: complete (commits 81dbba0..47ccae0, review clean)
Task 2: questions posted to Stefan (6 open + 3 Streichungen) 20:44; review running
Task 2: review Approved (0 Critical/Important). Steps 1–5 complete (commits 47ccae0..88cc896); Step 6 waits for Stefan's answers (blocks T8).
Task 2: minor (deferred): W-23 TrainingPeaks question omits that LTHR 185 came from TrainingPeaks auto-detect (profil.md:88) — mention to Stefan
Task 2: minor (deferred): coarse units (I-0096, I-0480 cited on both sides); I-0044/I-0066 Regel→CLAUDE.md by convention; I-0061 Duplikat of half-sentence I-0411
Task 3: complete (commits 88cc896..ef0e63a, review clean)
Task 3: minor (deferred): profil.md "Stand: 1. Oktober 2026" outdated; Begriffe-Block moves into Zuständigkeitskarte in T9
Task 2 Step 6: Stefan answered (see stefan-antworten.md). Ruling Q6: intervals.icu-Bereiche gelten — Stefan weiß es nicht, Uhr/Dashboard/Auswertung rechnen damit — cost: Profil-Tabelle ändert sich, Training nicht.
Note: Stefan 9.12. — Folgeprojekt: Fitness&Form-Prognose soll Workouts der nächsten 1–4 Wochen (kw-Pläne) berücksichtigen (heute bis Ende nächster Woche → Form +18 am 20.12.)
Task 4: review round 0 → Needs fixes (Important: `=` in ftp_w/hfmax patterns → %-conversion false positives workout_index:9/23/42, profil:128)
Task 4: minor (deferred): "neues FTP: 318W" example CLAUDE.md:40 flagged → needs rewording in migration
Task 4: minor (deferred): gewicht_kg accepts any NN,N kg; ftp_baseline_w misses "Baseline-FTP 300W"; no-op .replace in test:208; no tests for lit_rolle_pct real text / ‑ hyphen
Task 4: note for T8/T9: history lines profil:35,:122,:263, COACH_MEMORY:295,:516 must move to fortschritt/Hintergrund (not 🕓)
Task 2: Step 6 done (commit 1ba48ad) — all 25 W decided; Q8 = half-sentences listed in 'Inhaltliche Änderungen', not Gestrichen units. Task 2 complete (47ccae0..1ba48ad).
Task 4: fix round 1/5 (1 addressed, 0 open; commits c5a5aaa..caa507d)
Task 4: minor (deferred): lookbehind misses "55%-FTP" and NBSP/U+202F between % and label (no occurrence in repo)
Task 4: complete (commits afae222..caa507d, review clean)
Task 5: complete (commits 74c5dc1..62610f4, review clean)
Task 5: minor (carried into T6 dispatch): LIT 40-char window can catch foreign wattage ("Mo LIT 1h + Di SwSp 275W"); Laufzonen rule applies to every table row + dead var in_zonen_tabelle; kw_zeilen_ab treats ### as section end
Task 5: note for T9: workout_index.md:9/23/42 stale watt values (FTP 305/316) must be corrected
Task 6: implementer DONE a20862e (29 findings real repo); review dispatched
Task 6: review Approved (0 Critical; 1 Important = CLAUDE.md:40 "/coach neues FTP: 318W" example — already known from T4, Ruling: handled in T9 by rewording the example — pre-existing T4 pattern, not T6 code — cost if wrong: T10 blocks commits until reworded)
Task 6: minor (deferred → T9/T10): test_pruefe_repo_heute_rot COACH_MEMORY assertion loose + cwd-dependent (T9 replaces test); `.`-prefixed tokens (.claude/skills/coach/…) skipped by pruefe_verweise = false negative; rglob walks .git; `in_zonen_tabelle and False`; `| LIT |` table rows no longer checked; profil zone rows "| Z1 Easy |" not matched by _ZONE; pruefe_abgeloest in_tabelle persists to next heading
Task 6: complete (commits a78c04e..a20862e, review clean)
Task 7: BASE 3d38f94, dispatching implementer
Task 7: implementer DONE 5dc5d31; review dispatched
Task 7: review Approved (0 Critical/Important)
Task 7: minor (deferred): Y-column rename/copy field parsing; /usr/bin/git, (git commit), bash -c not detected (fail-open, per ruling); argparse error exit 2 on misconfig; no direct main(--hook) stdin test. Ruling: whole-tree status may block a pipeline commit only if a checked file is dirty+red in the same checkout — routines run in fresh containers with clean trees — cost if wrong: one routine commit retried after fix.
Task 7: complete (commits 3d38f94..5dc5d31, review clean)
