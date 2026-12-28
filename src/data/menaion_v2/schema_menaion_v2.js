// src/data/menaion_v2/schema_menaion_v2.js
// ─────────────────────────────────────────────────────────────────────────────
// Menaion V2 — THE SINGLE CONTRACT (menaion_v2_spec.md §7).
//
// Three consumers key off this one module and nothing else:
//   • tools/validate_menaion_v2.mjs        — the §7.4 drift gate
//   • src/data/menaion_v2/presentation.js + the V2 browser — §8.1 rendering
//   • tools/validate_viewer_coverage.mjs   — §7.7 coverage gate (schema ⋈ registry)
//
// Data cannot exist outside this contract (vocabulary guard, §7.4), and nothing
// inside it can be invisible (coverage gate + generic fallback rendering). To add
// a genuinely new field: add it HERE deliberately — that deliberate edit IS the
// gate — and the coverage gate will demand a registry entry (or an explicit
// hidden-with-reason) in the same session.
//
// GOVERNING PRINCIPLE (§2.2): Menaion V2 captures everything its source prints
// for a date. Rank governs what the ASSEMBLER selects; it never governs what the
// ENCODER captures. This supersedes encoding_rule_v2.md §6.
//
// SCOPE TAGS (§2.12): every structural claim below is tagged.
//   [A-attested]              confirmed against the 37 August files
//   [expected month-invariant] believed general; verified in one month only
//   [month-specific]          demoted; holds for the named months only
//   [unattested]             asserted from general knowledge — DO NOT BUILD ON
// Demotion is a normal commit, in the same change as the data revealing it.
// ─────────────────────────────────────────────────────────────────────────────

export const SPEC_REV = 2;

export const MONTHS = ['01','02','03','04','05','06','07','08','09','10','11','12'];

// ── Commemoration kinds (§5.2) ───────────────────────────────────────────────
// 'afterfeast' and 'forefeast' [A-attested]: the source prints them as titled
// peer bodies of propers inside the daily file (AFTERFEAST OF THE DORMITION),
// and its hymn headings name them ("Troparion of the forefeast").
// 'feast' and 'apodosis' [unattested] — confirmed or dropped at close reading.
// NOTE: 'temple' is deliberately NOT a kind. The Litiya temple sticheron is not
// Menaion content (§5.4); only its rubric is stored.
export const COMMEMORATION_KINDS = [
  'saint', 'forefeast', 'feast', 'afterfeast', 'apodosis',
  // A FILE FOR THE READING VIEW ONLY (encoding_rule_v2.md 1.9; ruled by Bill 26 and 27 Dec
  // 2026): an Akathist (01-01A), the Royal Hours (01-05A, 12-24A), Great Compline (12-25A). It
  // is none of the tool's services: no rank, no Fekula section, a null name; its text is the
  // part `office`. `servicesOf` and `servicesOn` never give it; `allServicesOf` does.
  'office',
];

// ── Rank (§9) ────────────────────────────────────────────────────────────────
// The vocabulary ONLY. Rank determination is encoding_rule_v2.md §1.1's ordered
// waterfall, read live, applied by a human against the day's rubric.
// THE GATE DOES NOT ADJUDICATE RANK — deriving rank from section presence and
// then checking section presence against rank is circular (§9).
export const RANKS = [
  'great_feast', 'vigil', 'polyeleos', 'doxology', 'six_stichera', 'simple',
];

// ── Services (§5) ────────────────────────────────────────────────────────────
// File counts across the 37 August files, for scope:
//   liturgy 37 · matins 36 · vespers 27 · great_vespers 10 · little_vespers 8
//   compline 2 (08-05, 08-07 — Transfiguration cycle only)
export const SERVICES = [
  'little_vespers', 'great_vespers', 'vespers', 'compline', 'matins', 'liturgy',
  // 01-06 (ruled by Bill, 27 Dec 2026): THE GREAT BLESSING OF WATERS, printed in full between
  // the Vespers of the feast and Great Compline. A part of its own, for the reading view; no
  // service of the tool uses it.
  'blessing_of_waters',
  // The whole text of an entry of kind `office` (1.9), in print order, divided at the file's
  // own headings.
  'office',
];

// ── Canon odes (§5.6) ────────────────────────────────────────────────────────
// [A-attested] All 37 August files print I, III, IV, V, VI, VII, VIII, IX.
// Ode II appears in NONE of them.
// Ode 2 is nonetheless declared OPTIONAL rather than removed: the Menaion prints
// it in Lenten-period canons — a claim tagged [unattested] and held only until a
// Lenten month is scanned. This is deliberately NOT a copy of the Octoechos
// CANON_ODES constant. August alone would justify copying it, which is precisely
// why copying it would have been the error (PRIME DIRECTIVE, applied cross-book).
export const CANON_ODES = [1, 2, 3, 4, 5, 6, 7, 8, 9];
export const CANON_ODES_OPTIONAL = [2];

// ── Item-label vocabulary (§7.1) ─────────────────────────────────────────────
// Labels COMPOUND: an item's `label` is a string from this list OR an array of
// them, in the source's printed order. Extended only on attestation, never by
// inference.
export const LABELS = [
  'plain', 'martyrs', 'glory', 'both_now', 'theotokion', 'stavrotheotokion',
  'of_the_feast', 'forefeast', 'afterfeast', 'for_the_reposed', 'refrain',
  // Attested 15 Aug 2026: Angels.pdf prints `Trinitarion:` on four canon
  // items (Odes VII ×2 and VIII) — the first file to label items so.
  // Extended on attestation, never by inference (§7.1).
  'trinitarion',
  // Attested 14 Nov 2026, 11-21.pdf: Ode IX prints RUBRICS inside the ode, between
  // its refrains and troparia. A rubric in an item list is labeled as one.
  'rubric',
  // Attested 27 Dec 2026, 01-06.pdf: a line a named speaker says in a rite ("Priest:",
  // "Deacon:", "Choir:", "People:"), or a prayer printed in it. The speaker, where one is
  // printed, is the node's inline `sourceLabel`. Stored as printed; never matched or pointed.
  'dialogue',
  // Attested 27 Dec 2026, 01-05A.pdf: a psalm, or a portion of one, printed in full in an office.
  // Stored as printed; never matched or pointed.
  'psalm',
];

// ── Typed closers (§5.8) ─────────────────────────────────────────────────────
// The `type` records what the source labels the hymn; it is NEVER flattened into
// a field name. Evidence (§1.7 label scan, all 37 files): the source prints
//   "Glory ..., Both now ..., Theotokion"        (36 in Matins alone)
//   "Both now ..., Theotokion"                   (5)
//   "Both now ..., of the feast"                 (9)
//   "Glory ..., Both now ..., in the same melody" (10)
//   bare "Both now ..."                          (4)
// — different labels on ONE structural slot. `sourceLabel` stores the label
// verbatim; `type` is the normalized form.
export const CLOSER_TYPES = [
  'theotokion', 'stavrotheotokion', 'dogmatic_theotokion',
  'of_the_feast', 'in_the_same_melody', 'plain',
  // The General Menaion declines to fix the type, because it depends on the day
  // the general service is used (Wed/Fri take the Stavrotheotokion). 80
  // instances across 21 of the 26 files — pervasive, not marginal. Storing a
  // concrete type here would invent a decision Fekula makes at assembly.
  'theotokion_or_stavrotheotokion',
];

// ── Pointing (§2.5; encoding_rule_v2.md §3) ──────────────────────────────────
// Tier 1: no markers (prose).
// Tier 2: St. Sergius `*` + exactly one `**`; never `|` or `//`; no `[`.
// Tier 3: OCA dialect `|` + exactly one `//` + `[brackets]`; director: true.
// [A-attested] All 37 August files are St. Sergius dialect: 7,051 `*`, 643 `**`,
// zero `|`, zero `//`. Tier 3 is DEFINED but NOT PRODUCED in August (§2.9, R-2).
// Marker consistency is checked PER `spec_mel` SUB-GROUP, never across a whole
// array — one array may legitimately mix tiers (encoding_rule_v2.md §3.2).
export const TIERS = [1, 2, 3];
export const DIALECTS = ['sergius', 'oca'];

// ── Absence (§2.10, §7.3) ────────────────────────────────────────────────────
// Every source-conditional field is a text node OR an absence node. A missing
// key is a hard-fail — absence is declared, never inferred.
//
// `not_yet_encoded` is DELIBERATELY ABSENT from this vocabulary. It would
// reintroduce exactly the silence the mechanism exists to remove. Work in
// progress is expressed by not claiming the section in `_encoded`.
export const ABSENCE_REASONS = [
  'not_printed_in_source',        // the book prints nothing here. Settled.
  'source_unavailable',           // we lack the page. Revisitable — delivery gap.
  'no_daily_source',              // the source produces no file at all — 08-23. Closed.
  'governed_by_octoechos',
  'governed_by_pentecostarion',
  'other_book',                   // named-but-not-printed (§6.3); names the book
  'source_illegible',
];

// `src {file, locus}` is required only where a locus can exist.
export const ABSENCE_REASONS_REQUIRING_SRC = [
  'source_illegible',
];
export const ABSENCE_REASONS_REQUIRING_BOOK = [
  'other_book', 'governed_by_octoechos', 'governed_by_pentecostarion',
];

// ── Absence verification basis (§7.3a) ───────────────────────────────────────
// This is what keeps "full capture" honest. A capture that records "nothing
// printed here" identically whether the encoder ran a heading scan or read the
// page is not complete — it merely looks complete, and re-scanning it reproduces
// the gap. Since re-derivation runs against the capture rather than the PDF
// (§2.12a), the capture must carry its own confidence.
export const ABSENCE_BASIS = [
  'close_reading',   // encoder read the relevant span. Default for encoded dates.
  'heading_scan',    // PROVISIONAL — gate reports these as an outstanding worklist
  'physical_book',   // checked against the printed book, beyond the PDF
  'structural',      // no source file exists at all (no_daily_source)
];

// ── Source files (§7.1) ──────────────────────────────────────────────────────
// Every text node's src.file must come from this list. Extended deliberately as
// sources are inventoried. Note 08-23 is ABSENT and permanently so (§1.2).
const AUGUST_DATES = [
  '08-01','08-01A','08-02','08-03','08-03A','08-04','08-05','08-06','08-07',
  '08-08','08-08A','08-09','08-10','08-11','08-12','08-13','08-14','08-15',
  '08-16','08-17','08-18','08-18A','08-19','08-20','08-21','08-22',
  /* 08-23 does not exist — §1.2, permanent */
  '08-24','08-25','08-26','08-26A','08-27','08-28','08-28A','08-29','08-30',
  '08-30A','08-31',
];
// November — the 36 files delivered 14 Nov 2026, enumerated FROM THE FOLDER.
// `11-1A` is the folder's own name for the 11-01 variant (no leading zero).
const NOVEMBER_DATES = [
  '11-01','11-1A','11-02','11-03','11-04','11-05','11-06','11-07','11-08','11-09',
  '11-09A','11-09B','11-10','11-11','11-12','11-13','11-14','11-14A','11-15','11-16',
  '11-17','11-18','11-19','11-20','11-21','11-22','11-23','11-24','11-25','11-26',
  '11-26A','11-27','11-27A','11-28','11-29','11-30',
];
// September and October — enumerated FROM THE FOLDER listing of 14 Nov 2026, when
// the overlap dates were encoded (menaion_v2_wirein_spec.md 5). There is no
// 09-12.pdf; 09-22B does not exist (the folder has 09-22, 09-22A, 09-22C).
const SEPTEMBER_DATES = [
  '09-01','09-02','09-03','09-03A','09-04','09-04A','09-05','09-05A','09-06','09-07',
  '09-08','09-08A','09-09','09-10','09-11','09-13','09-14','09-15','09-16','09-17',
  '09-18','09-19','09-19A','09-20','09-21','09-22','09-22A','09-22C','09-23','09-24',
  '09-25','09-25A','09-26','09-27','09-28','09-28A','09-29','09-30','09-30A',
];
const OCTOBER_DATES = [
  '10-01','10-01A','10-02','10-03','10-04','10-04A','10-05','10-05A','10-06','10-07',
  '10-08','10-09','10-10','10-10A','10-10B','10-11','10-11A','10-11B','10-12','10-12A',
  '10-13','10-13A','10-14','10-15','10-16','10-17','10-18','10-19','10-19A','10-20',
  '10-21','10-22','10-22A','10-23','10-24','10-24A','10-25','10-25A','10-26','10-27',
  '10-27A','10-28','10-28A','10-28B','10-28C','10-28D','10-29','10-30','10-31',
];
// December — the 46 files in the folder on Bill's computer, enumerated FROM THE
// FOLDER listing of 15 Nov 2026. There is no 12-12A or 12-12B: the folder has 12-12 and 12-12C.
// RULED 24 Dec 2026 (Bill): 12-24A (the Royal Hours) and 12-25A (Great Compline shortened for
// parish usage) are LEFT OUT of the capture; the tool has neither service. They stay listed
// here because they are files of the source.
const DECEMBER_DATES = [
  '12-01','12-01A','12-02','12-02A','12-03','12-04','12-05','12-06','12-07','12-08',
  '12-09','12-09A','12-10','12-10A','12-11','12-11A','12-11B','12-12','12-12C','12-13',
  '12-14','12-15','12-16','12-17','12-18','12-18A','12-18B','12-19','12-20','12-20A',
  '12-21','12-21A','12-22','12-23','12-23A','12-24','12-24A','12-25','12-25A','12-26',
  '12-26A','12-27','12-28','12-29','12-30','12-31',
];
// January: enumerated from the folder listing of 26 Dec 2026 (44 files).
const JANUARY_DATES = [
  '01-01', '01-01A', '01-02', '01-02A', '01-03', '01-04', '01-05', '01-05A', '01-06', '01-07', '01-08',
  '01-08A', '01-09', '01-09A', '01-10', '01-10A', '01-11', '01-12', '01-12A', '01-13', '01-14', '01-15',
  '01-16', '01-17', '01-18', '01-19', '01-19A', '01-20', '01-21', '01-21A', '01-21B', '01-22', '01-22A',
  '01-23', '01-24', '01-24A', '01-25', '01-26', '01-27', '01-28', '01-28A', '01-29', '01-30', '01-31',
];
export const SOURCE_FILES = [...AUGUST_DATES, ...SEPTEMBER_DATES, ...OCTOBER_DATES, ...NOVEMBER_DATES, ...DECEMBER_DATES, ...JANUARY_DATES].map(d => `${d}.pdf`);

// Real page counts of the DAILY files that are encoded. The page-coverage
// tripwire (7.4) runs on daily entries exactly as on the General Menaion: every
// page of a claimed file must be cited by at least one locus. Written by
// tools/encoding/menaion_v2/build_month.py from the PDFs themselves.
export const DAILY_PAGE_COUNTS = {
  '01-01.pdf': 24, '01-01A.pdf': 12, '01-02.pdf': 27, '01-02A.pdf': 19, '01-03.pdf': 21, '01-04.pdf': 22, '01-05.pdf': 19, '01-06.pdf': 36, '01-07.pdf': 20,
  '09-05.pdf': 9, '09-05A.pdf': 19, '09-06.pdf': 15, '09-07.pdf': 15, '09-08.pdf': 20, '09-08A.pdf': 16, '09-27.pdf': 6, '10-04.pdf': 8, '10-04A.pdf': 6,
  '11-14.pdf': 14, '11-14A.pdf': 16, '11-15.pdf': 10,
  '11-16.pdf': 16, '11-17.pdf': 10, '11-18.pdf': 11, '11-19.pdf': 10,
  '11-20.pdf': 21, '11-21.pdf': 22, '11-22.pdf': 16, '11-23.pdf': 18, '11-24.pdf': 22, '11-25.pdf': 22, '11-26.pdf': 6, '11-26A.pdf': 16, '11-27.pdf': 14, '11-27A.pdf': 16, '11-28.pdf': 14, '11-29.pdf': 12, '11-30.pdf': 27,
  '12-01.pdf': 5, '12-01A.pdf': 7, '12-02.pdf': 7, '12-02A.pdf': 8, '12-03.pdf': 6, '12-04.pdf': 13, '12-05.pdf': 21, '12-06.pdf': 25,
  '12-07.pdf': 7, '12-08.pdf': 7, '12-09.pdf': 13, '12-09A.pdf': 17,
  '12-10.pdf': 9, '12-10A.pdf': 19, '12-11.pdf': 8, '12-11A.pdf': 7, '12-11B.pdf': 15, '12-12.pdf': 10, '12-12C.pdf': 17,
  '12-13.pdf': 17, '12-14.pdf': 6, '12-15.pdf': 12,
  '12-16.pdf': 5, '12-17.pdf': 12, '12-18.pdf': 7, '12-18A.pdf': 11, '12-18B.pdf': 23,
  '12-19.pdf': 6, '12-20.pdf': 20, '12-20A.pdf': 21, '12-21.pdf': 27, '12-21A.pdf': 14, '12-22.pdf': 20, '12-23.pdf': 18, '12-23A.pdf': 26, '12-24.pdf': 16, '12-25.pdf': 27, '12-26.pdf': 21, '12-26A.pdf': 15, '12-27.pdf': 21, '12-28.pdf': 15, '12-29.pdf': 18, '12-30.pdf': 20, '12-31.pdf': 3,
};
// ── The General Menaion (§6.2) — enumerated FROM THE FOLDER ─────────────────
// Never from encoding_rule_v2.md §2.1's prose, which is wrong in three ways:
// it names a "Venerable.pdf" that does not exist (the file is Monastic.pdf),
// and it gives the placeholder as "(Name) / (N.)" when the printed token is
// PLACEHOLDER TOKENS — corpus-wide, case-sensitive, all 26 files:
//   `(name)` 445 · `(names)` 31 · `(Names)` 2 · `(N.)` 0 · `(NAME)` 0.
// An earlier scan looked only for the SINGULAR token and concluded that the
// plural and collective files "carry no placeholder at all". They do: eight of
// them print `(names)`, and Heirarchs prints `(Names)` with a capital. The
// encoded data was never wrong — verbatim storage kept every token — but the
// RULE was, and a daily fallback to Martyrs would have had a placeholder with
// nothing declared to fill it. Falsified Octoechos-import rule #9.
const S_DIFF = (all, some) => all.filter(x => !some.includes(x));

export const GENERAL_TYPES = [
  'Angels', 'Apostle', 'Apostles', 'Cross', 'Fools', 'Heirarch', 'Heirarchs',
  'Heiromartyrs', 'HieroConfessor', 'Hieromartyr', 'Holy Fathers', 'Martyr',
  'Martyress', 'Martyresses', 'Martyrs', 'Monastic', 'MonasticMartyr',
  'MonasticMartyrs', 'Monastics', 'Nun', 'NunMartyr', 'Nuns', 'Prophet',
  'St John Baptist', 'Theotokos', 'Unmercenaries',
];
export const GENERAL_MENAION_FILES = GENERAL_TYPES.map(x => `${x}.pdf`);

// Four of the 26 are not saint TYPES at all — they are general services to a
// specific subject. The table keys by both axes (§6.2).
export const GENERAL_SUBJECTS = ['Cross', 'Holy Fathers', 'St John Baptist', 'Theotokos'];

// The 21 files that print a placeholder of ANY form. `name_substituted` is
// EXPECTED on a fallback drawn from one of these and FORBIDDEN on one drawn
// from the other five. Measured per file, not inferred from singular/plural:
// `Apostles` is plural and prints none, while `Nuns` is plural and prints both
// `(name)` (2) and `(names)` (1).
export const GENERAL_TAKES_NAME = [
  'Angels', 'Apostle', 'Fools', 'Heirarch', 'Heirarchs', 'Heiromartyrs',
  'HieroConfessor', 'Hieromartyr', 'Martyr', 'Martyress', 'Martyresses',
  'Martyrs', 'Monastic', 'MonasticMartyr', 'MonasticMartyrs', 'Monastics',
  'Nun', 'NunMartyr', 'Nuns', 'Prophet', 'Unmercenaries',
];
// The five that print none: Apostles, Cross, Holy Fathers, St John Baptist,
// Theotokos. Four are the subject files; `Apostles` is a genuine plural that
// names nobody.
export const GENERAL_NO_PLACEHOLDER =
  S_DIFF(GENERAL_TYPES, GENERAL_TAKES_NAME);

// Verbatim, case-sensitive. Stored unsubstituted in the table itself (§6.2);
// substitution happens only in the daily copy that falls back here.
export const NAME_PLACEHOLDERS = ['(name)', '(names)', '(Names)'];

// Real page counts, read off the 26 PDFs. The page-coverage tripwire (§7.4)
// hard-fails any claimed file with a page no `src.locus` cites. This is the
// check that would have caught Martyr.pdf pp.3-4 — a whole Vespers half,
// missing, with `order` naming exactly the keys that WERE present and every
// other gate green. A coverage gate proves fields are registered; only this
// proves the pages were read.
export const GENERAL_PAGE_COUNTS = {
  'Angels': 16, 'Apostle': 14, 'Apostles': 14, 'Cross': 15, 'Fools': 15,
  'Heirarch': 16, 'Heirarchs': 14, 'Heiromartyrs': 14, 'HieroConfessor': 14,
  'Hieromartyr': 14, 'Holy Fathers': 12, 'Martyr': 15, 'Martyress': 14,
  'Martyresses': 15, 'Martyrs': 14, 'Monastic': 15, 'MonasticMartyr': 16,
  'MonasticMartyrs': 15, 'Monastics': 14, 'Nun': 14, 'NunMartyr': 15,
  'Nuns': 16, 'Prophet': 14, 'St John Baptist': 18, 'Theotokos': 16,
  'Unmercenaries': 14,
};

// ── The universal text node (§5.1) ───────────────────────────────────────────
// `src` (with BOTH file and locus) and `tier` are MANDATORY on every text node.
// Absence of a tier is a hard-fail, not "unpointed".
export const TEXT_NODE = {
  required: ['text', 'tier', 'src'],
  optional: [
    'sourceLabel',       // the source's own label where it differs from ours
    'spec_mel',          // Spec. Mel. label, verbatim per print site
    'director',          // Tier-3 only (encoding_rule_v2.md §3.5)
    'repeat',            // "(Twice)" device → exactly 2 (§2.8)
    'incipit_ref',       // incipit device → path of referent; gate prefix-checks
    'refrain',
    'label',             // string or array from LABELS
    'type',              // typed closers: from CLOSER_TYPES
    'tone',
    'dialect',           // from DIALECTS; default 'sergius'
    'provenance_note',
    'when',              // a movable Sunday the page divides by date (12-18B): [from, to] 'MM-DD', the dates this hymn is appointed for, read off the page's own "If this Sunday falls ..." note (encoding_rule_v2.md 1.7)
    'repeat_when',       // { times, when: [from, to], printed }: a repeat the page appoints on some dates only ("Twice, if the Sunday falleth before December 20th")
    'homoglyph_log',     // [{from, to, count}] — August is clean (§1.3)
    'composer',          // [A-attested] "The composition of Joseph|Cosmas of Maiuma"
    'acrostic',
    'saint',             // which commemoration, where a section interleaves two
    'name_substituted',  // {placeholder, value} — General Menaion (§6.2)
    'verified_sites',    // R-1 multi-site verification record. Entries are
                         // { locus, tone?, repeat? } — NOT bare strings.
                         // `repeat` joins `tone` for the same reason and on the
                         // same evidence: Unmercenaries.pdf prints one troparion
                         // text at four sites, and ONLY the God-is-the-Lord site
                         // (p5) carries "(Twice)". A device is a per-site fact
                         // exactly as a declared tone is; a top-level `repeat`
                         // would assert the device at three sites that do not
                         // print it. Martyr.pdf prints
                         // one troparion text at TWO DECLARED TONES (III at
                         // Matins, IV at Liturgy). Bill's ruling: stay true to
                         // the text, keep ONE field, and record the tone PER
                         // SITE. A single top-level `tone` would have had to
                         // pick one and silently discard the other.
    'label_inline',      // TRUE where the source runs `sourceLabel` INTO the text on
                         // one line ("Stavrotheotokion: The unblemished ewe-lamb …")
                         // rather than printing it on its own line ("Glory ..., Both
                         // now ..., Theotokion, in Tone VIII:" then the hymn beneath).
                         // The book does BOTH, deliberately; without this the reading
                         // view has to guess at a typographic fact the source states.
  ],
};

// ── Derived citations (§2.11, R-4 as ruled) ─────────────────────────────────
// The General Menaion prints its three Vespers lessons with NO verse reference —
// 26 such headings across the 26 files, against 83 that do carry one. Bill's
// ruling: derive the citation by matching the printed text against the corpus.
//
// A derived citation is stored ONLY if it ROUND-TRIPS: the candidate range is
// pulled back out of public/bible and compared against the printed text as a
// whole. This guard is not optional and not a nicety. A naive similarity match
// returns a confident citation for ANY prose — the first pass of this matcher
// stamped "Wisdom of Solomon 4:2-7:19" onto a Tier-1 HYMN. Real readings
// reconstruct at 0.89-0.93; that hymn reconstructed at 0.20 and is refused.
//
// Below threshold: NO citation is stored and the field takes an absence node.
// Never a guess.
export const DERIVED_CITATION_FLOOR = 0.72;
export const DERIVED_NODE = {
  required: ['method', 'reconstruction'],   // e.g. { method: 'corpus-match', reconstruction: 0.92 }
};

// An absence node stands wherever a text node may. Mutually exclusive with `text`.
export const ABSENCE_NODE = {
  required: ['absent', 'reason', 'basis'],
  optional: ['src', 'book', 'note'],
};

// ── Reading citations (§2.11, R-4) ───────────────────────────────────────────
// The scripture tool owns reading TEXT. The Menaion stores the citation only.
// Both forms are required: the source's citation formats vary across files
// ("§ 320 (HEB. 9: 1-7)", "§330 (11 :33-40)", "(MT. 5:14-19)"), so the verbatim
// string preserves the print site and the normalized form is resolvable.
// Where a citation COMES FROM is provenance, exactly as `basis` is for absence.
// Three sources, and the viewer/gate must be able to tell them apart:
//   printed    — the source prints the reference. Trusted.
//   derived    — matched against public/bible and ROUND-TRIP VERIFIED (§2.11).
//   identified — a human recognised the passage where derivation REFUSED,
//                because the Menaion's translation diverges from the corpus.
//                Carries no reconstruction score and must never be presented as
//                if it were verified.
export const CITATION_BASIS = ['printed', 'derived', 'identified'];

// ── A PRINTED citation that does not match the PRINTED body (§2.11, R-4) ─────
// Unmercenaries.pdf p13 prints `THE EPISTLE TO THE ROMANS. (12:4-5, 15-21)` over
// a body that is 1 Corinthians 12:27-31, 13:1-8 — measured against public/bible
// at 0.944 for 1 Corinthians and 0.262 for Romans 12:4-21. The book names the
// wrong epistle.
//
// This is NOT any of the three CITATION_BASIS values, and that is the point.
// `printed` means the reference is trusted; `derived` and `identified` describe
// a reference WE supplied where the source gave none. Here the source gave one
// and it is wrong, so:
//
//   - `citation_verbatim` still stores what the page prints. Verbatim discipline
//     is not suspended because the page is mistaken.
//   - `citation` is OMITTED. Under R-4 the stored citation IS the link the
//     reader follows, and resolving this one would send a reader to Romans 12
//     to read text the Menaion does not print. That is worse than the
//     translation-divergence risk §2.11 already accepts: a different book, not
//     different wording.
//   - `citation_disputed` carries the measurement, so the claim is falsifiable
//     rather than a remembered caveat, and the gate reports it as a FINDING for
//     Bill — never auto-resolved, never silently corrected.
//
// A reading carrying `citation_disputed` satisfies the "identifies no passage"
// check: the dispute IS the declaration (§2.10 — absence is declared, never
// inferred). Reading the page and recording that its reference is unusable is a
// complete act of encoding; leaving the field silent would not be.
export const CITATION_DISPUTED = {
  required: ['printed_as', 'body_is', 'reconstruction', 'note'],
  optional: ['printed_reconstruction'],
};

export const READING_NODE = {
  required: ['heading'],
  // `citation_verbatim` is required only where the source PRINTS a reference.
  // The General Menaion's Vespers lessons print none; those carry `derived`
  // instead, and the gate re-runs the reconstruction rather than trusting it.
  optional: ['src', 'citation_verbatim', 'citation', 'citation_basis', 'derived',
             'citation_disputed', 'note', 'provenance_note'],
  citation: { required: ['book', 'chapter', 'verses'], optional: ['pericope_number'] },
};

// ── Field kinds (§7.1) ───────────────────────────────────────────────────────
export const FIELD_KINDS = [
  'rubric', 'text', 'closer', 'text_array', 'labeled_items', 'sessional_sets',
  'canon', 'canons', 'after_ode', 'prokeimenon', 'alleluia', 'reading',
  'readings', 'praises', 'aposticha', 'beatitudes', 'litiya', 'group',
  'sessional_slot',   // A-2: a positional list of labeled items
];

// ── Claim vocabulary (§4) ────────────────────────────────────────────────────
// Claims are per-commemoration-per-service: `c0.great_vespers`, never a bare
// `great_vespers`. A date-level claim could not distinguish c0's Great Vespers
// from c1's, which is the entire point of the commemoration axis (§5.2).
export const CLAIMABLE = ['identity', ...SERVICES];
export const CLAIM_RE = /^c(\d+)\.(identity|little_vespers|great_vespers|vespers|compline|matins|liturgy|blessing_of_waters|office)$/;

// ── Canon contract (§7.6) ────────────────────────────────────────────────────
// One shape. Per ode: `irmos` (full text node OR incipit_ref device) plus a
// non-empty array of labeled items. WHICH labels appear and HOW MANY items is a
// per-ode SOURCE FACT — the gate checks label validity and non-emptiness, never
// a census (§7.5).
// `composer` and `acrostic` are independent and both optional; the Octoechos
// found all four combinations.
// Octoechos "Shape A" (three sub-canons per ode) has NO Menaion analogue and is
// not carried — it is a resurrectional-cycle shape.
export const CANON = {
  known: ['title', 'composer', 'acrostic', 'tone', 'condition', 'heading_rubric', 'odes'],
  required: ['odes'],
  odeKeys: CANON_ODES,
  odeOptional: CANON_ODES_OPTIONAL,
  // preface / closing / katavasia_rubric: 11-21 (Ode IX refrains and choir rubrics; the
  // rubric after the first katavasia).
  ode: { required: ['irmos', 'items'], optional: ['katavasia', 'theotokion', 'preface', 'closing', 'katavasia_rubric'] },
};

// ── Vocabulary guards (§7.4) ─────────────────────────────────────────────────
// "Data cannot exist outside this contract" is a CHECK, not a slogan. Revision 1
// asserted it without one.
export const MONTH_TOP = {
  dateKey: /^(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/,
  date: { known: ['_encoded', 'commemorations'], required: ['_encoded', 'commemorations'] },
};

export const ENTRY_TOP = {
  known: [
    'kind', 'title', 'feast_ref', 'day_of', 'rank', 'fekula_section',
    'oca_primary', 'source_file', 'note',
    'movable',                   // HAND-ENTERED (Q-0019, ruled 24 Dec 2026): a MOVABLE SUNDAY printed in the Menaion. { from, to: 'MM-DD' (the window, inclusive), weekday: 0 }. Stored under the date the book prints it; served only on the day of its weekday inside the window, and first there. Such a service has rank null.
    'carries_saint',             // HAND-ENTERED (ruled by Bill, 26 Dec 2026): a FEAST day that carries a saint in ONE printed service (01-01: the Circumcision and St. Basil). The saint's name as the hymns are tagged. Every hymn is tagged `feast` or the saint, and the feast logic honors the tags instead of taking the whole page as the feast's.
    'kind_when',                 // HAND-ENTERED, a movable Sunday the page divides by date (12-18B): [{ when: [from, to], kind, feast_ref }], the kind the service has on those dates (the forefeast from 20 December).
    'printed_under',             // HAND-ENTERED: the MM-DD the book prints the service under, where the OCA keeps it on another day and it is built into that day (12-12C St. Herman, served 12-13; Q-0018)
    'name',                      // HAND-ENTERED (ruling 12): how the dismissal names the day's saints; null on a feast of the Theotokos or of an icon
    'preface_rubric',            // printed between the title and the first service heading (11-15)
    'appendix',                  // printed after the last service: ordered rubrics and texts (11-20)
    'troparion', 'kontakion', 'ikos',
    // HAND-ENTERED, only where the page prints no troparion or kontakion of its
    // own (an absence node): which General Menaion service supplies them
    // (encoding_rule_v2.md 2.1). { type: a GENERAL_TYPES key, name: what replaces
    // the printed placeholder, basis: why this type }. The text is never copied
    // here; the adapter reads it from general.js and substitutes the name.
    'general_fallback',
    ...SERVICES,
  ],
  required: ['kind', 'title', 'rank', 'source_file'],
};

// Every service object carries `order` — its element keys in PRINTED sequence
// (§5.1). Named fields keep the data addressable for the assembler; `order`
// preserves the page so the reading view reproduces it. Without this, a date
// whose page order differs from the template renders in template order and the
// divergence is invisible. The gate checks `order` names exactly the keys
// present — no more, no fewer.
export const SERVICE_REQUIRES_ORDER = true;

// ── Section rules (§7.5) ─────────────────────────────────────────────────────
// DELIBERATELY THIN. The only counts August attests are section PRESENCE counts,
// not item counts, and the standing rule is: never hard-code a count the source
// varies. Rules are added as close reading attests them.
export const SECTION_RULES = {
  matins: {
    // Surfaced as a FINDING, not a hard-fail: the evidence is one V1 entry
    // (06-29, Matins T4 vs Liturgy T8) and no August attestation either way.
    prokeimenonDiffersFrom: 'liturgy.prokeimenon',
  },
};

// ── Placeholder patterns (§7.4) ──────────────────────────────────────────────
// Seeded from V1's audit.js set plus the Octoechos set.
export const PLACEHOLDER_PATTERNS = [
  /TODO/i,
  /not yet encoded/i,
  /to be encoded/i,
  /pending encoding/i,
  /\[NYE\]/i,
  /\[Menaion sticheron/i,
  /\[stichera not yet/i,
  /\[aposticha stichera not yet/i,
  /Track B/i,
  /Phase 2/i,
  /\[Glory from Menaion[^\]]*\]/i,   // the V1 bracketed-rubric anti-pattern
  /^\s*\.\.\.\s*$/,
];

// ── Registers (§2.3a, §2.9, §7.4) ────────────────────────────────────────────
//   identical — gate requires BYTE-MATCH
//   variant   — gate requires the two texts NOT to byte-match
//   family    — same hymn attested at both, byte-status not pinned; informational
//               only, and MUST be upgraded in the commit that encodes either
//               position. Steady state is zero.
export const RECURRENCE_RELATIONS = ['identical', 'variant', 'family'];

// Recurrence paths may cross books (§10.4). An unqualified path means this book.
export const BOOK_PREFIXES = ['menaion', 'octoechos', 'pentecostarion'];
export const QUALIFIED_PATH_RE = /^(menaion|octoechos|pentecostarion):(.+)$/;

// Anchor grammar (§10.1): `${MM-DD}.c${idx}.${schemaPath}`. Every commemoration
// carries .c0 even when it is the only one, so the grammar has no special case.
export const ANCHOR_RE = /^(\d{2}-\d{2})\.c(\d+)\.(.+)$/;

// ── Extractor hygiene (§1.4, §2.13) ──────────────────────────────────────────
// Overprinted display glyphs are an EXTRACTOR SETTING, not an artifact class:
// pdfplumber's dedupe_chars() takes 527 doubled lines across the 37 files down to
// 3. There is no doubled_glyph_log, no normalizer, no threshold. The pattern
// below is a TRIPWIRE only, in case a future file defeats the tolerance.
export const DOUBLED_RUN_TRIPWIRE = /\b(?:([A-Za-z])\1){3,}/;
export const NON_LATIN_LETTER = /\p{L}/u;          // paired with an a-z test
export const DIGIT_ZERO_AS_O = /\b0\s+[A-Z]/;

// ── Scripture book-name canon (§7.4) ─────────────────────────────────────────
// The high-precision sic checks do not catch a misspelled proper noun —
// "THE EPISTLE TO THE GALATIONS" (Monastic.pdf, Monastics.pdf) slipped past
// them. Reading headings are checked against this list; a near-miss is a
// FINDING, surfaced with the nearest canonical name, never auto-corrected.
export const SCRIPTURE_BOOK_NAMES = [
  'Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth',
  'Kings','Chronicles','Ezra','Nehemiah','Esther','Job','Psalms','Proverbs',
  'Ecclesiastes','Song of Songs','Wisdom of Solomon','Sirach','Isaiah','Jeremiah',
  'Lamentations','Baruch','Ezekiel','Daniel','Hosea','Joel','Amos','Obadiah',
  'Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi',
  'Maccabees','Tobit','Judith','Esdras',
  'Matthew','Mark','Luke','John','Acts','Romans','Corinthians','Galatians',
  'Ephesians','Philippians','Colossians','Thessalonians','Timothy','Titus',
  'Philemon','Hebrews','James','Peter','Jude','Revelation',
];

// ── Translation-register lint (§7.4) ─────────────────────────────────────────
// Carried from validate_entries.mjs Check F, but applied to EVERY text node
// rather than a hand-listed set of 11 field names.
export const REGISTER_MODERN = /\b(You|Your|Yours)\b/;
export const REGISTER_MODERN_LC = /\b(you|your|yours)\b/;
export const REGISTER_ARCHAIC = /\b(thee|thou|thy|thine|ye)\b/i;

// PLURAL ADDRESS. The register lint was built on the Octoechos, whose hymns
// mostly address God, Christ, or the Theotokos in the SINGULAR — where "you"
// really is a modern-register tell against "thou". The General Menaion's plural
// files address the saints in the PLURAL, and in this translation plural address
// legitimately takes "you / your" (singular thou · plural you). Monastics.pdf's
// three LIC stichera fired the lint three times for correct text.
//
// A text carrying a plural vocative is therefore NOT flagged for "you".
// Keyed on plural VOCATIVES plus the unambiguous plural reflexive/pronoun forms.
// A vocative alone was too narrow: "Giving yourselves up entirely to your
// Creator … you were deemed worthy" is plainly plural address and names no
// plural noun at all.
export const REGISTER_PLURAL_ADDRESS =
  /\b(fathers|mothers|ones|saints|martyrs|martyresses|apostles|hierarchs|monastics|nuns|prophets|God-bearers|unmercenaries|children|yourselves|ye)\b/i;

// ── FIELD MANIFEST (§7.2) ────────────────────────────────────────────────────
// Every renderable field path. Paths are COMMEMORATION-GENERIC, using a <c>
// wildcard; presentation.js's registryLookup() resolves a concrete path
// (08-15.c0.great_vespers.lic) onto its generic form. `required` is evaluated
// only when the owning claim appears in `_encoded`. Counts live in SECTION_RULES.
//
// Fields tagged [unattested] exist so the coverage gate can see them. AN ENCODER
// MUST NOT CREATE ONE WITHOUT A PRINT SITE.
export const FIELD_MANIFEST = [
  // ── identity ──────────────────────────────────────────────────────────────
  { path: '<c>.title',          kind: 'text',   service: 'identity', required: true,  tag: 'A-attested', label: 'Commemoration title, verbatim heading' },
  { path: '<c>.note',           kind: 'rubric', service: 'identity', required: false, tag: 'A-attested', label: 'Encoding note' },

  // ── canonical hymns (§2.4, R-1) — one field per (commemoration, hymn type) ─
  { path: '<c>.troparion', kind: 'text', service: 'identity', required: false, tag: 'A-attested',
    label: 'Troparion (canonical; multi-site verified §2.4 — August sites match, median 98.9%)' },
  { path: '<c>.kontakion', kind: 'text', service: 'identity', required: false, tag: 'A-attested',
    label: 'Kontakion (canonical; multi-site verified §2.4)' },
  { path: '<c>.ikos',      kind: 'text', service: 'identity', required: false, tag: 'unattested',
    label: 'Ikos (Tier 1 prose)' },

  // ── little_vespers (§5.3) — 8 of 37 files ─────────────────────────────────
  { path: '<c>.little_vespers.rubric',            kind: 'rubric',      service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV rubric' },
  { path: '<c>.little_vespers.lic',               kind: 'labeled_items', service: 'little_vespers', required: true,  tag: 'A-attested', label: 'LV Lord-I-have-cried stichera' },
  { path: '<c>.little_vespers.lic_verses',        kind: 'text_array',  service: 'little_vespers', required: false, tag: 'unattested', label: 'LV LIC verses' },
  { path: '<c>.little_vespers.lic_glory',         kind: 'text',        service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV LIC Glory, where a Both now Theotokion follows separately (12-05, 12-06)' },
  { path: '<c>.little_vespers.lic_closer',        kind: 'closer',      service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV LIC closer — typed (§5.8)' },
  { path: '<c>.little_vespers.aposticha_rubric',  kind: 'rubric',      service: 'little_vespers', required: false, tag: 'A-attested', label: '"On the Aposticha, these Stichera" (5 instances)' },
  { path: '<c>.little_vespers.aposticha',         kind: 'aposticha',   service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV aposticha' },
  { path: '<c>.little_vespers.aposticha_glory',         kind: 'text',        service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV aposticha Glory, where a Both now is printed apart (12-10A)' },
  { path: '<c>.little_vespers.aposticha_closer',  kind: 'closer',      service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV aposticha closer — typed' },
  { path: '<c>.little_vespers.dismissal_troparion', kind: 'text',      service: 'little_vespers', required: false, tag: 'A-attested', label: 'LV dismissal troparion' },
  { path: '<c>.little_vespers.closing_rubric',    kind: 'rubric',      service: 'little_vespers', required: false, tag: 'unattested', label: 'LV closing rubric' },

  // ── great_vespers / vespers (§5.4) — same shape ───────────────────────────
  ...['great_vespers', 'vespers'].flatMap(sv => [
    { path: `<c>.${sv}.rubric`,            kind: 'rubric',        service: sv, required: false, tag: 'A-attested', label: 'Rubric' },
    { path: `<c>.${sv}.lic`,               kind: 'labeled_items', service: sv, required: true,  tag: 'A-attested', label: 'At "Lord, I have cried" — stichera' },
    { path: `<c>.${sv}.lic_verses`,        kind: 'text_array',    service: sv, required: false, tag: 'unattested', label: 'LIC verses' },
    { path: `<c>.${sv}.lic_glory`,         kind: 'text',          service: sv, required: false, tag: 'A-attested', label: 'LIC Glory / doxasticon' },
    { path: `<c>.${sv}.lic_closer`,        kind: 'closer',        service: sv, required: false, tag: 'A-attested', label: 'LIC closer — typed (§5.8)' },
    { path: `<c>.${sv}.entrance_rubric`,   kind: 'rubric',        service: sv, required: false, tag: 'A-attested', label: '"Entrance. Prokeimenon of the day. Three Lessons" (11 instances)' },
    { path: `<c>.${sv}.prokeimenon`,       kind: 'prokeimenon',   service: sv, required: false, tag: 'unattested', label: 'Vespers prokeimenon' },
    { path: `<c>.${sv}.readings`,          kind: 'readings',      service: sv, required: false, tag: 'A-attested', label: 'Paremias — citation + link only (§2.11, R-4)' },
    { path: `<c>.${sv}.litiya`,            kind: 'litiya',        service: sv, required: false, tag: 'A-attested', label: 'Litiya (9 files)' },
    { path: `<c>.${sv}.aposticha_rubric`,  kind: 'rubric',        service: sv, required: false, tag: 'A-attested', label: '"On the Aposticha, these Stichera"' },
    { path: `<c>.${sv}.aposticha`,         kind: 'aposticha',     service: sv, required: false, tag: 'A-attested', label: 'Aposticha' },
    { path: `<c>.${sv}.aposticha_glory`,   kind: 'text',          service: sv, required: false, tag: 'A-attested', label: 'Aposticha Glory' },
    { path: `<c>.${sv}.aposticha_closer`,  kind: 'closer',        service: sv, required: false, tag: 'A-attested', label: 'Aposticha closer — typed' },
    { path: `<c>.${sv}.blessing_of_loaves`,kind: 'group',         service: sv, required: false, tag: 'A-attested', label: 'Blessing of the loaves' },
    { path: `<c>.${sv}.dismissal_troparion`, kind: 'text',        service: sv, required: false, tag: 'A-attested', label: 'Dismissal troparion' },
    { path: `<c>.${sv}.closing_rubric`,    kind: 'rubric',        service: sv, required: false, tag: 'unattested', label: 'Closing rubric' },
  ]),

  // ── compline (§5.5) — 2 of 37 files ───────────────────────────────────────
  { path: '<c>.compline.frame_rubric',   kind: 'rubric',    service: 'compline', required: false, tag: 'unattested', label: 'Frame rubric' },
  { path: '<c>.compline.canon',          kind: 'canon',     service: 'compline', required: true,  tag: 'A-attested', label: 'Compline canon' },
  { path: '<c>.compline.after_ode6',     kind: 'after_ode', service: 'compline', required: false, tag: 'unattested', label: 'After Ode VI' },
  { path: '<c>.compline.closing_rubric', kind: 'rubric',    service: 'compline', required: false, tag: 'unattested', label: 'Closing rubric' },

  // ── matins (§5.6) — the largest section, 517 label instances ──────────────
  { path: '<c>.matins.matins_format',              kind: 'text',           service: 'matins', required: false, tag: 'unattested',  label: "'alleluia' | 'god_is_the_lord' — V1 vocabulary, unattested against August" },
  { path: '<c>.matins.god_is_lord_rubric',         kind: 'rubric',         service: 'matins', required: false, tag: 'A-attested', label: 'God-is-the-Lord rubric' },
  { path: '<c>.matins.troparion_rubric',           kind: 'rubric',         service: 'matins', required: false, tag: 'unattested',  label: 'Troparion rubric' },
  { path: '<c>.matins.sessionals',                 kind: 'sessional_sets', service: 'matins', required: false, tag: 'A-attested', label: 'Sessional hymns ("Sessional Hymn of the …", 11)' },
  { path: '<c>.matins.polyeleos_rubric',           kind: 'rubric',         service: 'matins', required: false, tag: 'unattested',  label: 'Polyeleos rubric' },
  { path: '<c>.matins.magnification',              kind: 'text',           service: 'matins', required: false, tag: 'A-attested', label: 'Magnification (11 files)' },
  { path: '<c>.matins.selected_psalm_verse',       kind: 'text',           service: 'matins', required: false, tag: 'A-attested', label: '"Selected Psalm verse" (11)' },
  { path: '<c>.matins.sessional_post_polyeleos',   kind: 'sessional_sets', service: 'matins', required: false, tag: 'A-attested', label: '"After the Polyeleos, the Sessional Hymn" (12)' },
  { path: '<c>.matins.anabathmoi_rubric',          kind: 'rubric',         service: 'matins', required: false, tag: 'A-attested', label: '"Song of Ascents, the first antiphon of Tone IV" (4) — RUBRIC ONLY, per R-5' },
  { path: '<c>.matins.prokeimenon',                kind: 'prokeimenon',    service: 'matins', required: false, tag: 'unattested',  label: 'Matins prokeimenon' },
  { path: '<c>.matins.gospel',                     kind: 'reading',        service: 'matins', required: false, tag: 'A-attested', label: 'Matins Gospel — citation + link only (R-4)' },
  { path: '<c>.matins.psalm50_sticheron',          kind: 'text',           service: 'matins', required: false, tag: 'A-attested', label: '"After Psalm 50, this Sticheron" (9)' },
  { path: '<c>.matins.canons',                     kind: 'canons',         service: 'matins', required: false, tag: 'A-attested', label: 'Canons ("The composition of Joseph|Cosmas of Maiuma", 10)' },
  { path: '<c>.matins.after_ode3',                 kind: 'after_ode',      service: 'matins', required: false, tag: 'A-attested', label: 'After Ode III — sessional / kontakion print site (§5.9)' },
  { path: '<c>.matins.after_ode6',                 kind: 'after_ode',      service: 'matins', required: false, tag: 'A-attested', label: 'After Ode VI — kontakion + ikos print site (§5.9)' },
  { path: '<c>.matins.synaxarion',                 kind: 'text',           service: 'matins', required: false, tag: 'unattested',  label: 'Synaxarion — NO heading found in any August file (§1.5)' },
  { path: '<c>.matins.katavasiae',                 kind: 'text_array',     service: 'matins', required: false, tag: 'unattested',  label: 'Katavasiae — no label found' },
  { path: '<c>.matins.exapostilarion',             kind: 'text',           service: 'matins', required: false, tag: 'A-attested', label: 'Exapostilarion (37/37 files) — Menaion content, NOT the gospel-keyed Evangelical set (R-3)' },
  { path: '<c>.matins.exapostilarion_closer',      kind: 'closer',         service: 'matins', required: false, tag: 'A-attested', label: '"Glory …, Both now …, Exapostilarion" (7)' },
  { path: '<c>.matins.praises',                    kind: 'praises',        service: 'matins', required: false, tag: 'A-attested', label: 'Praises (22 files)' },
  { path: '<c>.matins.great_doxology_rubric',      kind: 'rubric',         service: 'matins', required: false, tag: 'A-attested', label: 'Great Doxology rubric' },
  { path: '<c>.matins.doxology_troparion',         kind: 'text',           service: 'matins', required: false, tag: 'unattested',  label: 'Doxology troparion' },
  { path: '<c>.matins.aposticha',                  kind: 'aposticha',      service: 'matins', required: false, tag: 'unattested',  label: 'Matins aposticha' },
  { path: '<c>.matins.aposticha_glory',            kind: 'text',           service: 'matins', required: false, tag: 'unattested',  label: 'Matins aposticha Glory' },
  { path: '<c>.matins.aposticha_closer',           kind: 'closer',         service: 'matins', required: false, tag: 'unattested',  label: 'Matins aposticha closer — typed' },
  { path: '<c>.matins.closing_rubric',             kind: 'rubric',         service: 'matins', required: false, tag: 'unattested',  label: 'Closing rubric' },

  // ── liturgy (§5.7) — 107 label instances, almost all propers ──────────────
  { path: '<c>.liturgy.antiphons',            kind: 'group',       service: 'liturgy', required: false, tag: 'month-specific', label: 'Festal antiphons — attested in 08-06 ONLY (1/37); 08-15 prints none (§13.2 item 6)' },
  { path: '<c>.liturgy.entrance_verse',       kind: 'text',        service: 'liturgy', required: false, tag: 'A-attested',     label: 'Entry Hymn (Introit) — 08-06' },
  { path: '<c>.liturgy.beatitudes',           kind: 'beatitudes',  service: 'liturgy', required: false, tag: 'unattested',     label: 'Beatitude troparia' },
  { path: '<c>.liturgy.troparia_rubric',      kind: 'rubric',      service: 'liturgy', required: false, tag: 'A-attested',     label: 'Troparia rubric' },
  { path: '<c>.liturgy.kontakion_rubric',     kind: 'rubric',      service: 'liturgy', required: false, tag: 'A-attested',     label: 'Kontakion rubric' },
  { path: '<c>.matins.kontakion_rubric',     kind: 'rubric',      service: 'matins', required: false, tag: 'A-attested',     label: 'Kontakion rubric after Ode VI (12-18: "There is no Kontakion for this service")' },
  { path: '<c>.liturgy.trisagion_replacement',kind: 'text',        service: 'liturgy', required: false, tag: 'unattested',     label: '"As many as have been baptized"' },
  { path: '<c>.liturgy.prokeimenon',          kind: 'prokeimenon', service: 'liturgy', required: false, tag: 'unattested',     label: 'Liturgy prokeimenon' },
  { path: '<c>.liturgy.epistle',              kind: 'reading',     service: 'liturgy', required: false, tag: 'A-attested',     label: 'Epistle — citation + link only (R-4)' },
  { path: '<c>.liturgy.alleluia',             kind: 'alleluia',    service: 'liturgy', required: false, tag: 'unattested',     label: 'Alleluia' },
  { path: '<c>.liturgy.gospel',               kind: 'reading',     service: 'liturgy', required: false, tag: 'A-attested',     label: 'Gospel — citation + link only (R-4)' },
  { path: '<c>.liturgy.communion_verse',      kind: 'text',        service: 'liturgy', required: false, tag: 'unattested',     label: 'Communion verse (koinonikon)' },
  { path: '<c>.liturgy.megalynarion',         kind: 'text',        service: 'liturgy', required: false, tag: 'unattested',     label: 'Megalynarion / zadostoinik' },
  { path: '<c>.liturgy.closing_rubric',       kind: 'rubric',      service: 'liturgy', required: false, tag: 'unattested',     label: 'Closing rubric' },

  // ── cross-date tables (§6) ────────────────────────────────────────────────
  { path: 'shared',  kind: 'group', service: 'shared',  required: false, tag: 'unattested', label: 'Menaion-wide tables — candidates only until two months confirm (§6.1)' },
  { path: 'general', kind: 'group', service: 'general', required: false, tag: 'A-attested', label: 'St. Sergius General Menaion — 26 full Vigil services, by saint type and by subject (§6.2)' },

  // ── General Menaion cells (§6.2) ──────────────────────────────────────────
  // `<g>` ranges over GENERAL_TYPES. Structure is IDENTICAL across all 26 files
  // — singular and plural differ only in wording and Spec. Mel. forms, not in
  // shape (chunk 2a scan). One template covers the book.
  // NOTE: there is no `AT VESPERS` heading; Vespers is everything printed
  // before `AT MATINS`. The section still keys as `vespers`.
  { path: '<g>.title',    kind: 'text',   section: 'general', required: true,  tag: 'A-attested', label: 'Service title, verbatim heading' },
  { path: '<g>.subject',  kind: 'text',   section: 'general', required: false, tag: 'A-attested', label: 'Subject, where the file is a subject rather than a saint type' },
  { path: '<g>.troparion',kind: 'text',   section: 'general', required: false, tag: 'A-attested', label: 'Troparion' },
  { path: '<g>.kontakion',kind: 'text',   section: 'general', required: false, tag: 'A-attested', label: 'Kontakion' },
  { path: '<g>.vespers',  kind: 'group',  section: 'general', required: false, tag: 'A-attested', label: 'At Vespers (unheaded in the source — everything before AT MATINS)' },
  { path: '<g>.matins',   kind: 'group',  section: 'general', required: false, tag: 'A-attested', label: 'At Matins' },
  { path: '<g>.liturgy',  kind: 'group',  section: 'general', required: false, tag: 'A-attested', label: 'At Liturgy' },
  { path: '<g>.dogmatikon_rubric', kind: 'rubric', section: 'general', required: false, tag: 'A-attested',
    label: 'Cross-book rubric pointing at the Octoechos dogmatikon (18 files) — rubric stored, text NOT fetched (R-5)' },
];

// ── DAILY KEYS, per key (R-9, A-3) ───────────────────────────────────────────
// Added 14 Nov 2026 with the first daily month. The daily book is encoded in the
// General Menaion's own vocabulary (R-9 naming ruling: source-nearest name wins),
// and EVERY service-level key a daily entry uses must have a row here: the gate
// hard-fails an unregistered key, which is the granularity check 16.2 found
// missing for `<g>`. A row is added in the commit that first uses the key.
//
// A-2, RULED 14 Nov 2026 (Bill): sessional hymns live in POSITIONAL slots named
// as general.js names them (sessional_1, sessional_2, sessional_polyeleos,
// sessional_ode3; sessional_3 when a page prints one). In the daily book each
// slot holds an ORDERED LIST of everything printed at that position, each item
// under its own printed label. Measured over 264 daily files before ruling: the
// positions are fixed, the count per position is not (11-15 prints four items
// after Ode III). general.js is not migrated; its single node is the one-item case.
export const DAILY_KEYS = {
  vespers_like: [   // applies to `vespers`, `great_vespers` and `little_vespers`
    // 12-25: the Vespers of the Nativity, to which the Liturgy of St. Basil is joined on a weekday.
    ['great_prokeimenon_rubric', 'rubric', 'Note appointing a Great Prokeimenon in place of the day\'s (12-25, on a Friday)'],
    ['great_prokeimenon', 'labeled_items', 'Great Prokeimenon and its verses (12-25)'],
    ['saturday_prokeimenon', 'labeled_items', 'The usual Prokeimenon and its verses, printed for a Saturday evening in place of the Great Prokeimenon (12-26)'],
    ['great_prokeimenon_closing_rubric', 'rubric', 'Rubric closing the Great Prokeimenon ("thus chanted on the eve of the feast. Then followeth the litany", 12-26)'],
    ['readings_rubric', 'rubric', 'Rubric before the lessons ("the following readings, in order, with their Troparia and verses")'],
    ['readings_troparia_1', 'labeled_items', 'Troparion with its verses and refrains chanted after the third lesson, with its rubrics (12-25)'],
    ['readings_resume_rubric', 'rubric', '"And we resume the readings" (12-25)'],
    ['readings_2', 'readings', 'The lessons after the first troparion (12-25: the fourth to the sixth)'],
    ['readings_troparia_2', 'labeled_items', 'Troparion with its verses and refrains chanted after the sixth lesson, with its rubrics (12-25)'],
    ['readings_3', 'readings', 'The lessons after the second troparion (12-25: the seventh and eighth)'],
    ['liturgy_rubric', 'rubric', 'Rubric passing from the lessons to the Liturgy ("Then, the Little Litany ... the Trisagion", 12-25)'],
    ['prokeimenon_verse', 'text', 'Prokeimenon verse (12-25, of the Liturgy joined to Vespers)'],
    ['epistle', 'reading', 'Epistle of the Liturgy joined to Vespers (12-25)'],
    ['alleluia', 'text', 'Alleluia of the Liturgy joined to Vespers (12-25)'],
    ['alleluia_verses', 'labeled_items', 'Alleluia verses (12-25)'],
    ['gospel_dialogue', 'labeled_items', 'The dialogue printed before the Gospel of the Liturgy joined to Vespers (01-06)'],
    ['gospel', 'reading', 'Gospel of the Liturgy joined to Vespers (12-25)'],
    ['gospel_response', 'text', 'The response printed after that Gospel (01-06)'],
    ['liturgy_closing_rubric', 'rubric', '"Then, the rest of the Liturgy of Saint Basil" (12-25)'],
    ['communion_verse', 'text', 'Communion verse of the Liturgy joined to Vespers (12-25)'],
    ['after_dismissal_rubric', 'rubric', 'Rubric after the dismissal: the candle, the Troparion and Kontakion of the feast (12-25)'],
    ['after_dismissal', 'labeled_items', 'Troparion and Kontakion chanted after the dismissal, as printed at that place (12-25)'],
    ['litiya_rubric', 'rubric', 'Litiya rubric, where it stands on a line of its own (09-08A)'],
    ['litiya_glory', 'text', 'Litiya Glory, where Both now is printed apart'],
    ['litiya_closer', 'closer', 'Litiya Glory / Both now'],
    ['litiya_closer_alternate_rubric', 'rubric', 'A movable Sunday divided by date: the note before the other Both now of the Litiya (12-18B)'],
    ['litiya_closer_alternate', 'closer', 'A movable Sunday divided by date: the Both now of the Litiya on the other dates (12-18B: a Theotokion before the 20th)'],
    ['aposticha_dated_rubric', 'rubric', 'A movable Sunday divided by date: the note before Aposticha stichera sung on some dates only (12-18B: the 24th)'],
    ['aposticha_closer_alternate_rubric', 'rubric', 'A movable Sunday divided by date: the note before the other Both now of the Aposticha (12-18B)'],
    ['aposticha_closer_alternate', 'closer', 'A movable Sunday divided by date: the Both now of the Aposticha on the other dates (12-18B)'],
    ['lic_rubric', 'rubric', '"On Lord, I have cried" rubric'],
    ['dogmatikon', 'closer', 'Both now: Dogmatic Theotokion'],
    ['lic_stavrotheotokion', 'closer', 'Stavrotheotokion at Lord I have cried'],
    ['theotokos_stichera_rubric', 'rubric', 'Rubric for the Stichera of the Theotokos (Alleluia days)'],
    ['theotokos_stichera', 'labeled_items', 'Stichera of the Theotokos (Alleluia days)'],
    ['lic_glory_rubric', 'rubric', 'Rubric before the Glory ("But if God is the Lord be chanted")'],
    ['lic_glory_closer_rubric', 'rubric', 'Both now rubric after the Glory (text not printed)'],
    ['aposticha_closer_rubric', 'rubric', 'Aposticha Both now rubric (text not printed)'],
    ['troparion_rubric', 'rubric', 'Troparion rubric (blessing of the Loaves / dismissal)'],
    ['virgin_theotokos_rubric', 'rubric', '"Virgin Theotokos, rejoice" rubric'],
    ['troparion_alternate_rubric', 'rubric', '"Or this Troparion" rubric'],
    ['troparion_alternate', 'text', 'Alternate troparion ("Or this Troparion")'],
    ['troparion_alternate_closer', 'closer', 'Theotokion printed after the alternate troparion (12-10A)'],
    ['no_vigil_rubric', 'rubric', '"But if a vigil is not served" rubric'],
    ['troparion_closer', 'closer', 'Theotokion after the troparion'],
    ['lic_closer_rubric', 'rubric', 'Both now rubric at Lord I have cried (Theotokion named, not printed)'],
    ['aposticha_stavrotheotokion', 'closer', 'Aposticha Stavrotheotokion'],
    ['troparion_closer_rubric', 'rubric', 'Rubric for the Theotokion after the troparion (text not printed)'],
    ['lic_closer_alternate_rubric', 'rubric', 'Alternative closer rubric ("But if it be Friday evening")'],
    ['troparia', 'labeled_items', 'Troparia printed at the end of Vespers, where the service has more than one'],
  ],
  blessing_of_waters: [   // 01-06: the Great Blessing of Waters
    ['rubric', 'rubric', 'Opening rubric of the Great Blessing of Waters'],
    ['troparia', 'labeled_items', 'Troparia sung as the table is censed'],
    ['troparia_closer', 'closer', 'Glory, Both now of those troparia'],
    ['readings', 'readings', 'The three lessons of the rite'],
    ['prokeimenon_rubric', 'rubric', 'Prokeimenon rubric'],
    ['prokeimenon', 'text', 'Prokeimenon of the rite'],
    ['prokeimenon_verse', 'text', 'Prokeimenon verse'],
    ['epistle', 'reading', 'Epistle of the rite'],
    ['alleluia', 'text', 'Alleluia of the rite'],
    ['gospel', 'reading', 'Gospel of the rite'],
    ['rite', 'labeled_items', 'The rite after the Gospel, in print order: the litany, the prayers, the troparion, the sticheron, Psalm 33; rubrics and speakers as printed'],
  ],
  office: [   // an entry of kind `office` (1.9): each key one printed division, a list in print order
    ['rubric', 'rubric', 'Opening rubric of the office'],
    ['akathist', 'labeled_items', 'An Akathist in print order: each kontakion, each ikos, each salutation on its own line, and the rubric of the repeat (01-01A)'],
    ['prayers', 'labeled_items', 'The prayers printed after an Akathist (01-01A)'],
  ],
  compline: [   // 11-27: a second saint's canon appointed at Compline, with stichera after it
    ['stichera_glory', 'text', 'Glory after the stichera at Compline, where it has a hymn of its own (12-30)'],
    // 12-25: GREAT COMPLINE of the Nativity (the vigil): troparion, kontakion, Litiya, Aposticha.
    ['troparion', 'text', 'Troparion of the feast as printed at Great Compline (12-25)'],
    ['litiya_rubric', 'rubric', 'Litiya rubric at Great Compline (12-25)'],
    ['litiya', 'labeled_items', 'Litiya stichera at Great Compline (12-25)'],
    ['litiya_glory', 'text', 'Litiya Glory at Great Compline'],
    ['litiya_closer', 'closer', 'Litiya Both now at Great Compline'],
    ['aposticha_rubric', 'rubric', 'Aposticha rubric at Great Compline'],
    ['aposticha', 'labeled_items', 'Aposticha at Great Compline, with their verses'],
    ['aposticha_glory', 'text', 'Aposticha Glory at Great Compline'],
    ['aposticha_closer', 'closer', 'Aposticha Both now at Great Compline'],
    ['troparion_rubric', 'rubric', 'Rubric before the troparion that ends Great Compline'],
    ['dismissal_troparion', 'text', 'Troparion of the feast at the end of Great Compline, with its repeat'],
    ['after_ode6_rubric', 'rubric', 'After Ode VI: "Lord, have mercy. (Thrice)"'],
    ['psalm33', 'labeled_items', 'Psalm 33 as printed at the end of Great Compline (01-06)'],
    // 12-20 to 12-24: the Triodia of the forefeast of the Nativity. `canon` is the Triodion
    // (the odes it has); `canon_2` a Diodion or second canon printed with it.
    ['canon_2', 'canon', 'A second canon at Compline, interleaved in print (the Diodion of 12-20)'],
    ['kontakion_rubric', 'rubric', 'Rubric before the kontakion at Compline ("Lord, have mercy! (Thrice). Glory, Both now")'],
    ['kontakion', 'text', 'Kontakion printed within the Compline canon'],
    ['sessional_ode6', 'sessional_slot', 'Sessional hymn after Ode VI of the Compline canon'],
    ['stichera_rubric', 'rubric', 'Rubric for the stichera printed after the Compline canon'],
    ['stichera', 'labeled_items', 'Stichera after the Compline canon, with their verses'],
    ['stichera_closer', 'closer', 'Stichera Both now'],
    ['stichera_stavrotheotokion', 'text', 'Stichera: "Or this Stavrotheotokion"'],
  ],
  matins: [
    ['troparion_closer', 'closer', 'Theotokion after the troparion at God is the Lord'],
    ['psalm50_both_now', 'text', 'After Psalm 50, the Both now, where its text is printed (12-25)'],
    ['hours_rubric', 'rubric', 'What is said at the Hours, printed under "AT THE HOURS" after Matins (12-26)'],
    ['psalter_rubric', 'rubric', 'A Sunday: what follows the readings from the Psalter (sessional hymns, Evlogitaria, Hypakoe, Gospel of the Resurrection), printed as one rubric (12-26A)'],
    ['exapostilarion_rubric', 'rubric', 'A Sunday: "Exapostilarion of the Resurrection; Glory ..., that of ...", printed before the exapostilarion (12-26A)'],
    ['troparia', 'labeled_items', 'Troparia at God is the Lord, where the service has more than one'],
    ['troparia_closing_rubric', 'rubric', 'Rubric closing the troparia ("Both now ..., of the forefeast")'],
    ['dismissal_troparia', 'labeled_items', 'Troparia printed after the Great Doxology, for the end of Matins (12-21)'],
    ['kontakia_ode3', 'labeled_items', 'Kontakia printed after Ode III'],
    ['kontakia_ode6', 'labeled_items', 'Kontakion and Ikos printed after Ode VI, where the entry holds no single canonical kontakion'],
    ['sessional_1', 'sessional_slot', 'After the 1st chanting of the Psalter: sessional hymns'],
    ['sessional_2', 'sessional_slot', 'After the 2nd chanting of the Psalter: sessional hymns'],
    ['sessional_polyeleos', 'sessional_slot', 'After the Polyeleos: sessional hymns'],
    ['sessional_dated_rubric', 'rubric', 'A movable Sunday divided by date: the note before sessional hymns sung on some dates only (12-18B: the 24th)'],
    ['hypakoe', 'text', 'Hypakoe printed after Ode III (12-18B)'],
    ['exapostilarion_dated', 'labeled_items', 'A movable Sunday divided by date: the exapostilaria of some dates only, with their notes (12-18B: the 24th)'],
    ['praises_dated', 'labeled_items', 'A movable Sunday divided by date: the Praises stichera of some dates only, with their note (12-18B: the 24th)'],
    ['sessional_ode3', 'sessional_slot', 'After Ode III: sessional hymns'],
    ['megalynarion_rubric', 'rubric', 'Magnification rubric'],
    ['megalynarion', 'text', 'Magnification (the book prints "magnification"; key per R-9)'],
    ['megalynarion_verse_rubric', 'rubric', 'Selected Psalm verse rubric'],
    ['megalynarion_verse', 'text', 'Selected Psalm verse'],
    ['megalynarion_closing_rubric', 'rubric', 'Rubric closing the selected verses'],
    ['megalynarion_alternate', 'labeled_items', 'A second magnification with its own selected verses and rubrics, sung "if the church be dedicated to" the feast (01-01)'],
    ['prokeimenon_verse', 'text', 'Prokeimenon verse'],
    ['gospel_rubric', 'rubric', '"Let every breath" rubric'],
    ['canon_rubric', 'rubric', 'Canon rubric'],
    ['psalm50_rubric', 'rubric', 'Rubric after Psalm 50 (11-21)'],
    ['psalm50_glory', 'text', 'After Psalm 50: the Glory verse printed in place of "Through the prayers"'],
    ['psalm50_closer_rubric', 'rubric', 'After Psalm 50: Both now rubric ("The foregoing is repeated")'],
    ['psalm50_verse_rubric', 'rubric', 'After Psalm 50: "Have mercy on me O God" rubric'],
    ['exapostilarion_glory', 'text', 'Glory: another Exapostilarion (11-16)'],
    ['exapostilarion_closer_rubric', 'rubric', 'Exapostilarion: "Glory, Both now, the foregoing is repeated"'],
    ['doxology_theotokion', 'text', 'Theotokion printed after the Great Doxology troparion (11-26A)'],
    ['after_ode6_rubric', 'rubric', 'Rubric after Ode VI where no kontakion is printed (11-29)'],
    ['usage_rubric', 'rubric', 'N.B. on another usage, printed within the service (12-12: Greek usage, Doxology rank)'],
    ['praises_rubric', 'rubric', 'Praises rubric'],
    ['praises_closer_rubric', 'rubric', 'Praises Both now rubric ("Theotokion, or this Stavrotheotokion")'],
    ['praises_stavrotheotokion', 'text', 'Praises Stavrotheotokion'],
    ['praises_glory', 'text', 'Praises Glory'],
    ['praises_closer', 'closer', 'Praises Both now'],
    ['aposticha_rubric', 'rubric', 'Matins Aposticha rubric'],
    ['aposticha_closer_rubric', 'rubric', 'Matins Aposticha Both now rubric'],
    ['aposticha_stavrotheotokion', 'closer', 'Matins Aposticha Stavrotheotokion'],
  ],
  liturgy: [
    ['beatitudes_rubric', 'rubric', 'Beatitudes rubric'],
    // 12-26: the clause of the Entrance verse through the afterfeast, printed "After the entrance, the Introit".
    // NOT `entrance_verse`: that row is a feast's own verse sung INSTEAD of "O come, let us worship".
    ['entrance_clause_rubric', 'rubric', 'Rubric before the Entrance verse\'s clause of the afterfeast (12-26)'],
    ['entrance_rubric', 'rubric', 'A Sunday: "After the Entrance, the Troparia of the Resurrection", printed before the troparia (12-26A)'],
    ['alleluia_rubric', 'rubric', 'A Sunday: "Alleluia, in the Tone of the week, with its Verse. Then:", printed before the Alleluia of the service (12-26A)'],
    ['entrance_clause', 'text', 'The Entrance verse\'s clause sung through the afterfeast ("O Son of God Who wast born of the Virgin", 12-26)'],
    ['entrance_clause_note', 'rubric', '"And thus do we chant up to and including the apodosis of the feast" (12-26)'],
    ['trisagion_rubric', 'rubric', '"The Trisagion is sung" (12-26)'],
    ['entrance_verse_rubric', 'rubric', 'Rubric for the entry verse ("Instead of O come let us worship", 12-25)'],
    ['trisagion_replacement_closing', 'labeled_items', 'The Glory and the last chanting of "As many as have been baptized" (12-25)'],
    ['closing_rubric', 'rubric', 'Rubric printed after the Communion Verse (12-25: the fast-free days)'],
    ['troparia', 'labeled_items', 'Troparia at Liturgy, where the service has more than one'],
    ['kontakia', 'labeled_items', 'Kontakia at Liturgy, where the service has more than one'],
    ['prokeimena', 'labeled_items', 'Prokeimena and their verses, where the Liturgy prints more than one (11-22)'],
    ['alleluias', 'labeled_items', 'Alleluia verses, where the Liturgy prints more than one set (11-22)'],
    ['communion_verses', 'labeled_items', 'Communion verses, where the Liturgy prints more than one (11-22)'],
    ['epistles', 'readings', 'Epistles, where the Liturgy prints more than one (11-25)'],
    ['gospels', 'readings', 'Gospels, where the Liturgy prints more than one (11-25)'],
    ['epistle_rubric', 'rubric', 'Epistle rubric'],
    ['megalynarion_rubric', 'rubric', 'Rubric for what is chanted instead of "It is truly meet"'],
    ['kontakion', 'text', 'Kontakion of the feast as printed at Liturgy, where that site differs from the others (01-06: the pointing)'],
    ['megalynarion_refrain', 'text', 'Refrain chanted before the festal Irmos at Liturgy'],
    ['megalynarion_closing_rubric', 'rubric', 'Rubric closing the festal megalynarion (until the leave-taking)'],
    ['gospel_rubric', 'rubric', 'Gospel rubric'],
    ['liturgy_kontakion', 'text', 'Kontakion as printed at Liturgy (stored apart when it diverges from the canonical field, R-1)'],
    ['liturgy_troparion', 'text', 'Troparion as printed at Liturgy (stored apart when it diverges from the canonical field, R-1)'],
    ['troparion_alternate_rubric', 'rubric', '"Or this Troparion" rubric'],
    ['troparion_alternate', 'text', 'Alternate troparion ("Or this Troparion")'],
    ['prokeimenon_verse', 'text', 'Prokeimenon verse'],
    ['alleluia_verse', 'text', 'Alleluia verse'],
  ],
};
const DAILY_ROWS = [
  { path: '<c>.appendix', kind: 'labeled_items', service: 'identity', required: false, tag: 'month-specific',
    label: 'Appendix printed after the last service ("Be it known" orders, extra troparia; 11-20)' },
  { path: '<c>.preface_rubric', kind: 'rubric', service: 'identity', required: false, tag: 'month-specific',
    label: 'Rubric printed between the title and the first service ("Be it known", 11-15)' },
  ...['vespers', 'great_vespers', 'little_vespers'].flatMap(sv => DAILY_KEYS.vespers_like.map(([k, kind, label]) =>
    ({ path: `<c>.${sv}.${k}`, kind, service: sv, required: false, tag: 'month-specific', label }))),
  ...['matins', 'liturgy', 'compline', 'blessing_of_waters', 'office'].flatMap(sv => DAILY_KEYS[sv].map(([k, kind, label]) =>
    ({ path: `<c>.${sv}.${k}`, kind, service: sv, required: false, tag: 'month-specific', label }))),
];
FIELD_MANIFEST.push(...DAILY_ROWS);

// ── Exclusion register (§6.3) ────────────────────────────────────────────────
// NOT empty. Every exclusion is recorded, with a reason, so the audit trail shows
// the material was seen and deliberately not encoded. Adding a row requires a
// stated reason.
export const EXCLUSIONS = [
  { what: 'Texts named-but-not-printed by a rubric (Trisagion through Our Father; It is truly meet; the Tone IV Anabathmoi antiphon)',
    reason: 'R-5 — another book\'s content. The RUBRIC is stored; the named text is not fetched.' },
  { what: 'The Litiya sticheron of the temple',
    reason: 'Not in the Menaion — future parish configuration (encoding_rule_v2.md §6). The rubric is stored.' },
  { what: 'Paremia / Epistle / Gospel bodies',
    reason: 'R-4 — the scripture tool owns reading text. Citation + resolvable link stored.' },
];
