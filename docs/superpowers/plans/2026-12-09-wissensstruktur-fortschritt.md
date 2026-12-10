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
Task 8: BASE 8210881, dispatching implementer (opus)
Task 8: implementer DONE_WITH_CONCERNS e5294e4 (test_pruefe_repo_heute_rot red until T9; Kadenz wording R-2.2/2.3)
Task 8: pushed to session branch only; main push held until review (morning check-in reads COACH_MEMORY from main)
Task 8: review round 0 → Needs fixes (Critical: R-4.2 "nie bestätigen" softened; Important: Kadenz "Hauptaufgabe"/"verkrampft 165→160" vs W-22; R-1.4 "Daraus gesetzt … HFmax 205" vs answer 1)
Ruling: Kadenz — reword per Stefan's explicit answer 3 (W-22), no new question to Stefan — he said "gilt als erreicht, ohne große nachzudenken" — cost if wrong: one rule line reworded back
Task 8: minor (deferred): Hintergrund readability (fragments H:127/150/165/198/307/336/359/401, dangling colons H:343/364, H:276, "**Warum:**" label in H-3.2); H-1.6 superseded paragraph needs inline "Überholt 6.12.2026 –" prefix; "Ermüdung" dropped from drift list (W-22 wording); R-6.10 "seinen Wert" rewording; R-6.12(4) Tacx freeride vs R-6.9 tension (pre-existing); Anwenden blocks > 4 lines (~50.8k chars)
Task 8: fix round 1/5 (3 addressed, 0 open — R-4.2 nie, Kadenz W-22, R-1.4 HFmax; commits e5294e4..e2582dc)
Task 8: minor (deferred): R-2.2 Warum lost "~6 spm" figure (still in CLAUDE.md/Hintergrund)
Task 8: complete (commits 8210881..e2582dc, review clean) — test_pruefe_repo_heute_rot red until T9
Task 9: BASE 1de6b26, dispatching implementer (opus)
Task 9: implementer DONE d17853e (check 0, nachweis 0, 301 passed); concerns: files longer, TSS conversion own, test date-dependent, kw51 Kraft L So→O Mo 24h; review dispatched
Note: session-branch pushes paused (diverged by merge commit after rebase); sync once at end via temp-worktree merge
Task 9: review round 0 → Needs fixes (0 Critical; Important: ftp-test.md MyWhoosh/freeride ERG claim unverified; Zuständigkeitskarte Schwellenpace row incomplete + check blind to SKILL paces/R-2.3/R-3.5/retro/checks/profil zone rows; L/O ≥48h vs kw51/periodisierung So L → Mo O)
Ruling: Schwellenpace pattern gaps fixed in this round (extend consistency_check with tests), not deferred — Stefan's core requirement "Änderungen überall nachziehen", next pace change KW05/27 — cost if wrong: extra round
Ruling: CLAUDE.md KW51 "~440" vs periodisierung/kw51 460 = contradiction introduced by this task → fixed in this round
Ruling: L/O ≥48h vs So-L/Mo-O pattern → Stefan decides (asked at end, before KW51 planning); rule R-2.4 unchanged meanwhile — cost if wrong: KW51 Kraft days shift
Task 9: minor (deferred): "erzeugt" exemption skips all paths after the word on the line; checks.md:14 new Sa default; profil.md:132 stray '>' + stale "Aktueller Status (21. September 2026)" heading; workout_index 270W/90% custom names; 🕓 in Begriffe heading counts in T11 tally; test_pruefe_repo_gruen date.today() comment
Task 9: fix round 1 implementer DONE 38920f1 (310 passed; probe 6:15 → 49 findings); workout_index Lauf section recalculated from 6:03 → 6:28 (content change); generate.py HF bands differ from profil (Nicht anfassen → report to Stefan)
Task 9: fix round 1/5 (3 addressed, 0 open — MyWhoosh ERG ungeprüft, Schwellenpace Karte+Check, KW51 460; commits d17853e..38920f1)
Task 9: minor (deferred → final review / KW51 planning): workout_index.md:244-249 Qualitätsläufe library % rows (95–103 %, 110–120 %) predate the 97–105/105–119 zone bands; `Easy ~` label pattern flags wider easy ranges in future plans (intended per R-3.5)
Task 9: complete (commits 1de6b26..38920f1, review clean)
Task 10: implementer DONE_WITH_CONCERNS 8c06d67 (311 passed; probe commit c9bc31f created+removed, not on any branch, tree clean — verified by controller); review dispatched
Task 10: review Approved (0 Critical/Important)
Task 10: minor (deferred): broken python3 → hook fail-open with warning per Bash call; dirty checked file in same checkout can block data commit (routines run clean); test imports _repo from other test module; long docstring line
Task 10: complete (commits e8a4165..8c06d67, review clean)
Task 10: CI consistency.yml run on 38dc03d success. Task 11: Steps 2+3 dispatched (opus dry-run KW51); Steps 1+4 need Stefan (10-rule sample, routine-prompt OK)
Task 11: Steps 2+3 done (dry-run KW51: same 3 Kern, all rules traceable; 🕓 = 1 justified heading; reading 143.6k → 146.7k chars). Findings: P1 R-2.4 "Kraft nicht an Nachmittagslauf" narrowed to Kraft L (meaning change from migration — H-2.4 shows original case Kraft B); P2 workout_index strides block + "einmal öffnen Zeile 2" vs SKILL/R-6.12; periodisierung stale (→ Stefan Q4); P3 Lauf-ABC no guidance (→ KW51 planning); P5 R-7.10 "Mitte" of which range; P6 SKILL 3.3 kw[N] ambiguous; P7 R-1.5 gap note; P8 retro of unfinished week; side: icu Kraft L 13.12. has replaced calf raise (→ KW50 check)
Ruling: P1, P2 (workout_index only), P4, P5, P6, P7 fixed now by resuming T9 implementer + scoped re-review — P1 is a lost meaning; others cheap clarity — cost if wrong: one extra round
Task 11: dry-run fixes 5f32318 (312 passed); concern: kw51 So Longrun+Kraft L vs R-2.4 P1 → Stefan Q1
Task 11: dry-run fixes re-review → all 6 addressed, 0 Critical/Important. Plyo "eine Woche flach" verified verbatim in profil.md:232. Open for Stefan: HIT_EB middle 109 % (338W) vs KW50 340W/110 %; strides pause 62 % / 120 % example (minor)
Task 11: minor (deferred): "einzige Lauftag-Ausnahme"/"oder So" wording ambiguous in SKILL; R-6.13 bullet one long line; Tapering rule (profil) without R-ID; "entfällt" skip also hides existing IDs
KW50 check: icu Kraft L 13.12 fixed (166754900), Longrun 13.12 rebuilt HF-steered (166756401). TODO after agent: kw50.md So row note → 'nach HF (Schwelle nicht aussagekräftig)'; ROUTINE.md header line 'Umstellung erst mit Stefans Ok' → done 10.12.; verify next check-in run with new prompt
Stefan 10.12. decisions: implementer DONE 4eafcc8 (312 passed, check 0). Follow-up rulings:
Ruling: R-1.6 "Paces nur Orientierung, Steuerung über HF" too broad — Easy/Longrun/steady by HF, short quality intervals still by pace (told Stefan 10.12., no objection) — cost if wrong: one line
Ruling: R-2.4 "oder So" = Kraft L am So auch am Longrun-Tag (später am Tag) erlaubt — matches KW50/KW51 practice Stefan accepted + his "egal" — cost if wrong: Stefan corrects in KW51 planning
Ruling: workout names "Easy – Kadenz 170" in kw51/kw52/kw1 → "Easy" (Kadenz not Hauptgrund) — cost: none
Stefan 10.12. follow-up: 7eee82f (checks green). Next: review 73ba14f..7eee82f
T11 Step 1: Stichprobe 10 Regeln done (3 inhaltsgleich, 4 präziser, 3 bewusst geändert, 0 Verlust) → docs/superpowers/plans/2026-12-09-wissensstruktur-stichprobe.md. R-6.13 indoor-Festwert = Stefan Antwort 11 (intended). Removed lines verified in Hintergrund (H-6.8:362, H-2.4).
Review 10.12. (73ba14f..7eee82f): Spec ✅, Quality Changes needed — 3 Important (plyo vs Kraft L on Longrun-So; R-2.4 Longrun reading needs Coach-Ruling label + Warum; R-1.6 interval pace source ambiguous), 9 Minor.
Ruling: plyo on Longrun-So → plyo block goes before the Longrun (after Warmup, low volume, fresh legs), rest of Kraft L later in day — keeps "frische Beine" rule, keeps KW51 plan shape — cost if wrong: Stefan moves it in KW51 planning.
Ruling: fold cheap minors 4,5,6,7,8,9,11,12 into fix round 1 (same files, implementer already in context; final review would demand them) — cost: slightly bigger re-review.
Ruling: minor 10 (periodisierung Mo Easy 45–60 + Kraft O vs "nicht an Lauftag") parked as question for Stefan — periodisierung change needs his consent — cost: none until KW1+ planning.
Ruling: retro Kennzahl 4 pass mark ✅ ≥168 / 🟡 165–167 / ❌ <165 — Ziel ~170, Test-Untergrenze 165 — cost: one line.
Stefan 10.12.: fix round 1/5 commit 3acf659 (all 3 Important + minors 4-9,11,12 claimed; #10 parked)
Stefan 10.12.: fix round 1/5 (11 addressed, 0 open; commits 7eee82f..3acf659). Deferred minor: H-2.4:176 history wording 'dürfen 24 h' (history, ok). Review complete.
Stefan 10.12.: approved R-1.6 addition 'ab Test KW05: zügige Abschnitte Pace führend + HF-Deckel; Easy/Longrun-Grundteil dauerhaft HF' → include in final fix wave
Final review (f8c1121..39e47bb): With fixes — 2 Important (FTP-derived example watts not checked / map ✔ wrong; hook misses deletions + Hintergrund-only commits), minors.
Ruling: final fix wave includes Important 1+2, range/single rescan, workout_index run rows (R-1.6 bands, warmup = Easy band), gewicht_kg anchor, dot-paths, R-1.4 LTHR line, profil leftovers, dead code, kw50 Ausblick 440→460, CLAUDE.md 365→374, Stefan's approved R-1.6 ab-KW05 addition, parked #10 + kw52/kw1 stub conflicts as open points in COACH_MEMORY §8 — cost: bigger fix wave, one re-review.
Ruling: open stubs kw52 Fr "morgens" and kw1 Sa LIT 2h30+Kraft O NOT changed (plan changes need Stefan's ok) — recorded in §8 for KW planning — cost: none until planning.
Ruling: full "map test" (mutate each ✔ Kennzahl) deferred as follow-up recommendation; specific-line assertions in probe test instead — cost: some ✔ claims stay untested.
Final fix wave: 1d250c6 (317 passed). Ruling: hook stricter (any checked path incl. deletes) accepted — repo is kept green by CI/validate_plans, check-in commits unaffected — cost: a commit could be blocked by an unrelated finding, which then must be fixed anyway. Ruling: workout_index names with old watts stay ✋ (names of existing icu workouts).
Final fix wave: re-review all ADDRESSED (A1,A2,B1-B5,C1-C5), no new breakage. Ruling: R-1.4 'nie unter der LTHR 185' (floor moves with LTHR) accepted — the floor was LTHR-derived — cost: one word. Deferred: orphan-H finding reports line 1; workout_index Schwelle-20min row pace-led (note when used before KW05).
T11 Step 5: Akte entry done. Check-in run 11:10 UTC FAILED (usage limit), no check-in log yet today; next run 12:10 UTC.
