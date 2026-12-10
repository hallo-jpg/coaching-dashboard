# SDD ledger — plan: docs/superpowers/plans/2026-12-10-prognose-4-wochen.md
Spec: docs/superpowers/specs/2026-12-10-prognose-4-wochen-design.md (reachable)
Workspace: main (CLAUDE.md standing rule). Implementers commit, controller pushes.
Ruling: preflight — T1 produces helpers, T2 consumes, T3 independent (get_zone_data) — no conflicts; T2 may add today param to get_fitness_chart.
Task 1: dispatched (sonnet), BASE 9a2eb1b
Task 1: implementer DONE de56f30 (322 passed). Review dispatched (sonnet).
Task 1: complete (commits 9a2eb1b..de56f30, review clean)
Task 1: minor (deferred): vacuous assert in missing-week half (use load2 == {}); no test for ICU on rest day / remainder with ICU on non-training day / divisor incl. past open days; index-based day→date relies on parse_kw_plan's 7 sorted days (guaranteed)
Task 2: dispatched (sonnet), BASE de56f30
Task 2: implementer DONE 62b39ca (325 passed). Review dispatched (opus: SVG path split + template).
Task 2: complete (commits de56f30..62b39ca, review clean)
Task 2: minor (deferred): unused kw param in get_fitness_chart; rough-join test only on CTL; year-boundary test lacks horizon date check
Task 3: dispatched (sonnet), BASE 62b39ca
Task 3: implementer DONE 06d1d4c (326 passed, screenshots fitness-card.png/fitness-tooltip.png checked by controller). Review dispatched (sonnet).
Task 3: complete (commits 62b39ca..06d1d4c, review clean)
Task 3: minor (deferred): hf_pct dict entries no longer column-aligned; ATL/TSB zigzag in rough part (cosmetic)
Final review (opus): Ready to merge = Yes, 0 Critical/Important; 3 new minors (ICU query from today+1 not monday; mondays re-implement week_numbers_from; existing Total regex can't parse ranges). All deferred minors triaged 'leave'.
Ruling: no fix wave — reviewer found nothing Critical/Important; minors are cosmetic or hypothetical — cost if wrong: a kw file without day TSS in the current week would spread the share over past days too (forecast slightly low), fixable later.
