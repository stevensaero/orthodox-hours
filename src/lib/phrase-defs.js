// ── PHRASE DEFINITIONS (extracted from tone-trainer.jsx) ──────────────────────
// Tone phrase data (recite / inton / prep / cad + per-phrase cadDurs), keyed by tone.
// Pure literal data — no logic, no React. Extracted so both the component and
// tools/test_pointing_roles.mjs share the SAME definitions (no replicated copy to drift).
// Consumed by pointLine() (recite/inton/prep/cad) and cadDuration() (cadDurs).

// ── PHRASE DEFINITIONS (keyed by tone number) ────────────────────────────────
// recite : reciting-tone pitch
// inton  : phrase opens with an intonation note on the reciting pitch
// prep   : preparatory note before the cadence
// cad    : cadence pitch figure, hung on the last INTERNAL accent
//
// Tone 1 (Drillock & Ealy, corrected):
//  - Phrase B cadence is do → re → ti (hold do, up a tone to re, down a third to ti)
//  - prep on ti belongs to Phrase A specifically (not a general rule)
//  - anchor is the last INTERNAL accent (see pointLine), not merely the last accent
//
// Tone 2 (Obikhod Common Chant, verified against OCA corpus + unison recording):
//  - Phrase A: no intonation, cadence fa→mi→re (fa=H, mi=Q, re=H — audio confirmed)
//  - Phrases B+D: cadence di→re (di = chromatic #do; both half notes)
//  - Phrase C: inton true, prep TI (not la — la is soprano harmony; unison uses ti),
//              cadence lands on do. SATB soprano 'la' is a harmony note, not the melody.
//  - Final: prep ti, cadence do→re→do→ti (ti=whole note)
//  - Pre-slur rule: see pointLine() — a stressed monosyllable before the prep
//    receives [re,ti] two quarter notes. Confirmed: "Hear me O Lord", "Christ God".
export const PH_DEFS = {
  1: {
    // Tone 1 Common Chant (Obikhod) — L'vov-Bakhmetev, verified from Drillock & Ealy
    // tutorial and OCA service scores. June 2026 deep-dive session.
    // cadDurs blocks encode per-phrase duration logic; cadDuration() reads these.
    // Rhythmic balancing (dotted halves, extended whole notes) requires the
    // rhythmic grouping engine (not yet built) — machine defaults to plain H.
    A: {
      recite: "re", inton: true, prep: "ti", cad: ["do"],
      cadDurs: {
        // Single pitch cadence — no melisma possible (only one pitch).
        // Anchor: H. Fills: Q. Close: H default.
        // H· and W driven by rhythmic balancing (rhythmic grouping engine, TBD).
        // Pre-slur: scoped to Tone 1 Phrase A only — see pointLine() guard.
        anchor:    "H",
        fillPitch: "do",
        fillDur:   "Q",
        closeDur:  "H",
        wholeNote: null,   // unconfirmed — rhythmic grouping engine needed
        melisma:   null,   // N/A — single pitch figure
      },
    },
    B: {
      recite: "do", inton: false, prep: null, cad: ["do", "re", "ti"],
      cadDurs: {
        // Score-verified: anchor do(H), fills re(H at count=3 / Q at count≥4),
        // close ti(H) default. Melisma do·re on anchor at count=2.
        // Whole note / dotted half on close driven by rhythmic balancing (TBD).
        anchor:           "H",
        fillPitch:        "re",
        fillDur:          { lte3: "H", gte4: "Q" },
        closeDur:         "H",
        melismaThreshold: 3,   // count<3 → do·re melisma on anchor syllable
        wholeNote:        null, // rhythmic grouping engine needed
      },
    },
    C: {
      recite: "re", inton: true, prep: null, cad: ["do", "ti"],
      cadDurs: {
        // Score-verified: anchor do(H), fills do(H at count≤3 / Q at count≥4),
        // close ti(H) default. Fill pitch stays on do (same as anchor) throughout.
        // No melisma observed. Whole note / dotted half driven by rhythmic balancing (TBD).
        anchor:    "H",
        fillPitch: "do",
        fillDur:   { lte3: "H", gte4: "Q" },
        closeDur:  "H",
        melisma:   null,   // none observed — two-pitch figure distributes cleanly
        wholeNote: null,   // rhythmic grouping engine needed
      },
    },
    D: {
      recite: "do", inton: false, prep: null, cad: ["ti", "do", "re", "do", "ti"],
      // TWO-ACCENT architecture — anchor (ti, pos 1) + secondary accent (re, pos 3).
      // Generic distribute() is INCOMPATIBLE — dedicated per-phrase logic required.
      // Melisma collapses adjacent positions onto accented syllables when count<5.
      // Melisma placement is accent-driven (director/machine marks both positions).
      // Score-verified duration rules:
      //   count=3: ti·do(H mel) · re·do(H mel) · ti(H)
      //   count=4: ti(H) · do(H) · re·do(H mel) · ti(H or W)
      //   count=5: ti(H) · do(H) · re(H) · do(H) · ti(H or W) — exact fit
      //   count=6: ti(H) · do(H) · re(H) · do(Q) · do(Q) · ti(H or W)
      //   count=7: ti(H) · do(Q)×n · re·do(H mel) · ti(H)
      // Structural position notes always H; extra fills Q.
      // Provisional: period '.' and '//' marker on close → W (empirical, not tutorial-confirmed).
      cadDurs: {
        twoAccent:          true,
        structuralDur:      "H",   // all structural position notes
        fillDur:            "Q",   // extra fills beyond count=5
        melismaThreshold:   5,     // count<5 → collapse positions into melismas
        wholeNote:          "period_or_doubleslash", // provisional — see note above
      },
    },
    Final: {
      recite: "re", inton: false, prep: null, cad: ["do", "ti", "la"],
      // Score-verified: la close ALWAYS W (tutorial-stated, no exceptions observed).
      // Structural melisma at count<3 preserves full do·ti·la figure.
      // count=2: do·ti(H mel) · la(W)
      // count=3: do(H) · ti(H) · la(W) — exact fit
      // count≥5: do(Q) second position after anchor; ti fills remainder
      // Anchor duration (H/H·/W) and ti fill duration (H/Q) driven by rhythmic
      // balancing and available syllable count — rhythmic grouping engine needed.
      // Pre-slur: N/A — no prep note in Tone 1 Final Phrase.
      cadDurs: {
        closeDur:                "W",    // la always W — tutorial-confirmed
        melismaThreshold:        3,      // count<3 → do·ti melisma on anchor
        secondPositionThreshold: 5,      // count≥5 → do(Q) second position after anchor
        fillPitch:               "ti",   // remaining fills always on ti
        fillDur:                 { lte5: "H", gte6: "Q" }, // strong inference
        anchor:                  "H",   // default; H· or W via rhythmic grouping engine
        preslur:                 null,   // N/A — no prep note
      },
    },
  },
  2: {
    // Tone 2 cadence duration rules — score-verified from L'vov-Bakhmetev Obikhod
    // and Drillock & Ealy tutorial. Each phrase carries a cadDurs block encoding
    // per-phrase duration logic. cadDuration() reads these to produce correct note
    // values. Tones without cadDurs fall through to the generic lineToNotes handler.
    A: {
      recite: "re", inton: false, prep: null, cad: ["fa", "mi", "re"],
      cadDurs: {
        // fa(H) always on anchor. mi fills: H when count≤3, Q when count≥4.
        // re close: H· (dotted half) when count≤3, H when count≥4.
        // Anchor carries fa·mi melisma when count<3 (count=1: fa·mi·re; count=2: fa·mi).
        anchor:    "H",
        fillPitch: "mi",
        fillDur:   { lte3: "H",  gte4: "Q"  },
        closeDur:  { lte3: "H·", gte4: "H"  },
        melismaThreshold: 3,  // anchor carries melisma when count < threshold
        wholeNote: null,      // no whole note rule confirmed for Phrase A
      },
    },
    B: {
      recite: "re", inton: false, prep: null, cad: ["di", "re"],
      cadDurs: {
        // di(H) always on anchor. di fills: H when count=3, Q when count≥4.
        // re close: W when single word fills entire cadence, else H.
        anchor:    "H",
        fillPitch: "di",
        fillDur:   { lte3: "H", gte4: "Q" },
        closeDur:  "H",
        wholeNote: "single-word",  // fires when one word fills entire cadence
      },
    },
    C: {
      recite: "re", inton: true, prep: "ti", cad: ["do"],
      cadDurs: {
        // do(H) anchor. do fills: H when count=2 (single-word), Q when count≥3.
        // do close: W when cadence spans multiple words, else H.
        anchor:    "H",
        fillPitch: "do",
        fillDur:   { lte2: "H", gte3: "Q" },
        closeDur:  "H",
        wholeNote: "multi-word",   // fires when cadence spans more than one word
      },
    },
    D: {
      recite: "do", inton: false, prep: null, cad: ["di", "re"],
      cadDurs: {
        // Same figure as Phrase B but reciting on do. Same duration rules.
        // Whole note trigger: OPPOSITE to B — fires on multi-word cadence.
        anchor:    "H",
        fillPitch: "di",
        fillDur:   { lte3: "H", gte4: "Q" },
        closeDur:  "H",
        wholeNote: "multi-word",
      },
    },
    Final: {
      recite: "re", inton: false, prep: "ti", cad: ["do", "re", "do", "ti"],
      cadDurs: {
        // do anchor always W. ti close always W.
        // re and middle do: H when they have own syllable (count≥4).
        // Anchor melisma when count<4: count=2 → do·re·do on anchor; count=3 → do·re on anchor.
        // Pre-slur: re(H·)·ti(Q) when no reciting tone precedes; re(Q)·ti(Q) normally.
        // count≥5: unconfirmed — flag with rubric note, treat as count=4 pattern.
        anchor:    "W",
        closeDur:  "W",
        fillDur:   "H",  // re and middle do are H when separated
        melismaThreshold: 4,       // anchor carries melisma when count < 4
        unconfirmedAbove: 4,       // flag count > 4 as unconfirmed in rubric
      },
    },
  },
  3: {
    // Tone 3 Common Chant — two rotating phrases (A and B) only, no C or D.
    // All three phrases share reciting tone fa. Phrase identity is determined
    // solely by cadence, not reciting pitch.
    // Source: Drillock & Ealy tutorial + 164-instance OCA corpus (2 services).
    //
    // ARCHITECTURE (Jul 2026): every phrase below is handled by its own dedicated
    // pointLine() branch in pointing.js — none of them route through shared
    // distribute(). The cad arrays here are reference documentation of each
    // phrase's fixed figure; the dedicated handlers hardcode the same values
    // directly rather than reading these fields. This followed three separate
    // bugs traced to shared distribute() being silently wrong for phrases it
    // was never re-checked against (see tone_trainer_tone3_analysis.md §15).
    A: {
      recite: "fa", inton: false, prep: null,
      // 3-note figure: anchor=fa(H) fixed, middle fills=fa(Q each), final=mi(H) fixed.
      // Anchor and final never drop, even in the dominant 2-syllable case (73/74
      // corpus instances) where the fill note doesn't appear at all.
      // CORRECTED (Jul 2026): tutorial prose originally read as "...sung on do" —
      // Bill identified this as a tutorial typo. No example in the 164-instance
      // corpus ever exercises the fill, so the "do" value was never checked
      // against a real example or a score. Direct score examination confirms
      // fill=fa (continuing the reciting tone), not a jump to do. See
      // tone_trainer_tone3_analysis.md §14 for full reasoning.
      // ALSO CORRECTED (Jul 2026): shared distribute() was silently dropping the
      // fixed final "mi" entirely in the 2-syllable case (returned fa,fa instead
      // of fa,mi) — see §15. Now handled by a dedicated pointLine() branch.
      cad: ["fa", "fa", "mi"],
    },
    B: {
      recite: "fa", inton: false, prep: null,
      // anchorDH:true — cadence anchor is a DOTTED HALF NOTE (1.5×H), new for Tone 3.
      // Audio-confirmed: anchor ~1.3s at H_ref≈0.76s, dH_ref≈1.14s.
      // Anchor (mi) and final (do) are fixed and never drop, same shape as Phrase A.
      // Exact fit (count===3): mi(anchor)·re(fill)·do(final).
      // Long-cadence rule (>3 cad syllables): dH→H (confirmed).
      // RESOLVED (Jul 2026): an earlier version of this comment claimed the
      // >3-syllable overcount fill was "mi" (matching the tutorial), but the
      // shared distribute() code actually in use at the time produced "re"
      // instead, and nobody had checked which was correct — comment and code
      // disagreed and neither had been verified. Bill quoted the tutorial
      // directly: "these additional unaccented syllables are sung on mi." The
      // base 3-note frame (mi·re·do) stays intact; extra syllables beyond it
      // extend the anchor's own mi, with the single re passing tone always
      // immediately preceding the final do. See tone_trainer_tone3_analysis.md
      // §16.4/§17 for the full resolution.
      // CORRECTED (Jul 2026): shared distribute() was silently dropping the
      // fixed final "do" in the 2-syllable case (returned mi,re instead of
      // mi,do) — see §15. Now handled by a dedicated pointLine() branch.
      cad: ["mi", "re", "do"], anchorDH: true,
    },
    Final: {
      recite: "fa", inton: false, prep: null,
      // Two-part cadence, two dedicated pointLine() branches (cad1, cad):
      //   Part 1 (cad1): mi(H) do(Q) re(Q), fixed anchor(mi)/final(re).
      //     CORRECTED (Jul 2026): when cad1's anchor is the line's very first
      //     syllable (zero reciting syllables precede it), a reciting pickup
      //     note (fa, Q) compresses onto that syllable as a leading note —
      //     confirmed by Bill from direct score examination. See §15/§16.
      //   Part 2 (cad): mi(Q) fa(Q) re(H) do(W), fixed anchor(mi)/final(do).
      //     CORRECTED (Jul 2026): this field previously held the stale
      //     pre-split 7-note combined array; the actual Part 2 figure is just
      //     these four notes. The dedicated cad2 handler hardcodes this
      //     directly and does not read this field. See §15.
      cad: ["mi", "fa", "re", "do"],
    },
  },
  4: {
    // Tone 4 Common Chant — Drillock & Ealy tutorial + live research session,
    // July 2026 (see tone_trainer_tone4_analysis.md in repo root for full
    // worked-example evidence behind every entry below). Rotation: A, B, C
    // used once each at sticheron start, then D·E·F rotate — see ROT_DEFS[4].
    //
    // PHRASE E IS NOT YET FULLY GENERAL. Its dedicated pointLine() guard
    // (below, in ../pointing.js) handles the confirmed 0/1/2-bracket cases;
    // 3+ brackets falls through to distribute() on this cad figure as an
    // honestly-labeled best-effort, same convention as Tone 1 Phrase D's own
    // untested-case fallback. The director, per direct confirmation, never
    // brackets more than two points per verse, so 3+ is expected to be
    // theoretical, not a real gap — but it is not verified against any
    // example and should not be treated as confirmed.
    //
    // PHRASE F IS INTENTIONALLY NO-INTONATION ONLY. The tutorial documents a
    // with-intonation variant (do(H) accent, do(Q) lead-ins), but every real,
    // complete verse example found this session (5 of 5) used the
    // no-intonation variant instead; the with-intonation form was only ever
    // seen in the tutorial's own generic schematic, never in real chant. The
    // trigger condition for the with-intonation variant is unknown. If a
    // future session finds a real verse that uses it, PH_DEFS[4].F will need
    // to become a variant-aware entry (similar to how Phrase E needed
    // dedicated logic) rather than the plain entry below.
    A: {
      recite: "ti", inton: false, prep: null,
      // Single-pitch cadence: anchor + all trailing syllables on do.
      // distribute(["do"], n) handles every count; duration template
      // (H at count1/2, H-Q-H at count3) falls out of the standard engine.
      cad: ["do"],
    },
    B: {
      recite: "re", inton: false, prep: null,
      // Anchor sits ON the reciting pitch (re) — duration change (Q→H) is
      // the only signal the cadence has begun, same shape as Tone 1 B.
      // Fill duration at count=3 is Q (not H) — confirmed different from
      // Tone 1's Phrase B, which keeps fills at H through count=3. Real,
      // tone-specific difference, not ported from Tone 1.
      // KNOWN OPEN ITEM: "his greeting '[Rejoice.]'" — a non-monosyllabic,
      // phrase-final stressed word not becoming the anchor. Director
      // Pointing territory (semantic-weight override), not auto-detected —
      // same disposition as Tone 1's own documented trailing-word cases.
      cad: ["re", "do"],
    },
    // C is NOT a plain data entry — its intonation (variable-length stepping
    // prep, mi-accent, optional mi-extension, variable-length reciting body)
    // needs the dedicated pointLine() guard in ../pointing.js. This entry
    // supplies recite/cad for that guard to use once it reaches the cadence,
    // which reuses the shared distribute() exactly like every other phrase.
    C: {
      recite: "do", inton: true, prep: null,
      cad: ["re", "do"], // identical to B's cadence, confirmed by score evidence
    },
    D: {
      recite: "do", inton: false, prep: null,
      // Ascending cadence — ti·do·re rises PAST the reciting tone (do),
      // the only phrase in this tone whose cadence resolves above its own
      // reciting pitch (Phrase E's is the mirror image, resolving below).
      // distribute(["ti","do","re"], 4) → ti,do,do,re — verified against
      // "creation of all." 2-syllable floor ("used for two or more
      // syllables" per tutorial) is untested; not blocking.
      cad: ["ti", "do", "re"],
    },
    // E is NOT a plain data entry — see the dedicated pointLine() guard.
    // This cad figure is used both by that guard (for its 1-bracket and
    // fallback cases, via the shared distribute()) and as the fallback
    // figure for the untested 3+-bracket case.
    E: {
      recite: "re", inton: false, prep: null,
      cad: ["do", "re", "mi", "re", "do", "ti"],
    },
    F: {
      recite: "do", inton: false, prep: null,
      // No-intonation only — see the header note above this block.
      // Cadence identical to C/B. One duration data point ("childbearing")
      // showed a single fill at H rather than Q; not yet enough evidence
      // to treat as a settled rule, logged in the research doc as open.
      cad: ["re", "do"],
    },
    // Final is NOT a plain data entry — its fixed two-note descending prep
    // (do, ti) needs the dedicated pointLine() guard, since the standard
    // path's prep mechanism only supports a single pitch. This entry
    // supplies cad for that guard's shared distribute() call.
    Final: {
      recite: "re", inton: false, prep: null,
      // do,ti prep is NOT encoded here — see the dedicated guard.
      // Close is expected to reliably be W: the Final Phrase is, by the
      // confirmed rotation rule, always the sticheron's actual last line,
      // so unlike every other phrase's instance-by-instance finality
      // question, its finality is structural, not probabilistic.
      cad: ["do", "ti", "la"],
    },
  },
  5: {
    // Tone 5 Common Chant — Drillock & Ealy tutorial (pp. 37–43) + live
    // research session, July 2026 (see tone_trainer_tone5_analysis.md in the
    // repo root for the full worked-example evidence behind every entry).
    // Rotation: pure A·B·C cycle, last line Final — see ROT_DEFS[5].
    // Reference pitch confirmed: re = G4, F major → do = F4 IS the notated
    // tonic (unlike Tone 3; like Tones 1/2/4) — shared OFF/notation tables apply.
    //
    // ARCHITECTURE (per Tone 3's §22 isolation principle): every phrase below
    // is handled by its own dedicated pointLine() branch in ../pointing.js,
    // emitting explicit per-pitch `durs` — none route through shared
    // distribute() or the twin duration engines' generic cad paths. The cad
    // arrays here are reference documentation of each phrase's fixed figure
    // (and the honest-fallback figure for degenerate Final cases); the
    // dedicated handlers hardcode the same values directly.
    //
    // Duration defaults follow the TUTORIAL's plain values (Bill's ruling):
    // the LIC score's dotted intonation accents (H· on "Lord,"/"ceive"/
    // "Let"/"eve" — 6/6 LIC instances) are read as special emphasis on those
    // verses, NOT auto-rendered.
    // PROVISIONAL close rule (A and B only): close syllable ending "!" → W.
    // Fits all 10 confirmed Tone 5 close data points (me!/Lord!/Thee!/fice!
    // all W; every non-! close H or H·) — but Tone 4's own data shows "!"
    // does NOT predict W there, so this is a per-tone empirical rule,
    // flagged for Bill's review, not a cross-tone principle.
    A: {
      // Same-pitch intonation: re(H) on the first accented syllable,
      // unaccented lead-ins re(Q) (like Tone 4 F's duration-only intonation,
      // NOT Tone 4 C's two-pitch approach). Cadence mi(H)→do: a DIRECT
      // descending third, no passing re (confirmed). Fills on do — the CLOSE
      // pitch, not the anchor. A is the only Tone 5 phrase with close-pitch
      // fill; B and C fill on their anchors — per-phrase rules, never ported.
      // Anchor stretches to H· when EXACTLY ONE fill follows (rhythmic
      // balancing, Bill-ruled): "prayer"/"sac" H· at 1 fill; H at 0/2/3 fills.
      recite: "re", inton: true, prep: null,
      cad: ["mi", "do"],
    },
    B: {
      // Begins directly on the reciting tone. Anchor mi(H) sits ON the
      // reciting pitch (the Q→H duration shift is the only cadence signal
      // until the close), fills mi(Q), close re(H). KNOWN OPEN ITEMS: the
      // 0-fill mid-unit close showed H· once ("in-cense," — balancing on the
      // close side?) — ONE data point, deliberately NOT encoded until a
      // second example confirms it. No 1-fill B cadence seen yet (whether B
      // stretches its anchor like A does is untested).
      recite: "mi", inton: false, prep: null,
      cad: ["mi", "re"],
    },
    C: {
      // Same-pitch intonation as A (re/H accent, re/Q lead-ins). Single prep
      // ti(Q) stepping DOWN immediately before the cadence — with a SLUR
      // rule: an ACCENTED one-syllable word in the prep position takes
      // re(Q)+ti(Q) as a 2-note slur ("born", confirmed) where an unaccented
      // syllable takes the bare ti(Q) ("of", "Thee," — pronouns read weak).
      // Cadence do·ti·la: anchor do is H· (dotted) UNLESS do(Q) fills are
      // absorbing syllables, then plain H (Bill's correction — the same
      // rhythmic-balancing mechanism as A's anchor; "God" is H· in
      // "born God the Word" and plain H in "Ark of God goes to her rest",
      // a perfect minimal pair). Cadence ti is always Q; close la(H).
      // 2-syllable compression: do(H·)+ti(Q) slur on the anchor syllable
      // ("hab-i-ta-tions", "ra", "hear"), close la at H· in both LIC
      // instances (the tutorial's own snippet prints plain H — the same
      // tutorial-prints-plain / LIC-score-elongates split as the intonation
      // emphasis; the LIC value is encoded since the LIC preset is the
      // verification target). Close at unit end (// / final) UNVERIFIED for
      // C — no example seen; stays H/H·, flagged in the analysis doc.
      recite: "re", inton: true, prep: "ti",
      cad: ["do", "ti", "la"],
    },
    Final: {
      // TWO-ANCHOR architecture (dedicated handler in ../pointing.js):
      //   First anchor:  re(H) on the SECOND-TO-LAST internal accent — a
      //     genuinely new anchor rule (Tones 1–4 Finals anchor on the last
      //     internal accent).
      //   Elastic run:   do(Q) per syllable between the two accents; with
      //     ZERO in-between syllables a single do(H) folds into the
      //     first-anchor slur ("[Hear]" = mi/Q+re/H+do/H when no reciting
      //     body exists — the reciting pitch folds in too, like Tone 4's
      //     identical Final case); with ONE in-between syllable the anchor
      //     takes re(H)+do(Q) slurred and the syllable takes do(Q)
      //     ("stan-tial" — n+1 do's, the one anomaly in the elastic ladder,
      //     encoded as score-confirmed; see the analysis doc's open item).
      //   Second anchor: ti(H) ON the last internal accent, opening a slur
      //     that absorbs the do(Q)·ti(Q) tail as syllable count requires; at
      //     ONE trailing syllable the compression is WORD-BOUNDARY driven:
      //     trailing syllable inside the accented word → ti(H)+do(Q) slur on
      //     the accent ("Dev-il", "Trin-i"); trailing is a separate word →
      //     plain ti(H) on the accent, do(Q)+ti(Q) slurred on the trailing
      //     word ("me, O" — twice-confirmed in the LIC score).
      //   Close:         la(W) — structurally guaranteed finality.
      // Fallbacks (fewer than 2 accents, or >2 trailing syllables after the
      // last accent) fall through to the standard single-anchor path with
      // this cad figure via shared distribute() — honest best-effort, same
      // convention as Tone 4 Phrase E's own untested-case fallback.
      recite: "mi", inton: false, prep: null,
      cad: ["re", "do", "ti", "do", "ti", "la"],
    },
  },
};

// ── PHRASE ROTATION ─────────────────────────────────────────────────────────────
// ROT_DEFS: keyed by tone number. Each entry is either:
//   - an array: simple cycle (e.g. Tone 1, 3)
//   - a function (i, total) => phrase: for tones with non-uniform rotation
//
// Tone 2 rule (Drillock & Ealy tutorial p.1):
//   "The first phrase (A) is only used for the first textual line of the sticheron.
//    Phrases B, C, and D are then sung in rotation."
//   9-line example: A B C D B C D B Final
//   i=0 → A; i≥1 → BCD cycle: ["B","C","D"][(i-1) % 3]
//
// CONTRACT for rotation functions: the caller (phraseForLine / blockLinePhrase)
// always handles the Final case before invoking the function, so rotation
// functions only ever receive non-final line indices. Do not add Final handling
// inside a rotation function — it would be dead code.
export const ROT_DEFS = {
  1: ["A", "B", "C", "D"],
  2: (i, _total) => i === 0 ? "A" : ["B","C","D"][(i - 1) % 3],
  3: ["A", "B"],
  // Tone 4 rule (Drillock & Ealy Common Chant tutorial):
  //   "The first three phrases, A, B, and C are used only once, at the
  //    beginning of a sticheron, then D, E, and F are sung in rotation up
  //    to the last line of the text for the Final Phrase."
  //   9-line example: A B C D E F D E Final
  4: (i, _total) => i === 0 ? "A" : i === 1 ? "B" : i === 2 ? "C" : ["D","E","F"][(i - 3) % 3],
  // Tone 5 rule (Drillock & Ealy Common Chant tutorial, Bill-verified):
  //   "The sticheron melody for Tone 5 consists of three phrases (A, B, C,)
  //    which are sung in rotation up to the last line of the sticheron,
  //    which has its own independent phrase."
  //   8-line example: A B C A B C A Final — a plain cycle, so the simple
  //   array form suffices (Final handled by the caller, per the CONTRACT).
  5: ["A", "B", "C"],
};
// phraseForLine: accepts active rotation (array OR function) as third argument.
// Last line is always Final.
export const phraseForLine = (i, total, rot) => {
  if (i === total - 1) return "Final";
  if (typeof rot === "function") return rot(i, total);
  return rot[i % rot.length];
};
