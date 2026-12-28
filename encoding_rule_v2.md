# ENCODING RULE v2.20 — Orthodox Hours Tool
**Authority:** Fekula & Williams ODS 3rd ed. vol. III (2009, Menaion) · Fekula & Williams ODS 2nd ed. (2009, all other chapters) · St. Ignatius Orthodox Press Anthologion (2024) · HTM Horologion · OCA calendar (oca.org)
**Updated:** August 2026 · **Supersedes:** v2.19, v2.18, v2.17, v2.16, v2.15, v2.14, v2.13, v2.12, v2.11, v2.10, v2.9, v2.8, v2.7, v2.6, v2.5, v2.4, v2.3, v2.2, v2.1, v2.0, encoding_rule_complete_capture.md (and all prior)

**v2.20 changes (16 Nov 2026) — THE OCA'S DAY FOR A SAINT, AND THE NORTH AMERICAN SAINT FIRST (§1.6, new):**
- Ruled by Bill on Q-0018: where the OCA keeps a saint on another day than the St.
  Sergius Menaion prints him under, his service is BUILT INTO the OCA's day and carries
  `printed_under`. A North American saint the OCA keeps is the first service of his
  day; every other service of that day is a secondary selection. First case: St.
  Herman of Alaska, printed 12 December (12-12C), served 13 December.

**v2.19 changes (15 Nov 2026) — THE OCA INTAKE IS PART OF EVERY ENCODING SESSION (§3.7, §3.8, new):**
- `npm run oca:intake` (with the docx folder when new OCA texts have arrived) is run
  in every session that captures an OCA text OR encodes a date. §3.7 is the checklist.
- An encoded date that has an OCA text must have its slots: gated.
- §3.8: what the Pentecostarion's full-capture pass owes the OCA layer. READ IT
  BEFORE STARTING THAT PASS.

**v2.18 changes (15 Nov 2026) — OCA TEXTS ARE USED HYMN BY HYMN, NEVER BY THE DAY:**
- The running tool takes NOTHING from an OCA document by its date. "Prefer OCA
  texts" shows the matched OCA text of a hymn the tool's own logic has chosen
  (match register, with the tone guard), and nothing else.
- `slots.js` and `by_date.js` are BACKEND ONLY: what the OCA appointed on a date
  in its year, for the tests that compare the tool's render with the OCA text.
  Nothing else under `src/` may import them (gated).
- Where the OCA appoints a different hymn or reading, that is a FINDING for a
  ruling. If OCA practice is to win, it goes into the tool's logic as a rule
  that holds in any year; it is never restored as a by-date override.

**v2.17 changes (15 Nov 2026) — OCA TEXTS: THE LIBRARY AND THE MATCH REGISTER:**
- An OCA document is captured whole and is the record for ITS date in ITS year.
  A hymn printed in more than one document is stored once (`library.js`); the
  extractor does this, never a hand.
- An OCA hymn's mate in the Menaion or Octoechos is recorded hymn to hymn in the
  match register. `by: 'auto'` is written only by `tools/match_oca_hymns.mjs`;
  a person's decision goes in `matches_human.js` with `by: 'human'`, its date
  and a note, and is never overwritten. A candidate in `matches_review.js` is
  not a match and is used nowhere.
- A mate supplies a TRANSLATION. It never decides what is sung, how many times,
  or in what order: that is the Menaion's page and Fekula's rule, as before.
- TONE (ruled 15 Nov 2026). An OCA text carries its own tone and pointing
  wherever it is shown. An Octoechos hymn in another tone is never its mate. A
  Menaion hymn in another tone is decided by a person: confirmed where it is the
  same hymn in the same use and the two books print different tones; rejected
  (`reject`) where it is the same words in another use.
- A MATCH MEANS THE SAME POINTS OF CONTENT (the same request, the same appeal),
  not shared names or a shared scriptural source.
- After encoding a date, run `node tools/match_oca_hymns.mjs`; `npm run
  validate` fails while the generated match files are stale.

**v2.16 changes (14 Nov 2026) — THE SUMMARIZED MENAION IS RETIRED (v0.53.0):**
- `src/data/menaion/` (the "V1" month files), its browser and its validator
  checks are deleted. The Menaion is `src/data/menaion_v2/`, full capture only,
  gated by `tools/validate_menaion_v2.mjs`. In the tool it is simply "the Menaion".
- Every section below that describes the summarized entry shape (§6 the skeleton,
  the stichera-count fields, `feast_e` / `feast_g`, `validate_entries.mjs` Checks
  C, G and H) now applies to **`src/data/pentecostarion.js` only**, until the
  Pentecostarion has its own full-capture pass. `validate_entries.mjs` keeps
  Checks A, B, D, E and F for it.
- A date is encoded by writing its line map in `tools/encoding/menaion_v2/` and
  rebuilding the month; the month files are generated and never hand-edited.

**v2.15 changes (14 Nov 2026) — ODS VOL. III ORDERS OVERRIDE THE GENERAL RULE (§1.4, new):**
- Ruled by Bill: where vol. III prints an order for a date, the tool follows it
  in place of the general rule. When a date with a vol. III entry is encoded,
  its order is entered in `src/data/ods_v3/orders.js` in the same session.

**v2.14 changes (14 Nov 2026) — OCA SERVICE TEXTS ARE CAPTURED WHOLE (§3.6, new):**
- The OCA `-tt` service texts become a separate layer, `src/data/oca_hymns/`,
  lifted whole from the docx by script. Never a partial capture.
- Two marks in those documents are not yet defined and are stored as printed:
  the `^` before a stressed syllable, and passages underlined end to end (Q-0007).

**v2.13 changes — ODS CHAPTER V IS OBSOLETE; RANK IS SOMETIMES PRINTED (§1, §1.1):**
- **A third Fekula volume exists and supersedes part of the second.** *The Order of
  Divine Services* 3rd ed., **vol. III: Services of the Menaion** (SJKP 2009, ISBN
  978-1-928920-41-0). Its preface states it "replaces entirely Chapter V of the
  preceding edition... which chapter should now be considered obsolete." **Do not
  cite ODS 2nd ed. ch. V for any Menaion decision.** The rest of the 2nd edition
  stands until vols. I and II appear. §1 table amended.
- **The waterfall is not always needed.** Vol. III prints an explicit rank rubric
  for **50 of its 77 entries** (`A doxology-rank service on Sunday:`). Where present
  it is decisive — do not run the §1.1 test. New step 0.
- **A missing rank rubric is a deliberate editorial signal, not a gap.** The other
  **27 entries print none**, and the preface says why: those services are "so
  different from 'normal' that such a reference might be more confusing than
  helpful." **Do not infer a rank for them** — not by stichera count, not by
  analogy to a similar date. Follow the entry's own outline, which is complete in
  itself. This is the §0 ABSENT vs NOT IN PDF distinction applied to rank.
- **Thirteen entries are keyed to a date window, not a date** — `8-14 October`
  means *the Sunday falling in that window*, not seven dates. New §1.2.
- **Two errata in vol. III recorded** (pp. 90, 92) — new §1.3.
- Vol. III covers **77 selected dates only**; it is not a complete Menaion, and
  March, April and May are absent entirely. Where it is silent the existing
  fallback chain is unchanged.

**v2.12 changes — THE PLACEHOLDER RULE WAS WRONG (§2.1):**
- There are **three** placeholder tokens, not one: `(name)` 445, `(names)` 31,
  `(Names)` 2. v2.11 corrected `(Name)` to `(name)` and, in doing so, scanned
  only for the singular — so the plural tokens stayed invisible.
- **"Plural and subject files carry no placeholder at all" is FALSE.** 21 of the
  26 files print one. Only `Apostles`, `Cross`, `Holy Fathers`,
  `St John Baptist`, `Theotokos` print none. `GENERAL_TAKES_NAME` in
  `schema_menaion_v2.js` is the authoritative list and was corrected with it.
- Step 3 of "How to apply it" now substitutes into whichever token the file
  prints, rather than into `(name)` for "the 15 singular files".
- The stale "read the source from Drive" line at the end of §2.1 now agrees
  with §2, which retired Drive in v2.11.

**v2.11 changes — SOURCE DELIVERY AND THE GENERAL MENAION (§2, §2.1, §6):**
Drive is retired as a source channel; source arrives as a mounted folder (§2),
and §1's authority table is repointed. §2.1 is corrected against the actual
folder listing: there is **no `Venerable.pdf`** (the files are `Monastic.pdf` /
`Monastics.pdf`), the placeholder is lowercase **`(name)`** (445 occurrences;
`(Name)` and `(N.)` zero), and these are **full Vigil services, 12-18pp**, not
proper-snippets. Adds: plural and subject files carry no placeholder at all, and
the lesson set is per-file. §6 is marked SUPERSEDED for Menaion V2, which
captures everything its source prints at every rank. Extraction rule added: use
`pdfplumber.dedupe_chars()`.

**v2.10 changes — PAROEMIA BOOK ABBREVIATIONS MUST BE UNAMBIGUOUS (§11, new #19):**
07-28B (Smolensk Icon) was found encoding Ezekiel's shut-eastern-gate paroemia
with the abbreviation `Ez`, which collides with Ezra in standard biblical-
abbreviation convention. The tool's scripture resolver has no chapter-aware
disambiguation — whichever book an abbreviation maps to is permanent and
silent, so a bare `Ez` alias would resolve correctly today (only Ezekiel
appears in this corpus) and silently mis-resolve the day a genuine Ezra
paroemia is ever encoded the same way. Corrected to `Ezek` (the form used
everywhere else in the corpus already) rather than teaching the resolver to
guess. New rule: never introduce a bare abbreviation that collides with
another book, even if only one of the two appears in the corpus today.

**v2.9 changes — POINTING CONSISTENCY CHECKED PER SPEC_MEL SUB-GROUP, NOT WHOLE ARRAY
(§3, `tools/validate_entries.mjs` Check E):** 07-08 (Kazan Icon) surfaced a genuine source
inconsistency the validator wasn't built for: a single 8-sticheron LIC set combining two
differently-sourced compositional groups (4 stichera under a labeled Spec. Mel., pointed
Tier-2 in the source; 3 more under an unlabeled "And these Stichera," plain Tier-1 prose
in the source — verified against the PDF twice, not an encoding gap). The old rule required
uniform marking across the *entire* array and would force either inventing markers that
aren't in the source or flattening real markers that are. Fixed: consistency is now checked
per `spec_mel` sub-group (items with no `spec_mel` form their own shared group). A
genuinely half-encoded single-source array (same `spec_mel`, or none, with some items
marked and others simply forgotten) still fails exactly as before — this only stops
penalizing the case where the source itself legitimately mixes tiers across sub-groups.

**v2.8 changes — MATINS CAPTURE SCOPE BOUNDARY (§6, new subsection):** the skeleton's
silence on full canon odes/sessional hymns/Praises stichera was being misread as
"not yet captured" rather than "out of scope," leading to unrequested full-Matins
capture on an ordinary Six-Stichera date (07-01 draft). Adds an explicit boundary:
full Matins capture is reserved for Great Feast rank and only on explicit per-date
request, never proactive, never at lower rank. 06-29 (Peter & Paul) is flagged as
the sole existing exception, not a template.

**v2.7 changes — SERVICE RANK DETERMINATION (§1.1, new):** adds an explicit ordered
test for rank, sourced from the St. Ignatius Orthodox Press Anthologion (2024)
"Festal Rankings" table, cross-referenced against Fekula ch.1/ch.2 and the OCA
calendar's Typikon-symbol classification. Resolves two standing ambiguities:
(1) Fekula ch.2 §2C and §2D both call for 6 stichera at Lord I Have Cried — the
actual disambiguator is whether the Great Doxology is explicitly appointed, not
count; (2) a Double commemoration (2 saints × 3 stichera) also shows "6 at LIC"
but is Simple rank, not Six-Stichera. See §1.1.

**v2.6 changes — CHECK F (register + provenance lint):** after the May 16–22 audit found
OCA-contemporary "You/Your" register bleeding into stored troparia/kontakia (05-19 troparion,
05-20 kontakion, 05-31 kontakion) and false "No PDF" / "No AT LITURGY" provenance comments.
Adds §11 #17 (register lint, Check F-1), #18 (provenance lint, Check F-2), and matching §12
checklist gates — enforced by `tools/validate_entries.mjs` "Check F".

**v2.5 changes — POINTING FIDELITY, NO-TROPARION FALLBACK, RESOLUTION ORDER (May 16–18 audit):**
§11 #14 (if the source points a text with `*`/`**`, store it pointed — never flatten to
prose; the most widespread defect), #15 (when the daily PDF prints no troparion, source it
from the St. Sergius General Menaion by saint type, pointed, in traditional register, and
record the file), #16 (resolution order daily-PDF proper > St. Sergius General Menaion >
OCA; OCA overrides only with a saint-*specific* proper, never a generic over a printed
proper; all texts conform to thou/thy) — with matching §12 checklist gates.

**v2.3 changes — ST. SERGIUS MARKER PROVENANCE (corrects v2.2):** Earlier guidance
said to convert St. Sergius `*` / `**` to `|` / `//` at encode time and never store
them. That is reversed. `*` / `**` are now RETAINED VERBATIM in the stored data as a
source-provenance signal — a reader browsing the Menaion sees the dialect and knows the
text came from St. Sergius (vs. RLE/OCA `|` / `//`) without checking another field.
They are normalized to `|` / `//` only at render and at Tone-Trainer handoff, via
`normalizeSergius`. Underlines still convert to `[brackets]` at encode time.

**Pointed hymnography (canonical):** Every pointed text field (stichera, troparia,
kontakia, sessional hymns, exapostilaria, the Praises, irmoi — any text the choir
points and sings) stores ONE marked string as the single source of truth, in the
source's marker dialect: `|` line end · `//` penultimate line · `[brackets]` director
emphasis (RLE/OCA), or `*` / `**` (St. Sergius). Applies across menaion /
pentecostarion / octoechos / triodion. See §3.

**v2.1 changes:** Kontakion field names unified across Menaion and Pentecostarion —
`kontakion_ode6` (3rd & 9th Hours) and `kontakion_ode3` (1st & 6th Hours) replace
the prior asymmetric `kontakion` / `kontakion_3rd_ode` (Menaion) naming.
`source_file` replaces `service_file` in Menaion entries. `hours_kontakion` retained
for single-kontakion Pentecostarion entries only.

---

## 0. THE GOVERNING PRINCIPLE

**Every encoded date has a complete record. No field is ever silently omitted.**

A missing field is ambiguous — it could mean "genuinely absent from the source,"
"not yet encoded," or "predates this field being defined." All three of those are
different states and must be distinguishable. This rule enforces that:

- **ABSENT** — the field does not exist for this date by rubrical design
  (e.g., `FEAST_E: ABSENT — §2A, no proper epistle`)
- **NOT IN PDF** — the field should exist but the source PDF does not contain it;
  flagged for future resolution (e.g., `PAROEMIA_1: NOT IN PDF — unusual for §2E, flagged`)
- **NOT YET ENCODED** — the data exists in the PDF but was not captured this session;
  reserved for matins-only fields when Matins assembler is not yet built

A blank field is never acceptable. Blank = encoding error.

---

## 1. SOURCE AUTHORITY (in order)

| Priority | Source | Role |
|---|---|---|
| 1 | **Fekula & Williams, ODS 3rd ed. vol. III — Services of the Menaion (2009)** | Authoritative for the 77 Menaion dates it covers. **Supersedes ODS 2nd ed. ch. V, which is obsolete.** Cite by printed page |
| 1b | **Fekula & Williams, ODS 2nd ed. (2009)** | All assembly decisions **outside ch. V** — general Sunday/weekday structure (ch. I–II), Triodion (ch. III), Pentecostarion (ch. IV), ch. VI, Appendices. Retires chapter by chapter as 3rd-ed. vols. I and II appear |
| 2 | **OCA calendar — oca.org** | Primary commemoration; OCA troparion/kontakion if differing |
| 3 | **St. Sergius Menaion PDF** — `Orthodox Hours/Menaion - St. Sergius/` | Full service texts for Menaion dates |
| 4 | **St. Sergius Pentecostarion PDF** — *(local project folder; Drive is retired: ask Bill to put the scans there)* | Full service texts for Pentecostarion dates |
| 5 | **General Menaion PDF** — `Orthodox Hours/General_Menaion/` | Fallback when no daily PDF exists (§2.1) |

**OCA primacy rule:** When OCA troparion, kontakion, or commemoration date differs from
St. Sergius, the OCA text and date govern. Record both versions, flag the divergence.

---

### 1.1 SERVICE RANK DETERMINATION (the waterfall test)

**Authority:** St. Ignatius Orthodox Press, *Anthologion* (2024), "Festal Rankings"
table — `Orthodox Hours/Feasts/festal-calendar-saint-ignatius-orthodox-press-2024.pdf`
(mounted folder; migrated off Drive August 2026. One page, image scan, no text
layer — read it as a render). Cross-referenced against Fekula ch.1 (Sunday) /
ch.2 (weekday) for what each rank's content entails, and the OCA calendar
(oca.org/liturgics/outlines/classes-of-feasts) for a corroborating Typikon-symbol
check.

**Governing principle:** rank is a property of the saint's own commemoration as
printed in the Menaion — not derived from stichera count alone, and not dependent
on what weekday the fixed date happens to fall on in a given year. Read the day's
PDF rubric and apply this test in strict order. Stop at the first match; each
rank below requires the negative of every rank above it.

**0. ODS vol. III PRINTS THE RANK — check this before running the test.**
For the 77 dates covered by ODS 3rd ed. vol. III, the rank is often stated
outright in a rubric immediately below the commemoration header
(`A doxology-rank service on Sunday:`, `A polyeleos-rank service on Monday
through Saturday:`). **50 of the 77 entries carry one. Where present it is
decisive — stop here and do not run steps 1–6.** Record the source of the rank,
not merely the rank.

This does **not** displace the Anthologion — it satisfies it. The Anthologion's
table opens: *"To assess the class of a day's Saint or Commemoration, it is
necessary to look up the service in the Menaion."* Vol. III **is** that
looked-up service, with the class already stated. Steps 1–6 exist to infer the
class from a service outline; where vol. III prints it, there is nothing left to
infer. Vol. III also names its ranks `doxology-rank`, `polyeleos-rank`,
`vigil-rank`, `six-stichera-rank` — the Anthologion's own tier names — so the two
corroborate each other.

Two forms count as stated. Most entries print the service rubric above. Two —
the `15–31 January` pair — instead state the rank in their own heading
(`Vigil-rank commemoration on a Sunday of the Lenten Triodion:`). Both are
decisive.

One form does **not** count: in the four *combined* entries, a line reading
`And a Polyeleos-rank Commemoration` names the **additional coinciding saint**,
not the service. It is not a rank rubric. Match the pattern anchored at the
start of the line.

**The 27 entries with no rank rubric are a deliberate editorial choice, not an
omission.** The preface: the class is given "with the exception of a few services
which are so different from 'normal' that such a reference might be more
confusing than helpful." These are the Nativity and Theophany cycles, the Lenten
Triodion Sunday cases, and the Ecumenical Council Sundays — the structurally
irregular services. **Do not run the waterfall on them and do not infer a rank
by any means.** Follow the entry's own printed outline, which is complete in
itself. Assigning a class to these services is the specific error the editor was
guarding against. Per §0 this is an **ABSENT** field, not a blank.

Where vol. III does not cover the date, or covers it without a rank rubric,
proceed as before:

1. **Great Feast (Class I/II)** — a closed, enumerated list, not a content test:
   Great Feasts of the Master (Nativity, Theophany, Palm Sunday, Ascension,
   Pentecost, Transfiguration) or of the Theotokos (her Nativity, Entrance into
   the Temple, Meeting of the Lord, Annunciation, Dormition). Check identity,
   not the PDF rubric.
2. **Vigil Rank (Class III)** — the Menaion PDF provides a Small Vespers for
   this saint. (Every Sunday is Vigil Rank independent of any Menaion saint —
   a property of the day, not the saint; see note below.)
3. **Polyeleos Rank (Class III)** — Matins explicitly appoints "the Polyeleos"
   (with Magnification), and there is no Small Vespers.
4. **Doxology Rank (Class IV)** — Matins explicitly appoints "the Great
   Doxology" (sung), and neither Polyeleos nor Small Vespers is appointed.
5. **Senary / Six-Stichera Rank (Class V)** — six stichera at Lord I Have Cried
   for a single saint, and none of the above apply.
6. **Simple Rank (Class VI)** — three stichera at LIC for one saint (or six,
   split 3+3, for a double commemoration of two saints), and none of the above
   apply.

**Open discrepancy — the Class numeral on the bottom tier.** The printed
Anthologion table gives **Senary Rank Class V** and **Simple Rank Class V** —
both Class V, verified against a render of the page. This file has carried
Simple Rank as **Class VI** since v2.7. The provenance of that VI is unresolved:
it may be a transcription slip, or it may come from the OCA calendar's own
six-tier scheme, which the cross-check below describes as "this same six-tier
classification." Not silently changed. **Nothing depends on it** — the tier
ordering and every indicator are unaffected, and no code keys on the numeral.
Note also that the Anthologion prints **seven rows**, splitting Great Feast of
the Master (Class I) from Great Feast of the Theotokos (Class II), which step 1
above collapses into "Class I/II".

**Key disambiguations:**
- "6 stichera at LIC" is never diagnostic by itself. It can mean Doxology rank
  (Fekula §2D also prints 6 at LIC — resolved by whether the Great Doxology is
  appointed), a non-vigil Polyeleos feast (§2E: "six or eight... as provided" —
  resolved by whether Polyeleos is appointed), or a Double commemoration of two
  saints at Simple rank (3+3 — resolved by checking one saint vs. two).
- Great Doxology sung-vs-read is the primary weekday Doxology signal (Fekula
  ch.2: read at §2C, sung at §2D+). **This does not transfer to Sunday** — the
  Doxology is sung every Sunday regardless of the saint's own rank (Fekula
  ch.1). On a Sunday date, rank the saint by Small Vespers / Polyeleos /
  stichera count in the Menaion PDF, not by whether the Doxology is sung that
  day.
- The stichera-count test only ever disambiguates the bottom two tiers
  (Simple vs. Senary), and even then requires knowing whether the day
  commemorates one saint or two.

**Cross-check:** the OCA calendar shows this same six-tier classification via
colored Typikon symbols. When available, use it to corroborate the PDF-derived
rank. If the two disagree, flag the divergence in the entry's `note` — do not
silently pick one.

---

### 1.2 DATE WINDOWS ARE SUNDAYS, NOT DATE SETS (ODS vol. III)

Thirteen vol. III entries are keyed to a **window of dates**, and every one of
them means *the Sunday falling within that window* — never the dates themselves:

`8–14 October` · `11–17 December` · `18–19 December` · `20–23 December` ·
`26–30 December` · `15–31 January` · `3–8 February` · `13–19 July`

Reading `8–14 October` as seven dates would emit the Fathers' service on six days
that are not the Sunday. Resolve by finding the Sunday in the window; if no
Sunday falls in it that year, the entry does not apply.

Four of these windows also appear in a **combined** form — the same Sunday when a
polyeleos- or vigil-rank saint coincides. The additional saint's rank is stated
in the entry heading and is a property of that saint, not of the service (see
§1.1 step 0).

---

### 1.3 KNOWN ERRATA — ODS vol. III

Two defects confirmed in the printed volume. Encode as printed and flag; do not
silently correct.

| Page | Defect | Verdict |
|---|---|---|
| 92 | Royal Hours of the Nativity, Sixth Hour: the Gospel is announced "according to Luke" but cited as Matt §3 [2:1-12]. The citation matches the traditional Sixth Hour pericope, so the **announcement** appears to be the error | Book error. The only announcement/citation mismatch in all 77 entries — the whole volume was scanned mechanically |
| 90 | Royal Hours of the Nativity, Third Hour psalms print as **62**, 86, 50. The set is normally 66/86/50 | Book error, not OCR. Confirmed against a 200 dpi render of the printed page — the glyph is unambiguously 62. Resolve against another Horologion before relying on it |

**Method note.** These are two different classes and only one needs the page
image. *Internal contradictions* — where the book states something twice and
disagrees with itself — are found mechanically at no cost. *Liturgical
anomalies* — internally consistent but wrong against outside knowledge — are not
mechanically detectable, and confirming one needs a render. Render when it turns
an ambiguous flag ("either the book is wrong or our OCR is") into an actionable
one ("the book prints 62"). That only arises once a value is already suspected,
so the trigger is suspicion, not coverage: vol. III carries 567 numeric values
across 154 of its 235 pages, and checking them all by eye is not the same task.

---

### 1.5 THE DISMISSAL NAME — hand-entered on every service (ruling 12)

Every line map carries `'name'` above `'title'`: how the dismissal names the
day's saints. It reads after "and of" and before ", whose memory we celebrate",
so: sentence case, beginning "the ..." or "our ...", no closing stop
("the holy Apostle and Evangelist Matthew"; "our father among the saints
Innocent, Bishop of Irkutsk"). Take it from the title line; where the OCA
publishes a text for the day, follow its title. Two saints in one service are
joined with "and". On a feast itself (of the Lord, of the Theotokos, of an icon)
it is `None`; so too on an apodosis whose page keeps no saint (12-31, the saint
transferred). The validator fails a service without it.

### 1.6 THE OCA'S DAY, AND THE NORTH AMERICAN SAINT FIRST (ruled by Bill, 16 Nov 2026)

"If OCA places Herman there that's our preference, favor the OCA North American
saint making all other services secondary selections." (Q-0018.)

1. **The day.** Where the OCA calendar keeps a saint on another day than the St.
   Sergius Menaion prints his service under, the service is served on the OCA's day.
   This is a rule of the data, true in every year, never a by-date substitution at
   run time: in `tools/encoding/menaion_v2/build_month.py` the file's module is
   listed under the OCA's day, and its line map carries
   `'printed_under': 'MM-DD'` (the day the book prints it under) and says so at the
   head of its `note`. The file keeps its own name (`source_file`), so the page is
   still found where the book has it. Cite the OCA page that gives the day.
2. **The default.** A North American saint whom the OCA keeps is the first service
   of his day (`oca_primary: True`, listed first); every other service of that day,
   the Menaion's own included, is `oca_primary: False` and offered as a choice.
3. **What it does not do.** It does not combine the services, and it does not move
   a hymn. A Sunday or a feast that falls on the day is governed by its own rules.
4. First case: St. Herman of Alaska, printed under 12 December (12-12C.pdf), served
   on 13 December; the martyrs of 12-13.pdf are the choice.

### 1.7 A MOVABLE SUNDAY PRINTED IN THE MENAION (Q-0019, ruled by Bill, 24 Dec 2026)

Some Menaion files are services of a SUNDAY THAT FALLS IN A SPAN OF DATES, printed among the
files of the first date of the span: 12-11B (the Forefathers, 11 to 17 December), 12-18B (the
Sunday before the Nativity, 18 to 24 December), 12-26A (the Sunday after the Nativity, 26 to
31 December). Built for 12-26A in v0.62.0, 12-11B in v0.62.1, 12-18B in v0.63.0.

- **Stored under the date the book prints it**, as one more service of that date (12-26A is
  `12-26.c1`), with `movable: { from, to, weekday }` ('MM-DD', inclusive; 0 = Sunday). No new
  file, no new loader.
- **No rank.** `rank: None`, `fekula_section: None`. ODS vol. III states no rank for these
  Sundays and none is inferred (1.1). The service is driven by its vol. III order, entered in
  `orders.js` as structure only, with `dates: [from, to]` where the book gives the order for a
  span (and another order for another span: enter each; `ods3OrderFor(path, dow, 'MM-DD')`).
- **Hidden on every other day, first on its Sunday.** `servicesOf(day, key)` gives the FIXED
  services of a date; `servicesOn(month, key, dow)` gives what is served (the movable Sunday
  first); `allServicesOf(day, key)` gives everything stored (the gates, the reading view). A
  movable service keeps the path it is stored at on the day it is served.
- **On a Sunday shared with a saint** the Sunday is first and the saint of the date is a
  choice: a stopgap until the combined orders of vol. III are built.
- A hymn the page prints as the SUNDAY'S OWN (12-26A, "Communion Verse I: Praise the Lord
  from the heavens") is captured and tagged `saint='resurrection'`; no plan counts it among
  the hymns of the service, since the Octoechos gives it.
- Troparia of the FEAST'S own canons that an order appoints at the Beatitudes are not printed
  on the Sunday's page: the order lists the odes by date (`feastOdes`) and they are read from
  the feast's page (`feastCanonBeatitudes`).
- The OCA text of such a Sunday is slotted under the date it was served in its year (12-27 in
  2026); the comparisons look up what is served on that day.
- **A movable Sunday THE PAGE DIVIDES BY DATE** (12-18B; approved by Bill, 25 Dec 2026) is
  still ONE captured service. Every line is captured. A hymn the page appoints for some dates
  only carries `when: [from, to]`, read off the page's own "Note: If this Sunday falls ..."
  rubric, which is itself stored; a repeat of some dates only is `repeat_when`; the kind the
  service has on some dates is `kind_when` on the entry (the forefeast from 20 December). A
  second Both now of other dates is stored under `<key>_alternate`. The resolvers never see
  dates: `datedService(c, 'MM-DD')` gives the service as it stands on one day (a hymn not of
  the day leaves a GAP in its list, so every other hymn keeps its index and its path), and
  `servicesOn` applies it. One vol. III order is entered for each span of dates.
- **What vol. III takes "from the service of the day on which the Sunday falls"** (the
  kontakion of the forefeast, the forefeast's Aposticha stichera for the Litiya, troparia of
  the canon of the forefeast) is read from the first fixed service of the date, which
  `servicesOn` puts beside the Sunday as `companion` (`companionFeast`; in an order,
  `feastOdesOfDay`). Nothing is taken from it that the Sunday's own page prints.

### 1.8 A FEAST DAY CARRYING A SAINT (ruled by Bill, 26 Dec 2026)

Where the Menaion prints ONE service of a feast of the Lord and a saint together (01-01: the
Circumcision and St. Basil the Great), the entry is `kind: 'feast'` with `feast_ref` and
`carries_saint: '<the saint, as the hymns are tagged>'`.

- Every hymn is tagged `saint='feast'` or the saint. Each printed site of a troparion or
  kontakion is stored in the list of its own service; no entry-level hymn.
- The resolvers read such a day BY ITS TAGS, like a day in a feast period (`feastWithSaint`
  in the adapter); only a feast that owns its whole page (`feastAlone`, 12-25) has every
  hymn taken as the feast's.
- Rank is by the 1.1 waterfall as for any service (01-01 prints a Little Vespers: Vigil, 2F).
  Its vol. III order drives the Hours and the Liturgy.
- At the vigil, Vespers gives the saint's troparion twice and the feast's once from the
  page's own Vespers (vol. III p. 114), not "O Theotokos and Virgin".
- Two prokeimena, Epistles, Alleluias and Gospels go in `prokeimena`, `epistles`,
  `alleluias`, `gospels`; a reading's locus says "for the feast" or "for the saint".

### 1.9 FILES CAPTURED FOR THE READING VIEW ONLY (ruled by Bill, 26 and 27 Dec 2026)

A file that is none of the tool's services (an Akathist: 01-01A; the Royal Hours: 01-05A,
12-24A; Great Compline shortened: 12-25A) is CAPTURED, every line, and shown in the Menaion
reading view; it is NOT wired into the Hours tool. This REPLACES the ruling of 24 Dec 2026
that left 12-24A and 12-25A out.

- **The entry** has `kind: 'office'`, `name: null`, `rank: null`, `fekula_section: null`, and
  stands on its printed date after the day's services.
- **Its text** is the one part `office`, in print order, divided at the file's own headings;
  each division is a list. Hymns, verses, prokeimena and lessons are stored as anywhere else
  (so a hymn can still be matched to an OCA text and pointed). A line a speaker says, and a
  prayer, has the label `dialogue` (1.11); a psalm printed in full has the label **`psalm`**.
  Neither is matched or pointed. In an Akathist each salutation ("Rejoice, ...") is a line of
  its own (label `refrain`).
- **The tool:** `servicesOf` and `servicesOn` never give an `office` entry, so the Hours tool,
  the bulletin and the OCA comparisons never see it; `allServicesOf` gives it to the gates and
  the reading view. The gates that resolve services skip it.
- **Built:** the mechanism and 01-01A (v0.65.0). **Owed:** 01-05A, 12-24A, 12-25A.

### 1.10 A DOUBLE COMMEMORATION ON A SUNDAY IN A FOREFEAST OR AFTERFEAST (Q-0027, ruled by Bill, 26 Dec 2026)

A day in a feast period that prints stichera for two saints at "Lord, I have cried" (01-03: the
Prophet Malachi and the Martyr Gordius) is a double commemoration; by 1.1 step 6 its rank word
is `simple`. Nothing is stored differently. When it falls on a Sunday:

- **The second saint is set aside** (ODS 2nd ed. ch. 1 section 1F1, p. 24). The first saint is
  the one whose stichera stand first. `sundayService(c)` in `adapter.js` is the Sunday view of
  the service: every hymn tagged with the second saint is left out of its list (a gap keeps the
  stored index of the others), and the view carries `set_aside: [names]`. `servicesOn` gives the
  view on a Sunday; on any other day the service is whole.
- **Where the page prints no stichera of the feast at "Lord, I have cried"**, the three "of the
  feast" are the stichera of the Vespers Aposticha, and the Litiya then takes the stichera of the
  Matins Aposticha (its Glory, Both now is the Matins Aposticha's, as before).
- No troparion is supplied where the only one printed was the second saint's: the feast's is sung.

This is a rule of the tool in every year. It was measured against the OCA text of Sunday 3
January 2027, which it now matches at Vespers and at the Liturgy; that text is not its source.

### 1.11 A RITE PRINTED IN A SERVICE FILE: THE GREAT BLESSING OF WATERS (ruled by Bill, 27 Dec 2026)

01-06.pdf prints the Great Blessing of Waters in full between the Vespers of the feast and Great
Compline. It is captured as A PART OF ITS OWN, `blessing_of_waters`, beside `great_vespers`,
`compline`, `matins` and `liturgy`:

- Its hymns, lessons, prokeimenon, Epistle, Alleluia and Gospel are stored as anywhere else.
- What follows the Gospel is ONE list, `rite`, in print order: rubrics (label `rubric`), the
  litany, the prayers, the troparion, the sticheron and Psalm 33.
- A line a named speaker says ("Priest:", "Deacon:", "Choir:", "People:"), and a prayer of the
  rite, carries the label **`dialogue`**. The speaker, where printed, is the node's inline
  `sourceLabel`. A `dialogue` node is stored as printed and is never matched or pointed.
- The part is for the reading view. No resolver reads it, and no service of the tool uses it.
- A lesson of the rite whose reference is neither printed nor given by ODS carries
  `citation_basis: 'identified'` and a note saying the reference is the encoder's and not from a
  project source. It stays on the worklist until Bill confirms it.

The same label serves the dialogue printed round the Gospel in the Vespers of the feast
(`great_vespers.gospel_dialogue`, `gospel_response`).

### 1.4 ODS vol. III ORDERS OVERRIDE THE GENERAL RULE (ruled by Bill, 14 Nov 2026)

Vol. III prints, for 77 entries, the whole order of the day's services. Where it
does, **that order is what the tool follows**; the general rules of the 2nd
edition (ch. 1, 2) serve every date vol. III does not cover. The orders are
baked in, not consulted by hand.

**When you encode a date, check `ods_v3_index.json` for an entry. If there is
one, enter its order in `src/data/ods_v3/orders.js` in the same session.**

1. **Structure only.** No text of the book goes in the repo. An order records
   who, how many and in what sequence, in the tool's own vocabulary (documented
   at the head of `orders.js`), with the entry id and the printed page of each
   service. Nothing is quoted.
2. **One order per printed Menaion service per kind of day.** `service` is the
   V2 path (`09-05.c1`); `day` is `sunday` or `weekday`. A vol. III entry for a
   service the St. Sergius Menaion does not hold is not entered; say so in a
   comment (25 Nov, St. Clement of Ochrid).
3. **Names bind to the page.** `saint:Zacharias` is the hymn the page tags for
   that saint; `feast` is the feast's hymn as this day's page prints it. If a
   name binds to nothing the gate fails: fix the capture's tags or the order,
   never the binding.
3a. **Three kinds of day, and a service the book replaces (ruled by Bill, 25 Dec
   2026).** `day` is `sunday`, `weekday` or `saturday`; give a `saturday` order
   only where the book prints Saturday apart (the Eve of the Nativity), otherwise
   Saturday follows `weekday`. Where the book appoints another service in the
   place of one the tool assembles, the order carries `notServed` (`hours`,
   `typica`, `liturgy`: `royal_hours` or `vesperal_liturgy`) and no part for it;
   the tool shows a notice and assembles nothing. `rank: null` where the book
   prints no rank.
4. **Run `node tools/test_ods_v3_orders.mjs`.** It applies each order through
   the tool's own code, checks the result IS the order, and reports each place
   where the order changes what the general rule gives. A change is not an
   error. A part of an order the code does not yet drive must be listed in the
   gate's OWED table or the gate fails.
5. **Driven so far:** the Hours; at the Liturgy the Beatitudes, the troparia and
   kontakia after the entrance, the prokeimenon, Alleluia and communion verse,
   and the Epistle and Gospel; at Vespers the Litiya where the order composes
   one. **Vespers is entered in full and checked** place by place against the
   tool's own resolvers; where they differ the gate fails, and either the
   general rule is corrected (if Fekula's chapters agree with vol. III) or the
   order is made to drive that place. **Not entered:** Little Compline and
   Matins, which the tool does not yet assemble.
6. A printed rank in vol. III is still decisive for rank (§1.1 step 0); the gate
   fails if the order's rank and the stored rank differ.

---

## 2. SOURCE DELIVERY — MOUNTED FOLDER (PDF + docx)

**Drive is retired as a source channel (menaion_v2_spec.md R-7, August 2026).**
Source documents now arrive as a MOUNTED LOCAL FOLDER. Nothing is written back
to the source, and no `.txt` records, project-notes snapshots, or versioned
filenames live there. Two source kinds:

- **PDF** — St. Sergius Menaion / Pentecostarion full service texts; HTM
  Horologion; General Menaion.
- **docx** — OCA Dept. of Liturgical Music director-edited / pointed verses
  (underline emphasis + `//` markers). These are the Tier-3 source for the §3
  marker dialect; more will be added over time as they become available.

| Source | Folder |
|---|---|
| Menaion PDFs | `Orthodox Hours/Menaion - St. Sergius/` |
| General Menaion PDFs | `Orthodox Hours/General_Menaion/` |
| Pentecostarion PDFs | *(still to migrate)* |
| Fekula chapter `.txt` | *(still to migrate)* |
| Director-pointed docx | (added as available) |

**Menaion coverage as delivered:** May 16-31, June, July, August — 140 files
including `A`/`B`/`E`/`F` variants for multi-commemoration days. **`08-23.pdf`
does not exist** (Apodosis of the Dormition): a confirmed permanent source gap,
not a pending delivery.

**EXTRACTION — use `pdfplumber`'s `dedupe_chars()`.** These PDFs draw display
glyphs twice for faux-bold, so a naive extract returns `AATT MMAATTIINNSS`.
`dedupe_chars()` takes 527 doubled lines across the 37 August files down to 3,
with every `*` and `**` intact. This is one extractor setting, not an artifact
class needing a normalizer.

### 2.1 The St. Sergius General Menaion (saint-type fallbacks) — READ THIS

`Orthodox Hours/General_Menaion/` holds the St. Sergius **General Menaion**.

**These are FULL VIGIL SERVICES, 12-18 pages each — Vespers through Liturgy.**
An earlier revision of this section described them as supplying "troparion,
kontakion, stichera"; they carry far more, and a fallback drawn from here can
fill a whole service.

**The 26 files, listed from the folder (August 2026). Do not work from memory —
this list was wrong in two places until it was checked:**

```
Angels · Apostle · Apostles · Cross · Fools · Heirarch · Heirarchs ·
Heiromartyrs · HieroConfessor · Hieromartyr · Holy Fathers · Martyr ·
Martyress · Martyresses · Martyrs · Monastic · MonasticMartyr ·
MonasticMartyrs · Monastics · Nun · NunMartyr · Nuns · Prophet ·
St John Baptist · Theotokos · Unmercenaries
```

**THERE IS NO `Venerable.pdf`.** This section previously named one. The files for
the venerable/monastic class are `Monastic.pdf` and `Monastics.pdf`. Note also
the source spellings `Heirarch` and `Heiromartyrs`.

**THERE ARE THREE PLACEHOLDER TOKENS, NOT ONE.** A case-sensitive scan of all
26 files, corrected 15 Aug 2026: **`(name)` 445 · `(names)` 31 · `(Names)` 2 ·
`(N.)` 0 · `(NAME)` 0**. The previous revision of this section gave the count as
"`(name)` 445 · `(Name)` 0 · `(N.)` 0" — right about the singular token and
wrong about everything else, because the scan searched only for the singular.
Under verbatim storage the exact token matters: a substitution keyed to `(name)`
matches nothing in a file that prints `(names)`.

**THE "PLURAL FILES CARRY NO PLACEHOLDER" RULE IS FALSE.** This section
previously asserted it. Measured per file, 21 of the 26 print a placeholder of
some form:

- `(names)` in `Heirarchs`, `Heiromartyrs`, `Martyresses`, `Martyrs`,
  `MonasticMartyrs`, `Monastics`, `Nuns`, `Unmercenaries`
- `(Names)`, capitalized, in `Heirarchs`
- `(name)` in the 15 singular files, and also in `Nuns` (2) and
  `Unmercenaries` (1)

**Only five files print none:** `Apostles`, `Cross`, `Holy Fathers`,
`St John Baptist`, `Theotokos`. Four of those are the subject files; `Apostles`
is a genuine plural that names nobody. So plurality does not predict this —
measure the file. The authoritative list is `GENERAL_TAKES_NAME` in
`schema_menaion_v2.js`.

**Not every file prints the same lessons.** The monastic files print three from
the Wisdom of Solomon; `Martyr.pdf`'s first lesson is from Isaiah. Read the
headings; do not assume the set.

**How to apply it (in strict order):**
1. **Exhaust the daily PDF first** (`MM-DD.pdf`). Only if a proper is genuinely absent
   there do you fall back. "I didn't see it at the position I expected" is NOT absence —
   see §5.x before concluding anything is missing.
2. **Pick the file by saint type** (Monastic, Hierarch, Martyr, Apostle, …) as given on
   the OCA calendar / the daily PDF heading.
3. **Substitute into whichever placeholder token the file actually prints** —
   `(name)`, `(names)` or `(Names)`; the token is stored verbatim in the table
   and replaced only in the daily copy. Applies to the 21 files in
   `GENERAL_TAKES_NAME`, not to the 5 that print none. Keep the `*`/`**`
   markers verbatim.
4. **Record the true source** in the field's `note`: e.g.
   `"Kontakion: General Menaion — Monastic.pdf, name-substituted (daily PDF prints none)."`
   Never label a General-Menaion or OCA text as coming from the daily `MM-DD.pdf`.
5. **Then, and only for the troparion/kontakion, check OCA** (oca.org/saints/troparia)
   for a saint-specific text per §1's precedence rule.

**Workflow:** read the source from the MOUNTED FOLDER (§2 — Drive is retired)
→ for the Menaion, write the day's line map in `tools/encoding/menaion_v2/` and
rebuild the month into `src/data/menaion_v2/`; for the Pentecostarion, encode
directly into `src/data/pentecostarion.js` → commit. Git history is the record. Nothing is ever written back to the source
folder.

---

## 3. POINTED HYMNOGRAPHY — TONE MARKERS (canonical for every text field)

Every text the choir points and sings — stichera, troparia, kontakia, sessional
hymns, exapostilaria, the Praises, irmoi — is stored as ONE marked string. That
marked string is the single source of truth. Nothing is stored twice; rendering
strips or transforms the markers per context.

### 3.1 The marker dialect (OCA)

| Marker | Meaning | Notes |
|---|---|---|
| `\|`  | ordinary line end | one melodic line / phrase ends here |
| `//` | penultimate line end | the second-to-last line; exactly one per sticheron |
| `[brackets]` | director emphasis | the accented syllable(s) a choir director marks |

Spacing: markers are space-padded — ` | ` and ` // ` — sitting between the text of
two lines. Real hyphens inside words are left intact (e.g. `Life-bearing`).
Bracketed emphasis may sit mid-word: `A[mer]ica`, `Resur[rec]tion`.

### 3.2 Three tiers — capture what the source gives, never invent a mark

- **Tier 1 — plain.** Source prints solid prose with no line structure (canon
  troparia, an Ikos). Store one unmarked paragraph. The machine cannot point it;
  that is a property of the source, not an error.
- **Tier 2 — `|` (plus `//` if present).** Source breaks the text into lines.
  Convert line breaks to `|`. Mark `//` ONLY if the source marks a penultimate
  line; if it does not, do not add one (the Tone Trainer's "no //" QA flag is then
  the expected, correct signal — not a bug).
- **Tier 3 — `|` plus `//` plus `[brackets]`.** Source carries director pointing
  (underlines in a formatted docx, or explicit accents). Capture all three.

**A single stichera array (LIC, Aposticha) can legitimately mix tiers across compositional
sub-groups.** When a set combines stichera from two different sources — most visibly when
one sub-group carries its own Spec. Mel. label and another does not — each sub-group is
pointed independently; do not force one tier onto the other to make the array "look
consistent." `tools/validate_entries.mjs` checks marker consistency per `spec_mel`
sub-group, not across the whole array, precisely so this doesn't get flattened or
fabricated to satisfy a uniformity the source itself doesn't have (v2.9; case: 07-08).

### 3.3 Source markers at encode time — convert underlines, RETAIN St. Sergius `*` / `**`

- **St. Sergius `*` / `**`** → KEEP VERBATIM. They are a deliberate source-provenance
  signal: a reader browsing the Menaion sees `*` / `**` and knows the text came from
  St. Sergius without consulting another field, whereas RLE / OCA texts carry `|` / `//`.
  Do NOT convert at encode time. Rendering and Tone-Trainer handoff normalize `*` → `|`
  and `**` → `//` via `normalizeSergius` (`**` first, so a double asterisk never
  collapses to `||`).
- **RLE / OCA sources** → already use `|` / `//`; store verbatim.
- **Formatted-docx underlines** → the underlined span becomes `[brackets]`; merge
  adjacent underlined runs into one bracket (`A[mer]ica`, not `A[mer][ica]`).
  These docx are in the local project folder (`OCA_service_texts`, see §2) and will grow over time.
- **`//` already in the text** (OCA docx penultimate marker) → keep it, whether at
  a line end or mid-line.

Store markers in the source's own dialect — `*` / `**` for St. Sergius, `|` / `//` for
RLE/OCA — so the stored dialect itself records provenance; the Menaion browser shows a
`[St. Sergius]` / `[RLE/OCA]` badge derived from the stored markers. Never count or
hand-assign phrase roles (A/B/C/D) — the Tone Trainer derives roles from the line
sequence. Record the end-of-line marks faithfully; that is all.

### 3.4 Rendering (strip-at-render — store once, present per context)

- **Data browsers** (Menaion / Pentecostarion / Octoechos viewers; the Tone Trainer
  pipe): show the marked string VERBATIM — `|`, `//`, `[brackets]` or St. Sergius
  `*` / `**`, every punctuation mark and syllable hyphen visible, with a
  `[St. Sergius]` / `[RLE/OCA]` dialect badge. This is the truthing view and the Tone
  Trainer's native input.
- **Hours-tool forward-facing verses:** St. Sergius `*` / `**` are first normalized to
  `|` / `//` (via `normalizeSergius`); then `|` → line break (symbol hidden); bracketed
  words reassembled whole with the bracketed syllable underlined (e.g. the "rec" of
  `Resur[rec]tion`); `//` kept visible; punctuation and real hyphens kept. A Tier-1
  plain string passes through as one paragraph.

### 3.5 The `director: true` flag

A field whose text carries Tier-3 director marks sets `director: true` beside
`tone` / `text` / `source`, telling the Tone Trainer a director pointing exists
(vs. machine-only). Tier-1 / Tier-2 fields omit the flag.

### 3.6 OCA service texts — whole-document capture (the OCA hymns layer)

The OCA `-tt` service texts are captured WHOLE, never in part (Bill, 14 Nov 2026:
"never partial captures"). `tools/encoding/oca_hymns/extract.py` lifts every
non-empty paragraph of each docx into `src/data/oca_hymns/docs/<stem>.js`, in
print order, as `heading` (bold), `note` (wholly italic) or `text` blocks; the
lines of a hymn are joined with ` | ` and the `//` line with ` // `. Nothing is
retyped. `--check` re-extracts and byte-compares. The docx stay on Bill's
machine; the captures are generated files and are not edited by hand.

- Underlined syllables become `[brackets]` (3.3). A paragraph underlined from
  end to end is NOT syllable pointing: the block is flagged `underlined` and
  carries no brackets for it.
- The `^` mark is stored exactly as printed and stripped wherever text is shown
  or sung (`stripCaret`). Meaning unknown: Q-0007.
- A closing "(once)" / "(twice)" / "(thrice)" is lifted into `repeat`.
- Layout whitespace (tabs, runs of spaces) is collapsed to one space.
- `src/data/oca_hymns/slots.js` is hand-kept: Menaion date -> slot -> the
  heading the hymn stands under in its document. A date gets slots when Menaion
  V2 holds it. BACKEND ONLY (v2.18): the tests read it to compare the tool's
  render with the OCA text; the running tool does not. Gate:
  `tools/validate_oca_hymns.mjs`.
- The layer is a second witness. It is never copied into the Menaion capture.

### 3.7 THE OCA INTAKE — a permanent part of every encoding session

The OCA service texts do two jobs, and BOTH depend on this being done every time
(Bill, 15 Nov 2026): they give an alternate reading, hymn by hymn, for those who
prefer the OCA; and, day by day, they are compared with what the tool renders, to
hone the tool's logic and settle disputes. One command does the mechanical part and
ends by listing what is still owed:

```
npm run oca:intake -- "<folder of -tt docx>"     (A) new OCA texts have arrived
npm run oca:intake                               (B) after encoding ANY date or book
```

**(A) When OCA service texts arrive** (Bill supplies the docx; they stay on his machine):

1. Capture them WHOLE (3.6). The command runs `extract.py`; never capture part of one.
2. The command re-runs the matcher, the validator and the three by-day comparisons.
3. For every new text whose date the Menaion already holds, add its slots to
   `src/data/oca_hymns/slots.js` (the day's troparion and kontakion, and a feast's).
   `validate_oca_hymns.mjs` FAILS on an encoded date that has an OCA text and no slots
   (or list the date in `OCA_NO_SLOTS` with the reason).
4. Read every difference the comparisons print (see "Differences" below).

**(B) When a date is encoded in the Menaion (or a book is recaptured):**

1. Run the command. New hymns in our books can be the mates of OCA hymns that had none.
2. If an OCA text exists for the date, add its slots (the gate will insist) and read
   the differences.
3. Commit the regenerated files (`matches_auto.js`, `matches_review.js`,
   `matches_review_index.js`, `matches_reprints.js`) with the encoding.

**Differences.** A place where our render and the OCA text disagree is a FINDING. It
gets a reason in the test's `KNOWN` list. Where the two appoint different things (a
different hymn, a different reading, a different order), it also gets a row in
`src/data/open_questions.js` for Bill to rule on. It is NEVER settled by taking the
OCA text for the date: the running tool uses OCA texts hymn by hymn only (v2.18). If
OCA practice is to win, the ruling becomes a rule of the tool that holds in any year.

**What only Bill does.** Matches the matcher is not sure of wait on the review page
(`/oca-matches`; the Hours tool's "Review items for this day" line leads there). Only
his decisions are applied (`node tools/apply_match_decisions.mjs <file>`). Anything
from anyone else, a priest included, is filed as a suggestion
(`--suggest <file> --role "<role>"`), presented to him, and applied only on his
approval (`--approve`). Never decide a match for him.

**Standing rules of the layer** (each has a gate):
- An OCA text is the record of ITS date in ITS year; its order and assembly are never
  used on another date. Its hymns are reusable anywhere they are appointed.
- A match means the same points of content, in the same tone, of the same saint: a
  general hymn with another saint's name written in is a different hymn.
- An OCA hymn never stands over a General Menaion text.

### 3.8 OWED WHEN THE PENTECOSTARION IS RECAPTURED (the "V2 pass")

When the Pentecostarion gets its full-capture ("V2") pass, the OCA tie-in is PART OF
THAT PASS, not a later job (Bill, 15 Nov 2026: "when we pick that up for a V2 run we
capture the OCA verse tie in"). It was deliberately NOT built on the old-shape data,
because that data is to be recaptured. Owed in that pass:

1. **The pool.** `tools/lib/hymn_pool.mjs` holds the Menaion and the Octoechos only.
   Add the recaptured Pentecostarion (mate paths `pentecostarion:...`), so OCA hymns
   can be matched to it. Then `node tools/match_oca_hymns.mjs`.
2. **The OCA texts of the Paschal season.** None is captured yet (the earliest OCA
   text on hand is 23 August 2026). Ask Bill for the season's `-tt` docx and run the
   intake (3.7).
3. **Prefer OCA in the services.** Vespers, the Hours and the Liturgy show an OCA text
   through ONE overlay: `ocaWords` in `src/lib/vespers-propers.js`, `slot()` in
   `src/data/menaion_v2/adapter.js`, `octoOca` in `hours-tool.jsx`. The four branches
   of `assembleVespers` marked "PENTECOSTARION — unchanged ... old shape" bypass it.
   When they are rewritten on the new data, they go through the same overlay; do not
   write a second one.
4. **The by-day comparison.** `slots.js` / `by_date.js` are keyed by month and day. A
   Pentecostarion day is a day counted from Pascha, so an OCA text (which is for a date
   in a year) has to be tied to its day-from-Pascha for that year before the comparison
   gates can cover the season.
5. **The viewer and the review line.** The Pentecostarion viewer gets the Prefer OCA
   toggle and the "OCA <year>" badge the Menaion viewer has; `reviewForDay`
   (`hours-tool.jsx`) counts the Pentecostarion day's hymns too.
6. **The rules do not change:** hymn by hymn, never by the day; the tone guard; only
   Bill's decisions are applied.

---

## 4. SESSION WORKFLOW

Every encoding session follows these steps in order:

1. **Read project notes** — clone the repo and read `project_notes.md`; confirm its
   version header matches the tool badge in `hours-tool.jsx`
2. **Read this rule** — encoding_rule_v2.md is the single point of truth
3. **For each date:** read the source (PDF or docx) from the local project folder (§2; Drive is retired) → fill the skeleton →
   encode directly into the monthly data file → commit
4. **Before closing:** note any NOT YET ENCODED fields explicitly; bump version if
   session adds meaningful content
5. **Run the skeleton gate — MANDATORY before every push:**
   ```
   node scripts/check-skeleton.mjs all
   ```
   This must exit 0 (no gaps reported) before any push is made.
   If it exits 1, resolve all gaps first. A push with skeleton gaps is a protocol violation.
   The gate uses the same `FIELD_REGISTRY` as the browser audit — they are identical.
   It now also runs the **schema-conformance check** (`tools/validate_entries.mjs`):
   - **Unknown-field guard** — every entry key must be in the blessed vocabulary
     (`KNOWN_FIELDS`). A mis-named field (e.g. `litya_glory_both_now` instead of
     `litya_glory`) fails loudly. The `FIELD_REGISTRY` coverage check alone cannot
     catch this — a mis-named field reads as "canonical field absent + extra key."
   - **Sunday-overlay flag block** — `all_saints_sunday` / `pentecostarion_sunday`
     entries must carry `menaion_set_aside`, `has_paroemias`, `has_polyeleos`,
     `heavenly_king_omitted`, `it_is_truly_meet_suppressed`.
   The same conformance check is also appended to the pointing gate
   (`node tools/test_pointing_paths.mjs`), so either gate command enforces it.
   To add a genuinely new field, extend `KNOWN_FIELDS` deliberately.
6. **Run the OCA intake — MANDATORY in every session that encodes a date or captures
   an OCA text** (§3.7): `npm run oca:intake` (give the docx folder when new OCA
   texts have arrived). Commit what it regenerates; act on its "what is still owed".
7. **Push** — one push per session after version bump and gate passes

---

## 5. KONTAKION ODE ROUTING

The HTM rubric governs which kontakion is chanted at each Hour when two exist:

> "If there be two kontakia, he saith the kontakion chanted after the 3rd Ode at
> Matins [at the 1st and 6th Hours]; and that chanted after the 6th Ode [at the
> 3rd and 9th Hours]."

Field names carry the ode number in both Menaion and Pentecostarion entries.
`hours_kontakion` is used only when a single kontakion governs all four Hours
with no ode distinction needed — exclusively for Pentecostarion entries.

| Case | .txt label | Tool field(s) | Hours governed |
|---|---|---|---|
| Single kontakion — Menaion | `KONTAKION_ODE6` / `KONTAKION_ODE3: ABSENT` | `kontakion_ode6` | all four Hours |
| Single kontakion — Pentecostarion | `HOURS_KONTAKION` | `hours_kontakion` | all four Hours |
| Two kontakia — any (§2B, major Sunday, Pentecostarion feast+secondary) | `KONTAKION_ODE6` + `KONTAKION_ODE3` | `kontakion_ode6` + `kontakion_ode3` | ode6→3rd&9th; ode3→1st&6th |

**Single-kontakion Menaion:** encode only `kontakion_ode6`. The assembler finds no
`kontakion_ode3` and uses `kontakion_ode6` at all four Hours.

**Two-kontakion Menaion or Pentecostarion:** encode both fields. The assembler routes:
`kontakion_ode3` → 1st & 6th Hours; `kontakion_ode6` → 3rd & 9th Hours.

**Single-kontakion Pentecostarion:** encode only `hours_kontakion`. This short-circuits
all ode routing — the same kontakion appears at all four Hours without distinction.
Use this only when there is genuinely one kontakion and no routing is needed.
Do NOT use `hours_kontakion` when two kontakia exist — the routing will not fire.

**§2G2 flag:** When a Menaion saint is §2E (Polyeleos) or §2F (Vigil) and falls during
a Pentecostarion feast, the Menaion `kontakion_ode6` should appear at the 3rd & 9th
Hours per §2G2. Flag this in the note field — the assembler does not yet implement it.

**`fekula_section` vs `fekula_section_override`:**

`fekula_section` is the canonical data field read by the registry gate and data browser.
Every entry must have it.

`fekula_section_override` is an **assembler escape hatch** — the assembler checks it first
and uses it instead of deriving the Fekula section from `rank`. Use it only when the
Fekula section cannot be derived from rank alone:

- **§2G1–§2G4** (afterfeast with saint): `rank: "six_stichera"` does not communicate that
  the Hours routing follows §2G rules. Set both fields:
  ```
  fekula_section: "2G1",           // registry + data browser
  fekula_section_override: "2G1",  // assembler override path
  ```
- **Do NOT use `fekula_section_override` alone** — the registry never reads it.
- **Do NOT use `fekula_section_override` for §2B double services** — rank already
  encodes that information sufficiently; use `fekula_section: "2B"` only.

The assembler reads `fekula_section_override` at two locations in `hours-tool.jsx`
(the source citation function and the assembly rule derivation function). This was
intentionally designed but the data field was inconsistently applied in early sessions.

### 5.x LOCATING THE SAINT'S KONTAKION IN THE DAILY PDF — search ALL positions

**A saint's kontakion is almost never absent. Before falling back or (worse) inventing
one, search the entire daily PDF.** The kontakion can sit in any of these places, and on
a feast/afterfeast day it moves:

- **AT LITURGY** — the most reliable place. If the PDF prints an "AT LITURGY" section, the
  saint's proper troparion AND kontakion are listed there. Read it first. (Its presence
  also disproves any "no AT LITURGY section" claim.)
- **Matins canon, after Ode VI** — the *ordinary* slot for the kontakion + ikos.
- **Matins canon, after Ode III** — where the kontakion is **displaced to** when the day
  falls in a feast/afterfeast period: the Pentecostarion (or feast) kontakion takes the
  Ode VI slot, so the saint's own kontakion is printed at the Ode III slot (where the
  sessional hymn normally sits). **This is the trap.** Finding "Kontakion & Ikos from the
  Pentecostarion" after Ode VI does NOT mean the saint has no kontakion — look at Ode III.

**Hard rule:** you may not write a kontakion as absent, generic, or fallback until you
have checked **AT LITURGY, Ode VI, *and* Ode III** in the daily PDF. A single saint
kontakion found anywhere is stored in `kontakion_ode6` (the single-kontakion home) and
the assembler routes it to all four Hours regardless of which Matins slot printed it —
the canon position is a Matins-layout detail, not Hours routing, and OCA listing a lone
kontakion without ode metadata is therefore expected, not a problem.

**Root-cause case (05-16, St. Theodore the Sanctified):** the proper kontakion ("Thou
didst flourish in the house of God like a palm-tree …") is printed after Ode III and again
AT LITURGY, because the Pentecostarion kontakion held the Ode VI slot. An earlier encode
looked only after Ode VI, declared none, and stored a generic monastic Common mislabeled
"from OCA" — wrong on every count. This section exists to prevent a repeat.

---

## 6. MENAION SKELETON — ALL RANKS

> **SUPERSEDED FOR THE MENAION (menaion_v2_spec.md §2.2, August 2026).** Everything
> below describes the summarized capture, retired for the Menaion at v0.53.0 and
> still the shape of `src/data/pentecostarion.js`. The Menaion
> captures EVERYTHING ITS SOURCE PRINTS, at every rank — full canons, sessional
> sets, Praises, Matins aposticha, Little Vespers. The test is not "does the
> assembler consume it" but "would a reader holding the printed Menaion find it
> here." **Rank governs what the ASSEMBLER selects; it never governs what the
> ENCODER captures.** The `06-29` exception below is, under V2, the floor rather
> than the outlier.

### Why a simple rank entry can pass the gate with many fields absent

This is correct behavior, not a gap. The `FIELD_REGISTRY` in `src/lib/audit.js`
gates each field's `required()` condition on rank:

| Field | Required at rank |
|---|---|
| `stichera_aposticha`, `aposticha_glory`, `aposticha_both_now` | `doxology` and above |
| `prokeimenon_text`, `alleluia_verse`, `communion_verse` | any rank with `feast_e` present |
| `beatitudes_troparia` | `polyeleos` and above |
| `stichera_matins_aposticha` | `polyeleos` and above (Menaion) |
| `stichera_lord_i_call` | `six_stichera` and above |

For a `simple` (§2A) entry, the Octoechos and weekly cycle govern aposticha,
prokeimenon, alleluia, matins aposticha, and beatitudes at runtime. The Menaion
entry does not supply those fields because it is not the source for them — the
assembler draws them from the Octoechos by weekday and tone.

**`null` is NOT used for Menaion absent-by-rank fields.** A field that is absent
because of rank is simply omitted from the entry. This is distinct from:
- `null` in Pentecostarion: used when a field would normally be present for that
  entry type but is confirmed absent by a specific rubric (e.g. Festal Antiphons
  replace Beatitudes on the Apodosis). Pentecostarion entries have uniform structure
  with no `rank` signal, so `null` is necessary to distinguish confirmed-absent
  from not-yet-encoded.
- Menaion entries have `rank`, which already carries the information unambiguously.
  The assembler checks `rank` before accessing rank-dependent fields. Field absence
  on a simple rank entry means "Octoechos governs" — it is not an encoding gap.

**A complete simple rank (§2A) entry has:**
`saint`, `source_file`, `rank`, `fekula_section`, `oca_primary`, `note`,
`troparion`, `kontakion_ode6`, `has_great_doxology`, `has_polyeleos`, `has_litya`,
`has_paroemias`, `magnificat_sung`, `matins_format`, `feast_e`, `feast_g`,
`stichera_lord_i_call` (3 stichera), `stichera_lord_i_call_count`, `stichera_glory`,
`aposticha_source`, `lic_theotokion`.

If the gate shows a simple rank entry as complete, it is complete.
If you believe a field is missing that should be present, check the rank first.

---

### Out of scope by default: full Matins canon, sessional hymns, Praises stichera

The skeleton below is the **complete** standard capture, at every rank. It has no section
for full canon odes (I, III, IV, V, VI, VII, VIII, IX), sessional hymns, or Praises stichera
because these are **not captured during ordinary encoding sessions, regardless of rank** —
including Polyeleos and Vigil rank. The tool assembles the Hours (troparion /
kontakion_ode3 / kontakion_ode6 / ikos), not a full Matins service. Capturing the rest is
extra work with no current consumer: the `FIELD_REGISTRY` in `src/lib/audit.js` does not
require it, and the assembler does not read it.

**06-29 (Peter & Paul) is the single exception in the corpus**, and it carries a full
canon/sessional/Praises capture. That entry's own header comment flags it as done "for
reference," outside ordinary scope — it is **not a template**. Do not pattern-match its
depth onto other dates; it is the one case that's supposed to look different, not a model
of full capture to extend elsewhere.

Full Matins capture (canon, sessional hymns, Praises) happens only when both are true:
1. The date is Great Feast rank (Class I/II, §1.1), and
2. The user explicitly requests it, by date, in that session.

Never proactive — not even on a Great Feast — and never at Vigil/Polyeleos/Doxology/
Six-Stichera/Simple rank, regardless of how much the source PDF's Matins section prints.

---

The skeleton below is filled out for every Menaion date. Fields marked `[RANK]`
are only required at the specified rank or higher. Fill every field. Write ABSENT,
NOT IN PDF, or NOT YET ENCODED — never leave blank.

```
═══════════════════════════════════════════════════════════
ENCODING RECORD — [MM-DD] (v[N])
[SUPERSEDES: MM-DD.txt — reason]  (omit on first encode)
Saint: [full name per OCA calendar]
Source PDF: [filename]
Encoded: [Month Year] | Tool version: v[X.X.X]
═══════════════════════════════════════════════════════════

=== CALENDAR ===
O.S. date: [MM-DD]
N.S. date: [Month Day]
OCA commemoration: [date N.S.] — [MATCHES / DIVERGES; explanation]
Encoded at: [MM-DD]

=== SERVICE RANK ===
Stichera count at Lord I Have Cried: [N]
Rank: [simple | six_stichera | doxology | polyeleos | vigil]
Rank evidence: [e.g. "3 stichera confirmed §2A"]
Fekula section: §[2A/2B/2C/2D/2E/2F]
has_great_doxology: [true / false]
has_polyeleos: [true / false]            ← [§2E+]
has_litya: [true / false]               ← [§2F]
has_paroemias: [true / false]           ← [§2E+]
magnificat_sung: [true / false]         ← [§2E+]
matins_format: [god_is_the_lord / alleluia]

=== OCA vs ST. SERGIUS ===
OCA_TROPARION_DIFFERS: [Yes / No]
OCA_KONTAKION_DIFFERS: [Yes / No]
[If Yes on either: record both OCA and St. Sergius versions below]

=== HOURS PROPERS ===
TROPARION: tone [X]
  [full text]

KONTAKION_ODE6 (Ode VI — governs 3rd & 9th Hours): tone [X]
  [full text]

KONTAKION_ODE3 (Ode III — governs 1st & 6th Hours):
  [ABSENT — single kontakion; kontakion_ode6 used at all four Hours]
  OR: tone [X]
  [full text]

=== VESPERS — LORD I HAVE CRIED ===
[N] stichera, Tone [X]. [Spec. Mel.: "..." if applicable]
[During Pentecostarion: N Pentecostarion + N Menaion if applicable — note the split]

[1] Tone [X]:
  [full sticheron text]

[2] Tone [X]:
  [full sticheron text]

[3] Tone [X]:
  [full sticheron text]

[4-6 if §2C+]:
  [full sticheron text]

STICHERA_GLORY: [ABSENT — §2A, no separate doxasticon]
  OR: Tone [X]:
  [full doxasticon text]

LIC_THEOTOKION (Both now): [ABSENT — Pentecostarion / Octoechos governs]
  OR: Tone [X]:
  [full theotokion text]

=== VESPERS — PROKEIMENON ===
[ABSENT — §2A/§2C weekday; Octoechos governs]
OR: Tone [X]
  Text: [main verse]
  Stichos: [supporting verse]
  Type: [weekday_ordinary / great_vespers / etc.]

=== VESPERS — OT PAROEMIAS ===             ← [§2E/§2F only]
PAROEMIA_1: [reference — e.g. Isaiah 43:9-14]
PAROEMIA_2: [reference]
PAROEMIA_3: [reference]
[ABSENT for §2A–§2D]

=== VESPERS — LITYA STICHERA ===           ← [when has_litya: true, any rank]
[ABSENT if has_litya: false]
OR (when has_litya: true but Menaion PDF prints no dedicated Litya stichera):
  litya_stichera: []   ← empty array; note in encoding record
OR (when Menaion PDF prints Litya stichera):
  NOTE: The first sticheron at the Litiya is always the Sticheron of the temple
  (parish dedication). This is NOT in the Menaion — it will be supplied by a
  future parish configuration setting. Encode only the Menaion stichera that follow.

  [1] Tone [X]: [sticheron text]
  [2] Tone [X]: [sticheron text]
  [3] Tone [X]: [sticheron text]
  (count varies by feast)
LITYA_GLORY: Tone [X]: [text]
LITYA_BOTH_NOW: Tone [X]: [text]

=== VESPERS — APOSTICHA ===
APOSTICHA_SOURCE: [Octoechos / Menaion / Pentecostarion]

[If Octoechos: ABSENT — §2A/§2C; Octoechos aposticha governs]
[If Menaion §2C+: record all stichera with verses]

[1] (no preceding verse): Tone [X]:
  [sticheron text]

[2] Verse: [psalm verse]  Tone [X]:
  [sticheron text]

[3] Verse: [psalm verse]  Tone [X]:
  [sticheron text]

APOSTICHA_GLORY: Tone [X]:
  [doxasticon text]
  [ABSENT if none]

APOSTICHA_THEOTOKION (Both now): Tone [X]:
  [theotokion text]
  [ABSENT if invariable Octoechos text governs]

=== MATINS — GOSPEL ===                    ← [§2E/§2F]
[ABSENT for §2A–§2D]
OR: [reference — e.g. Matthew 4:25–5:12 (§10)]

=== MATINS — APOSTICHA ===
NOTE: Not assembled by current tool (Matins assembler not yet built).
      Record here for future use; mark NOT YET ENCODED if not captured.

[ABSENT for §2A — Octoechos aposticha governs]
[NOT YET ENCODED — if §2C+ and not captured this session]
OR: [record same skeleton as Vespers Aposticha above]

=== TYPICA / LITURGY PROPERS ===
FEAST_EPISTLE: [reference]
  [ABSENT — §2A/§2C; cycle reading governs]

FEAST_GOSPEL: [reference]
  [ABSENT — §2A/§2C; cycle reading governs]

PROKEIMENON_TONE: [X]
  [ABSENT — §2A/§2C weekday]

PROKEIMENON_TEXT: [main verse]
PROKEIMENON_STICHOS: [supporting verse]

ALLELUIA_TONE: [X]
  [ABSENT — §2A/§2C weekday]

ALLELUIA_VERSE: [main verse]
ALLELUIA_STICHOS: [supporting verse]

COMMUNION_VERSE: [full text]

IT_IS_TRULY_MEET_SUPPRESSED: [true / false]
  [If true: record refrain + irmos of the zadostoinik]

TRISAGION_REPLACEMENT: [ABSENT / text]    ← [rare; Pentecost, Royal Hours, etc.]

=== BEATITUDES ===                         ← [§2E/§2F]
[ABSENT — §2A/§2C]
BEATITUDES_SOURCE: [e.g. "6 troparia from Ode III and VI of the forerunner's canon"]
[1]: [troparion text]
[2]: [troparion text]
...
[N]: [troparion text]

=== POST-COMMUNION ===
LITURGY_TYPE: [chrysostom / basil / presanctified]

=== NOTES ===
[Any OCA divergences, calendar collisions, rubrical anomalies, flagged items,
 future resolution tasks, or corrections from prior encodes. Never blank.]
```

---

## 6b. LIC STICHERA — REPEAT MARKERS AND SEASONAL CONDITIONALS

### Repeat markers (`repeatIndex`)

When a PDF marks a sticheron "(Twice)", encode it positionally — the array mirrors the
slot order the cantor actually sings. A no-text marker entry at the repeat position points
back to the source item by index:

```js
stichera_lord_i_call: [
  { tone: 4, text: "First sticheron text..." },  // index 0
  { repeatIndex: 0 },                             // (Twice) — slot 1 repeats index 0
  { tone: 4, text: "Second sticheron text..." }, // index 2
  { tone: 4, text: "Third sticheron text..." },  // index 3
]
```

**Rules:**
- Markers have NO `text` field — `{ repeatIndex: N }` only. Adding `text` to a marker is wrong.
- `repeatIndex` points to the array index of the source item (0-based).
- Position the marker where the PDF places the repeat, not at the end of the array.
- `stichera_lord_i_call_count` = total slots (unique + repeated). An 8-slot service with
  4 unique + 1 repeat = array length 5; count = 8 is still wrong — array must be length 8
  OR the Pentecostarion supplies the remaining slots (see seasonal conditionals below).
- Uniform doubling (`3→6`, `4→8`) needs NO markers — `expandSticheraToCount` handles it
  automatically when `count % n === 0` and no markers are present.
- The browser integrity annotation verifies this. A green "✓ N unique + M repeat markers"
  confirms the array satisfies the count in isolation.

### When the PDF says "repeating as necessary"

No positional instruction → uniform doubling applies. Leave 3 (or N) unique texts, set
`stichera_lord_i_call_count` to the total slot count. No markers needed. The assembler
doubles each item in order (0,0,1,1,2,2…).

### Seasonal conditionals — `stichera_lord_i_call_note`

Some high-rank feasts carry **two different LIC appointments** depending on season:

> "If this day fall within the Pentecostarion: 8 stichera, 3 from the Pentecostarion
> and 5 for the saint. But if this day fall within the Apostles' Fast: 6 stichera,
> repeating as necessary."

When the Menaion array cannot satisfy both paths simultaneously, add
`stichera_lord_i_call_note` to document the conditional. This field:

1. **Suppresses Check C** in `validate_entries.mjs` (missing-stichera warning)
2. **Suppresses the count integrity check** in `audit.js` (count mismatch error)
3. **Shows an amber "⚑ Rubrical conditional" banner** in the Menaion browser

```js
stichera_lord_i_call_count: 8,  // Pentecostarion appointment
stichera_lord_i_call_note: "Seasonal conditional per MM-DD.pdf: " +
  "(A) Pentecostarion period — 8 stichera: 3 Pent + 5 Menaion, [repeat rule]. " +
  "(B) Ordinary time / Apostles' Fast — [N stichera, repeat rule]. " +
  "See project_notes.md dual LIC count evidence log.",
stichera_lord_i_call: [
  // Pentecostarion path array (with repeat markers if needed)
  // Ordinary-time path: documented in note; _ordinary fields deferred pending evidence
],
```

**When to add this field:** whenever `stichera_lord_i_call_count` is the Pentecostarion
appointment AND the ordinary-time appointment differs. Also add it when the Menaion
supplies 5 items for a 3-Pent+5-Menaion split (count=8) — the audit sees the array in
isolation and flags 3 slots unaccounted without the note.

**Known instances:** 05-25 (Forerunner), 05-27 (John the Russian), 06-02A (John of Suceava).
See `project_notes.md` § "Open Encoding Issue — Dual LIC Stichera Counts" for the evidence
log and the action threshold for implementing `stichera_lord_i_call_count_ordinary`.

---

## 7. PENTECOSTARION SKELETON — WEEKDAY AFTERFEAST

> **Before any full-capture ("V2") pass of the Pentecostarion, read §3.8:** the OCA
> tie-in (matching, Prefer OCA, the by-day comparison) is owed in that same pass.

```
═══════════════════════════════════════════════════════════
ENCODING RECORD — PENTECOSTARION P+[NN]
Day: [Day Name — Feast / Period description]
In [year]: [Month Day] (Menaion saint: [name] — [rank])
Source PDF: [NN.pdf]
Encoded: [Month Year] | Tool version: v[X.X.X]
MENAION_SET_ASIDE: [true / false — and §2G rule that applies]
═══════════════════════════════════════════════════════════

=== STRUCTURAL NOTE ===
[Which evening / which morning does the PDF cover?
 Which Menaion saint falls on this day and what rank?
 What §2G rule applies (§2G1 Simple, §2G2 Doxology+)?]

=== HOURS FORMAT ===
hours_format: [pentecostarion_weekday / pentecostarion_sunday / apodosis_ascension / etc.]
Fekula section: §[4A / 4B / etc.]
Tone: [X]

=== STRUCTURAL FLAGS ===
menaion_set_aside: [true / false]
has_great_doxology: [true / false]
has_litya: [true / false]
has_paroemias: [true / false]
magnificat_sung: [true / false]
matins_format: [god_is_the_lord / alleluia]
it_is_truly_meet_suppressed: [true / false]
heavenly_king_omitted: [true / false]   ← Paschal period through eve of Pentecost

=== HOURS PROPERS ===
TROPARION: tone [X]
  [full text]

HOURS_KONTAKION (single kontakion — all four Hours): tone [X]
  [full text]
KONTAKION_3RD_ODE: ABSENT — single kontakion; same used at all four Hours.
  OR: tone [X] (see §2G2 flag note)

=== VESPERS — LORD I HAVE CRIED ([Day of week] Evening) ===
[N] stichera: [N Pentecostarion Tone X] + [N Menaion (Month Day = Saint)]
[ABSENT if Apodosis — feast stichera govern directly]
Spec. Mel.: ["..." if applicable]

Pentecostarion stichera ([N]), Tone [X]:
[1]: [full sticheron text]
[2]: [full sticheron text]
[3]: [full sticheron text]

Menaion stichera ([N]): from SAMPLE_MENAION["MM-DD"] — see MM-DD[vN].txt

STICHERA_GLORY: Tone [X]:
  [full doxasticon text]

LIC_THEOTOKION (Both now): [ABSENT — stichera_glory serves as Both now]
  OR: Tone [X]:
  [full theotokion text]

=== VESPERS — PROKEIMENON ([Day of week] Evening) ===
[ABSENT — if replaced by Alleluia (Saturday of Reposed)]
TONE: [X]
TEXT: [main verse]
STICHOS: [supporting verse]
TYPE: [weekday_ordinary / great_prokeimenon / saturday_great_vespers]

OR if Alleluia replaces Prokeimenon (Saturday of Reposed only):
VESPERS_ALLELUIA_REPLACES_PROKEIMENON: true
VESPERS_ALLELUIA_TONE: [X]
VESPERS_ALLELUIA_VERSES:
  [1]: [verse]
  [2]: [verse]

=== VESPERS — OT PAROEMIAS ===
[ABSENT for afterfeast weekdays]
OR: [3 references for feast/major Sundays]

=== VESPERS — APOSTICHA ([Day of week] Evening) ===
[stichera + verses — same format as Menaion aposticha skeleton]

[1] (no preceding verse): Tone [X]:
  [text]

[2] Verse: [psalm verse]  Tone [X]:
  [text]

[3] Verse: [psalm verse]  Tone [X]:
  [text]

APOSTICHA_GLORY: Tone [X]:
  [text]

APOSTICHA_THEOTOKION (Both now): [ABSENT / text]

=== MATINS — APOSTICHA ([Feast day] Morning) ===
NOTE: Not assembled by current tool. Record for future Matins assembler.

[1] (no preceding verse): Tone [X]:
  [text]

[2] Verse: [psalm verse]  Tone [X]:
  [text]

[3] Verse: [psalm verse]  Tone [X]:
  [text]

MATINS_APOSTICHA_GLORY: Tone [X]:
  [text]

=== MATINS — GOSPEL ===
[ABSENT for most weekday afterfeast days]
OR: [reference] ← Sundays and Polyeleos feast days

=== BEATITUDES ([Feast day] Liturgy) ===
BEATITUDES_SOURCE: [e.g. "6 verses from Ode VI of Ascension Canon (NN.pdf)"]
[1]: [troparion text]  ← Irmos if source specifies "including Irmos"
[2]: [troparion text]
[3]: [troparion text]
[4]: [troparion text]
[Glory]: [text]
[Both now]: [text]

=== LITURGY PROPERS ===
FEAST_EPISTLE: [reference]
FEAST_GOSPEL: [reference]
PROKEIMENON_TONE: [X]
PROKEIMENON_TEXT: [main verse]
PROKEIMENON_STICHOS: [supporting verse]
ALLELUIA_TONE: [X]
ALLELUIA_VERSE: [main verse]
ALLELUIA_STICHOS: [supporting verse]
IT_IS_TRULY_MEET: [sung / suppressed — if suppressed, record refrain + irmos]
COMMUNION_VERSE: [full text]

=== NOTES ===
[OCA divergences, §2G flags, assembler gaps, rubrical notes. Never blank.]
```

---

## 8. PENTECOSTARION SKELETON — SUNDAY

```
═══════════════════════════════════════════════════════════
ENCODING RECORD — PENTECOSTARION P+[NN] (Sunday)
[same header as weekday]
═══════════════════════════════════════════════════════════

[All weekday fields, PLUS:]

=== LITYA STICHERA ===
[ABSENT if has_litya: false]
OR (empty array if PDF prints no dedicated stichera):
  litya_stichera: []
OR (Menaion stichera — excluding temple sticheron):
  [1] Tone [X]: [sticheron text]
  [2] Tone [X]: [sticheron text]
  ...
LITYA_GLORY: Tone [X]: [text]
LITYA_BOTH_NOW: Tone [X]: [text]

=== MATINS — GOSPEL ===
Resurrectional Gospel #[N] (all Sundays have a Resurrectional Gospel)
OR: [feast-specific gospel reference]

=== VESPERS PROKEIMENON TYPE ===
TYPE: saturday_great_vespers
[Great Vespers has 3 stichos verses — record all three]
```

---

## 9. PENTECOSTARION SKELETON — SPECIAL DAYS

**Apodosis of a Feast** (e.g. P+47 Apodosis of Ascension):
```
[All flags as weekday]
STICHERA_LORD_I_CALL: ABSENT — feast stichera govern directly; assembler handles
VESPERS_PROKEIMENON: ABSENT — feast prokeimenon governs
BEATITUDES_SOURCE: [NN.pdf AT LITURGY rubric — e.g. "8 troparia from Ode IX of both canons"]
[beatitudes record as normal]
NOTE: "We chant everything as set forth on the Feast — except Readings and Antiphons."
```

**Saturday of the Reposed** (P+48, P+Saturday before Meatfare, etc.):
```
[All flags as weekday, PLUS:]
VESPERS_ALLELUIA_REPLACES_PROKEIMENON: true
VESPERS_ALLELUIA_TONE: [X]
VESPERS_ALLELUIA_VERSES: [1], [2]
REPOSED_EPISTLE: [reference]
REPOSED_GOSPEL: [reference]
[Stichera split: N of the martyrs + N for the reposed — note which are which]
```

---

## 10. TOOL SCHEMA MAPPING

After the .txt skeleton is complete, these fields map to the tool data objects:

### SAMPLE_MENAION["MM-DD"]

| .txt field | Tool key | Notes |
|---|---|---|
| SAINT | `saint` | |
| SOURCE FILE | `source_file` | |
| OCA PRIMARY | `oca_primary` | true/false |
| NOTE | `note` | All divergences, version history |
| RANK | `rank` | simple/six_stichera/doxology/polyeleos/vigil |
| HAS_GREAT_DOXOLOGY | `has_great_doxology` | |
| HAS_POLYELEOS | `has_polyeleos` | |
| HAS_LITYA | `has_litya` | |
| HAS_PAROEMIAS | `has_paroemias` | |
| MAGNIFICAT_SUNG | `magnificat_sung` | |
| MATINS_FORMAT | `matins_format` | god_is_the_lord / alleluia |
| TROPARION | `troparion.tone` + `.text` | |
| KONTAKION_ODE6 | `kontakion_ode6.tone` + `.text` | Primary kontakion — 3rd & 9th Hours |
| KONTAKION_ODE3 | `kontakion_ode3` | null if single kontakion — 1st & 6th Hours |
| STICHERA_LORD_I_CALL | `stichera_lord_i_call[]` | `{tone, text}` per sticheron |
| STICHERA_GLORY | `stichera_glory` | null if §2A |
| LIC_THEOTOKION | `lic_theotokion` | null if Pentecostarion governs |
| VESPERS_PROKEIMENON | `vespers_prokeimenon` | null if Octoechos governs |
| APOSTICHA_SOURCE | `aposticha_source` | "octoechos" / "menaion" |
| STICHERA_APOSTICHA | `stichera_aposticha[]` | `{tone, text, verse?}` |
| APOSTICHA_GLORY | `aposticha_glory` | |
| APOSTICHA_THEOTOKION | `aposticha_theotokion` | |
| PAROEMIA_1/2/3 | `paroemia_1/2/3` | §2E/§2F only; null for §2A–§2D |
| LITYA_STICHERA | `litya_stichera[]` | `{tone, text}` — when has_litya: true (any rank). Empty array if PDF has no dedicated stichera |
| LITYA_GLORY | `litya_glory` | `{tone, text}` — Glory sticheron at the Litiya |
| LITYA_BOTH_NOW | `litya_both_now` | `{tone, text}` — Both Now theotokion at the Litiya |
| MATINS_GOSPEL | `matins_gospel` | §2E/§2F only |
| FEAST_EPISTLE | `feast_e` | null when the source prints no AT LITURGY readings — at ANY rank. See note below. |
| FEAST_GOSPEL | `feast_g` | null when the source prints no AT LITURGY readings — at ANY rank. See note below. |
| PROKEIMENON_TONE/TEXT/STICHOS | `prokeimenon_tone` / `_text` / `_stichos` | |
| ALLELUIA_TONE/VERSE/STICHOS | `alleluia_tone` / `_verse` / `_stichos` | |
| COMMUNION_VERSE | `communion_verse` | |
| BEATITUDES_SOURCE | `beatitudes_source` | |
| BEATITUDES_TROPARIA | `beatitudes_troparia[]` | §2E/§2F only |
| IT_IS_TRULY_MEET_SUPPRESSED | `it_is_truly_meet_suppressed` | |
| ZADOSTOINIK refrain/irmos | `instead_of_it_is_truly_meet_refrain/irmos` | |

### PENTECOSTARION[offset] — same as above, plus:

| .txt field | Tool key | Notes |
|---|---|---|
| HOURS_FORMAT | `hours_format` | |
| MENAION_SET_ASIDE | `menaion_set_aside` | |
| IT_IS_TRULY_MEET_SUPPRESSED | `it_is_truly_meet_suppressed` | |
| HEAVENLY_KING_OMITTED | `heavenly_king_omitted` | |
| HOURS_KONTAKION | `hours_kontakion.tone` + `.text` | Single-kontakion entries only |
| KONTAKION_ODE6 | `kontakion_ode6.tone` + `.text` | Two-kontakion entries: 3rd & 9th Hours |
| KONTAKION_ODE3 | `kontakion_ode3.tone` + `.text` | Two-kontakion entries: 1st & 6th Hours |
| STICHERA_MATINS_APOSTICHA | `stichera_matins_aposticha[]` | |
| MATINS_APOSTICHA_GLORY | `stichera_matins_aposticha_glory` | |
| VESPERS_ALLELUIA_REPLACES_PROKEIMENON | `vespers_alleluia_replaces_prokeimenon` | Saturday of Reposed only |
| VESPERS_ALLELUIA | `vespers_alleluia` | |
| REPOSED_EPISTLE/GOSPEL | `reposed_e` / `reposed_g` | |

---

## 11. COMMON MISTAKES TO AVOID

1. **Blank ≠ Absent** — ABSENT is deliberate; blank is an error. Always write one.

2. **Aposticha direction** — Vespers aposticha: sticheron first, then its verse.
   Lord I Call stichera: verse first, then sticheron. Opposite directions.

3. **§2A aposticha** — come from Octoechos, not the Menaion. Write
   `APOSTICHA_SOURCE: Octoechos` and move on. Do not encode them.

4. **feast_e / feast_g** — encode what the source prints, at any rank; use
   `null` when it prints no AT LITURGY section, never the string `"absent"`
   (the assembler checks for null and the string bypasses that check silently).

   **The rank is not the gate.** An earlier version of this table read
   *"null if §2A/§2C"*, which is wrong and would have caused an encoder to
   delete real readings. Fekula's Sunday sections end their Divine Liturgy
   block with a readings line, and the wording shift is easy to misread:

   | | |
   |---|---|
   | §1A simple, §1B double | "For Sunday (and, **if there be such**, from the Menaion)" |
   | §1C six-stichera / doxology, §1E vigil | "For Sunday **and** from the Menaion" |

   §1A and §1B hedge; §1C and §1E do not. That is not a threshold a saint
   crosses at six-stichera. The hedge is about **the Menaion's contents**: at
   six-stichera and above the Menaion normally appoints readings, so the hedge
   would be redundant and Fekula drops it. At simple rank it often does not, so
   the hedge is there. The question at every rank is the same one — *does the
   printed service have an AT LITURGY section?*

   The encoded data already answers it correctly, and two §2C entries show it:

   - `05-23` Michael the Confessor — note: *"No AT LITURGY section — §2C;
     cycle readings govern."* → `feast_e: null`
   - `09-06` the Archangel Michael at Chonae — the service prints them →
     `feast_e: "Hebrews 2:2-10"`

   Same rank, same section, opposite values, because the two printed services
   differ. That is the only thing that should make them differ.

   Consumed by `readingsForDay()` in `src/lib/readings.js`, which reads
   non-null as "read them" and null as "the Menaion appoints none".

5. **Kontakion field names carry the ode number** — `kontakion_ode6` governs 3rd & 9th
   Hours; `kontakion_ode3` governs 1st & 6th Hours. These names apply to both Menaion
   and Pentecostarion two-kontakion entries. `hours_kontakion` is for single-kontakion
   Pentecostarion entries only — it short-circuits all routing. Never put two different
   kontakia into `hours_kontakion`; the assembler will not distinguish them by Hour.

6. **OCA check** — always verify oca.org before writing troparion/kontakion.
   Do not assume St. Sergius matches OCA. Record both if they differ.

7. **Rank evidence** — always state what you counted. "3 stichera — §2A confirmed."
   Never assume rank from the saint's category; count stichera in the PDF.

8. **Pentecostarion PDF boundaries** — each PDF covers an evening (previous day's
   Vespers) plus the following Matins and Liturgy. Always note which day's Vespers
   is in which PDF — the mapping is not always obvious.

9. **§2G2 oversight** — when a Menaion saint is §2E or §2F during a feast period,
   flag it. The Menaion kontakion should appear at 3rd & 9th Hours but the
   assembler does not yet implement this. Flag always; do not silently omit.

10. **NOT YET ENCODED vs ABSENT** — matins aposticha for afterfeast weekdays exist
    in the PDFs but the Matins assembler is not yet built. Write NOT YET ENCODED
    with a source reference, not ABSENT. ABSENT means it genuinely does not exist.

11. **Kontakion "missing" after Ode VI** — it is almost certainly after Ode III (feast
    displacement) or AT LITURGY. Never declare a saint's kontakion absent without checking
    all three positions. See §5.x. Single kontakion → `kontakion_ode6` → all four Hours.

12. **Provenance must be true, never assumed** — every source claim in a comment or `note`
    must be verified, not inferred:
    - Never write "No PDF in Drive" without actually searching Drive for `MM-DD.pdf`. The
      PDF's absence is a fact to confirm, not a default.
    - Never write "No AT LITURGY section" without reading the PDF's AT LITURGY section.
    - A text taken from the General Menaion or OCA must say so and name the file/URL —
      never attribute it to the daily `MM-DD.pdf`, and never attribute a daily-PDF text
      to OCA. (05-16 carried both errors.)

13. **Never fabricate a "generic" when a proper exists** — a generic Common-of-a-type
    kontakion/troparion is a *last* resort, used only after the daily PDF (all positions,
    §5.x) AND the St. Sergius General Menaion (§2.1) are exhausted. Reaching for a
    remembered generic before exhausting the sources is the failure that produced 05-16's
    wrong kontakion. Source order is absolute: daily PDF → St. Sergius General Menaion →
    OCA. Record which one supplied each text.

14. **Pointing fidelity — if the source points it, store it pointed.** When the daily PDF
    (or General Menaion) marks a text with `*`/`**`, the encoded field MUST retain those
    markers verbatim (Tier-2). Flattening a pointed source text to plain prose is an
    encoding gap, not a Tier-1 choice — Tier-1 is only for sources that print *no* line
    structure. (Every May 16–18 hymn was wrongly flattened; this was the most widespread
    defect found.)

15. **"Daily PDF prints no troparion" handling.** Some §2A/§2C days print stichera and a
    kontakion but no troparion (e.g. 05-18). Do NOT leave a remembered/OCA generic in
    contemporary English. Source the troparion from the St. Sergius General Menaion by
    saint type (Martyr/Martyrs/Venerable/Apostle…), pointed, in traditional register;
    record the exact file in the field `note`. Check OCA only for a *saint-specific* proper.

16. **Resolution order & register (OCA precedence, correctly applied).** The order is
    **daily-PDF proper > St. Sergius General Menaion > OCA.** OCA precedence means OCA's
    *saint-specific proper* overrides St. Sergius's — it does NOT license substituting an
    OCA *generic* for a printed St. Sergius *proper* (the 05-31 error) nor a singular
    generic for the PDF's printed troparion (05-17). All stored texts conform to the
    tool's traditional thou/thy register; OCA contemporary wording is conformed, not pasted.

17. **Register lint (Check F-1).** Stored hymnography is traditional thou/thy register.
    A hymn text field is flagged if: (a) it contains a capitalized standalone You / Your /
    Yours (reverential capitalization for God, which traditional renders Thou/Thee/Thy), OR
    (b) it contains lowercase you / your / yours AND contains none of thee/thou/thy/thine/ye.
    Rule (b) is the discriminator: genuine traditional PLURAL address ("your blood … ye
    purchased") always co-occurs with ye/thou/thy and passes; contemporary text uses only
    you/your with no thou/thy/ye and flags.

18. **Provenance lint (Check F-2).** Flag any entry whose header comments or note contain the
    substring "No PDF" or "No AT LITURGY" (100% false-positive rate across the audit) for
    re-verification.

19. **Paroemia book abbreviations must be unambiguous** — a bare abbreviation
    that collides with another book (e.g. `Ez`, standard shorthand for both
    Ezekiel and Ezra) must never be used, even if only one of the two ever
    appears in this corpus today. The scripture resolver has no chapter-aware
    disambiguation; whichever book the abbreviation maps to is permanent and
    silent. Use the full book name, or the tool's own established abbreviation
    for that book (`SCRIPTURE_BOOK_ID` in `hours-tool.jsx`) — never introduce
    a new short form without checking it doesn't collide.

---

## 12. PRE-SAVE CHECKLIST

Before committing any entry, confirm every section is present, every field has an
explicit value (not blank), and:

- [ ] Field names match the canonical vocabulary — no improvised names. The gate's
      unknown-field guard (`tools/validate_entries.mjs`) enforces this; for a
      Sunday overlay (`all_saints_sunday`/`pentecostarion_sunday`), clone the field
      names from the P+56 All Saints entry rather than naming fields fresh.
- [ ] Pointed text fields use the §3 marker dialect — RLE/OCA `|` `//` `[brackets]`,
      or St. Sergius `*`/`**` RETAINED verbatim (provenance); underlines converted to
      `[brackets]`; no invented `//`; `director: true` set where Tier-3 marks are present
- [ ] Kontakion located by searching ALL daily-PDF positions — AT LITURGY, Ode VI, AND
      Ode III (§5.x) — before any fallback. Not "missing" just because it's not at Ode VI.
- [ ] Every source claim is verified, not assumed (§11 #12): no "No PDF"/"No AT LITURGY"
      without checking; fallback texts name their real source (General Menaion file / OCA
      URL); no daily-PDF text attributed to OCA or vice-versa.
- [ ] Fallback order honored (§2.1, §11 #13): daily PDF → St. Sergius General Menaion →
      OCA; no remembered generic substituted while a proper exists.
- [ ] Pointing fidelity (§11 #14): every text the source points with `*`/`**` is stored
      pointed (Tier-2), markers verbatim — not flattened to plain prose.
- [ ] Resolution order & register (§11 #15–16): troparion sourced correctly when the PDF
      prints none; OCA overrides only with a saint-specific proper; all texts in thou/thy.
- [ ] Check F-1 register: no contemporary You/Your in any hymn text (per §11 #17).
- [ ] Check F-2 provenance: no "No PDF" / "No AT LITURGY" left in comments or note (§11 #18).
- [ ] Paroemia references (§11 #19): no bare abbreviation that collides with
      another book (e.g. `Ez`); full name or an existing unambiguous
      `SCRIPTURE_BOOK_ID` form only.

**Menaion §2A:**
- [ ] Calendar section complete
- [ ] Service rank — all flags present
- [ ] OCA vs St. Sergius check documented
- [ ] Troparion + kontakion_ode6 (+ KONTAKION_ODE3: ABSENT if single)
- [ ] LIC stichera ×3 with tones
- [ ] STICHERA_GLORY: null or text
- [ ] LIC_THEOTOKION: null or text
- [ ] VESPERS_PROKEIMENON: ABSENT (§2A) or text
- [ ] VESPERS_PAROEMIAS: ABSENT (§2A)
- [ ] VESPERS_APOSTICHA: APOSTICHA_SOURCE: Octoechos (§2A)
- [ ] MATINS_APOSTICHA: ABSENT (§2A, Octoechos governs)
- [ ] FEAST_EPISTLE: null | FEAST_GOSPEL: null
- [ ] COMMUNION_VERSE
- [ ] NOTES (never blank)

**Add for §2E (Polyeleos):** all 3 paroemias, litya flag, matins gospel, beatitudes,
prokeimenon, alleluia, matins aposticha (or NOT YET ENCODED with source ref).
If has_litya: true AND Menaion prints Litya stichera → encode litya_stichera[],
litya_glory, litya_both_now. If has_litya: true but no dedicated stichera in
PDF → litya_stichera: [] (empty array) with note.

**Add for §2F (Vigil):** all §2E fields + litya fields. Most Vigil PDFs print
dedicated Litiya stichera, Glory, and Both now — but not all. Read the PDF:

- `litya_stichera: []` — empty array if PDF prints no dedicated Menaion stichera
  (PDF may say only "At the Litiya, the Sticheron of the temple")
- `litya_glory: null` — if PDF prints no Glory sticheron at the Litiya
- `litya_both_now: null` — if PDF prints no Both now at the Litiya

`null` is valid for `litya_glory` and `litya_both_now` at any rank when the PDF
does not print those texts. The assembler's `if (menaionEntry.litya_glory)` check
silently skips the render block — correct behavior, no placeholder rendered.

Confirmed case: 05-27A.pdf (John the Russian, §2F) — no dedicated Litiya stichera,
Glory, or Both now in PDF. Only "At the Litiya, the Sticheron of the temple."

**Pentecostarion weekday afterfeast:**
- [ ] Structural note and PDF boundary documented
- [ ] All flags present (menaion_set_aside through heavenly_king_omitted)
- [ ] Troparion + hours_kontakion (single) OR kontakion_ode6 + kontakion_ode3 (two kontakia) + ABSENT notes
- [ ] LIC stichera (or ABSENT with reason for Apodosis)
- [ ] Stichera Glory + LIC theotokion
- [ ] Vespers prokeimenon (or Alleluia-replaces noted)
- [ ] Vespers aposticha ×3 + glory
- [ ] Matins aposticha ×3 + glory (or NOT YET ENCODED with source ref)
- [ ] Beatitudes source + troparia ×6
- [ ] All liturgy propers
- [ ] NOTES

---

*This document is the single encoding authority for the Orthodox Hours Tool.
It supersedes all prior encoding rule documents and addenda.
Project notes (project_notes_vX.X.X.md) govern session workflow and backlog;
this document governs what is captured and how.*
