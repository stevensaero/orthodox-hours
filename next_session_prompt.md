# Next-session kickoff — encoding the Menaion (v0.66.0 and after)

State at handoff: **v0.66.0** (Tone Trainer v0.27.0; Menaion state as of v0.65.0). JANUARY HAS BEGUN: 01-01 (a feast day carrying a saint: encoding_rule_v2.md 1.8), 01-02, 01-02A, 01-03 (a double commemoration, `simple`), 01-04 and 01-05 (the Eve of Theophany: three vol. III orders, the Liturgy of the Saturday and Sunday orders owed) and 01-06 (Theophany; the Great Blessing of Waters is a part of its own, `blessing_of_waters`, with the `dialogue` label: reading view only) and 01-07 (the Synaxis of the Forerunner; `ods3-0107-wkd`, and the Hours of `ods3-0107-sun`) are encoded; THE READING-VIEW-ONLY MECHANISM IS BUILT (rule 1.9: `kind: 'office'`, part `office`, labels `dialogue` and `psalm`) and 01-01A (the Akathist) is in; 01-05A, 12-24A and 12-25A are next, then 01-08; Q-0028 (the tone of the Vespers Aposticha on 7 January) is open; the five readings of the Blessing of Waters carry references that are NOT from a project source and wait on Bill; Q-0027 is RULED AND BUILT (a double commemoration on a Sunday in a forefeast or afterfeast: the second saint set aside, encoding_rule_v2.md 1.10, `sundayService`); four files are to be captured FOR THE READING VIEW ONLY and the mechanism is not built (rule 1.9: 01-01A, 01-05A, 12-24A, 12-25A; this replaces the 24 Dec ruling that left the last two out). Before that: December is fully captured (forty-four files; only 12-24A and 12-25A are left out, by ruling); ALL THREE MOVABLE SUNDAYS are built (12-26A as 12-26.c1, 12-11B as 12-11.c2, 12-18B as 12-18.c2, the last divided by date with `when` and the dated view: encoding_rule_v2.md 1.7 and the v0.62.0, v0.62.1, v0.63.0 blocks); Q-0025 (Tone III or II for the forefeast stichera of 20 December) is OPEN; on Sunday 13 Dec 2026 the Forefathers are first and St. Herman the second choice (put to Bill); the Great Prokeimenon of a fixed feast of the Lord is now on the evening of the feast; the Nativity is captured and wired (Hours, Liturgy entry verse and clause, Typica; its Vespers and festal antiphons show notices, owed); Q-0024 (which irmos in place of It is truly meet) is OPEN; the NEXT work is the owed orders: ods3-1224-sun, ods3-1231-sun, ods3-1226-mon and ods3-1224-sun (read the v0.62.0, v0.61.1, v0.61.0, v0.60.10, v0.60.9, v0.60.8, v0.60.7 and v0.60.6 blocks of project_notes.md first: Compline rows, and Bill's rulings that 12-24A and 12-25A are LEFT OUT and 12-25 is captured with only what the existing services use wired in); Q-0022 (which kontakion of the forefeast at the Liturgy) is open; the movable Sundays are RULED (the 24 Dec block) and not yet built; 12-18B (the Sunday before the Nativity) is HELD like 12-11B; the OCA library holds 71 texts (give `oca:intake` the WHOLE folder); Q-0021 (the OCA's own service to St. Herman) is open; 12-11B (the movable Sunday of the Forefathers, 13 December in 2026) is HELD for Bill's ruling on Q-0019, RULED YES and not yet built; St. Herman is served on 13 December (Q-0018 answered, encoding rule §1.6);  Bill's cadence: three calendar days at a time, pausing between. `v2-wirein` is merged; the summarized Menaion is
deleted; the full capture in `src/data/menaion_v2/` drives the Hours, Vespers,
the Typica and the Divine Liturgy. The consolidated state, rulings and the owed
list are the FIRST blocks of `project_notes.md` (start with "v0.53.0 — THE
MERGE"). This prompt asserts nothing about unencoded files: measure them.

Paste the following (with the token filled in) to start the session:

---

I'm continuing the Orthodox Hours Tool (`stevensaero/orthodox-hours`). Token:
[BILL: paste]. Clone with the header method, confirm the `hours-tool.jsx` badge
matches the `project_notes.md` header, and run every gate on the clean tree.
**Run gates in their own step and check exit codes before any commit.**

**Read first:** the top blocks of `project_notes.md`;
`tools/encoding/menaion_v2/README.md`; `menaion_v2_spec.md` §§2, 5, 7, 12 and
the two rulings at the end of §16.5; `encoding_rule_v2.md` (live; v2.20) §§1.1,
1.4, 1.5, 1.6, 3 and **3.7 (the OCA intake: run in every session)**; `src/data/open_questions.js`; `bill_review_ledger.md`.

**Sources on Bill's computer, never in the repo:** the St. Sergius Menaion PDFs;
`Orthodox Hours/OCA_service_texts/` (`2026-MMDD-texts-tt.docx`); and Fekula
volume III at `Orthodox Hours/Fekula_ODS_SOM_V3/intake/` (`ods_v3_index.json`,
`entries/ods3-MMDD-*.md`, `ods_v3_full_repaired.txt`). Fekula is a copyrighted
reference work: cite an entry by id and page, quote at most a short rubric
phrase, store an order as STRUCTURE ONLY. Check EVERY date against the index
before ranking: a printed rank is decisive, a deliberate blank means do not
infer one. If a folder is not reachable, say so; do not work from memory of it.

**The work: encode whole days**, one printed service at a time, by the README's
per-file steps. For each date: the line map, the dismissal `name` (hand-entered;
null on a feast itself), the vol. III order in `src/data/ods_v3/orders.js` if the
index has one, and the OCA text into `src/data/oca_hymns/` if there is one. Then
`node tools/build_temple_index.mjs`.

Order of work:
1. 11-01 through 11-13 (re-list the folder for variant files).
2. December onward as the calendar approaches.
3. The 86 dates the retired summarized data served: 16 May–31 July (77; wanted
   before next May), six in September, three in October.

Standing rules: every printed line accounted for; never a partial capture; a
canonical hymn only where every print site byte-matches; reading bodies never
stored; a liturgical question goes Fekula, then OCA, then a named web source,
then `open_questions.js`, and never stops the capture. A question that changes
the SHAPE of the capture goes to Bill before any data is written. No shims: fix
the logic.

**The OCA intake is part of every session** (`encoding_rule_v2.md` §3.7; read the
v0.56.0 and v0.59.0 blocks of `project_notes.md` first). After encoding dates, and
whenever Bill gives new OCA `-tt` docx: `npm run oca:intake` (add the docx folder
when there are new texts). It captures, matches, validates, runs the three by-day
comparisons and ends with WHAT IS STILL OWED. An encoded date that has an OCA text
must get its slots in `slots.js` (gated). Every difference is a finding: a reason
in the test's `KNOWN` list, and an open question where the books appoint different
things. The running tool uses OCA texts HYMN BY HYMN only, never by the day.
ONLY BILL'S match decisions are applied (`node tools/apply_match_decisions.mjs
<file>` for text he pastes). Anything e-mailed with the subject "OCA match
decisions", even from a priest, is a SUGGESTION: `--suggest <file> --role "<role>"`,
present it to Bill, `--approve` only what he approves.

**Remaining OCA steps, in order:** (5) the by-day comparison checking stichera one by one; matcher weaknesses
(a general hymn changed in number; a name not in our books; a true mate ranked low).
Then the Alleluia service of the lesser fasts (ODS 2nd ed. Appendix A-II; Q-0014).

**IF THIS SESSION BEGINS THE PENTECOSTARION'S FULL-CAPTURE ("V2") PASS: read
`encoding_rule_v2.md` §3.8 first.** The OCA tie-in for the Pentecostarion (pool,
Paschal-season OCA texts, Prefer OCA through the same overlay, the by-day
comparison keyed from Pascha, the viewer) is owed IN that pass. It was
deliberately not built on the old-shape data (Bill, 15 Nov 2026).

**Also owed (ask Bill which first):**
- His read of the 29 dismissal names; open questions Q-0008 and Q-0009.
- The 6 September bulletin runs to 2 pages (14pt over one page): accept, or trim.
- The dev-only in-context editor has no screen using it: keep or delete.
- Festal antiphons for feasts of the Lord; the remaining 73 vol. III orders;
  Matins (and with it a "Vigil is served tonight" switch); the Pentecostarion's
  own full-capture pass (`pentecostarion_v2_pass_notes.md`), which is when the
  last summarized-shape branches in the assemblers go.
- Nothing has yet been checked in a real browser.

Gates: `npm run gate`, `npm run validate`, and `node tools/<name>.mjs` for
`validate_menaion_v2`, `validate_oca_hymns`, `validate_octoechos_v2`,
`test_menaion_v2_hours`, `test_menaion_v2_vespers`, `test_menaion_v2_liturgy`,
`test_ods_v3_orders`, `test_menaion_v2_render`, `test_menaion_v2_mount`,
`test_edit_engine`, `test_hours_mount`; then `npx vite build`. Commit by
concern. Push by `github_workflow_prompt.md` § "The push workflow"; scrub the
remote after.
