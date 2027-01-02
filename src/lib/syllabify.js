// ── SYLLABIFICATION + BRACKET-PARSE LAYER (extracted from tone-trainer.jsx) ───
// Pure text→sylls and director-mark parsing. No React, no component state; the
// lexicon is always passed as an argument. Extracted (Pass 2) so the component
// AND tools/test_pointing_paths.mjs share the SAME implementation — retiring the
// replicated copy that previously had to be hand-synced.
//
// Layered: syllabifyRules / lookupWord / syllabifyWithSource / wordFromDisplay
// (text→sylls), then bracketSpanToSyllIdx / syllabifyWithDirectorMark /
// parseBracketWord (director-mark → which syllable carries the accent).
// syllabifyWithDirectorMark is the shared core of BOTH pointing paths (bracket
// textarea + docx underline); the underline path in the component imports it too.

export function syllabifyRules(word) {
  const m = word.match(/[A-Za-z']+/);
  if (!m) return [word];
  const core = m[0];
  const lead = word.slice(0, m.index);
  const trail = word.slice(m.index + core.length);
  const lower = core.toLowerCase();
  const isV = (c) => "aeiouy".includes(c);
  const groups = [];
  let i = 0;
  const n = lower.length;
  while (i < n) {
    if (isV(lower[i]) && !(lower[i] === "y" && i === 0)) {
      let j = i;
      while (j < n && isV(lower[j])) j++;
      groups.push([i, j - 1]);
      i = j;
    } else i++;
  }
  if (groups.length <= 1) return [word];
  const breaks = [];
  for (let g = 0; g < groups.length - 1; g++) {
    const vEnd = groups[g][1];
    const nextV = groups[g + 1][0];
    const cc = nextV - vEnd - 1;
    let s;
    if (cc <= 0) s = nextV;
    else if (cc === 1) s = nextV - 1;
    else s = vEnd + 1 + Math.floor(cc / 2);
    breaks.push(s);
  }
  let sylls = [];
  let prev = 0;
  breaks.forEach((b) => { sylls.push(core.slice(prev, b)); prev = b; });
  sylls.push(core.slice(prev));
  if (sylls.length > 1) {
    const last = sylls[sylls.length - 1].toLowerCase();
    if (/^[^aeiou]*e$/.test(last) && !/^[^aeiouy]*le$/.test(last)) {
      sylls[sylls.length - 2] += sylls.pop();
    }
  }
  sylls[0] = lead + sylls[0];
  sylls[sylls.length - 1] += trail;
  return sylls;
}

export const STOP = new Set(
  ("the a an of to and in on for with is am are be by at from as us him her them we i you " +
   "he she it our your his my thy thine that this whose whom who which but or nor so yet o").split(/\s+/)
);

// Heuristic stress fallback — only used for words not in the lexicon.
export function guessStressHeuristic(wordDisplay, sylls, idx) {
  const lw = wordDisplay.toLowerCase().replace(/[^a-z]/g, "");
  if (sylls.length === 1) return idx === 0 ? !STOP.has(lw) : false;
  return idx === 0;
}

// The lexicon supplies WHERE a word divides; the letters shown are always the ones
// the user typed. Returns `word` cut at the same places as `sylls`, so the pieces
// join back to `word` exactly (capitals, apostrophes and hyphens included).
function cutLike(word, sylls) {
  const isLetter = (ch) => /[A-Za-z]/.test(ch);
  let p = 0;
  return sylls.map((s, i) => {
    const from = p;
    if (i === sylls.length - 1) { p = word.length; return word.slice(from); }
    let n = [...s].filter(isLetter).length;
    while (p < word.length && n > 0) { if (isLetter(word[p])) n--; p++; }
    while (p < word.length && !isLetter(word[p])) p++;
    return word.slice(from, p);
  });
}

// lookupWord: returns {sylls, stressIdx, src, confirmed} or null.
// lexicon is the merged table+residue object passed from component state.
export function lookupWord(word, lexicon) {
  if (!lexicon) return null;
  const key = word.toLowerCase().replace(/[^a-z]/g, "");
  if (!key) return null;
  const entry = lexicon[key];
  if (!entry) return null;
  return {
    sylls: cutLike(word, entry.sylls),
    stressIdx: entry.stressIdx ?? 0,
    src: entry.src || "residue",
    confirmed: entry.confirmed !== false,
  };
}

// syllabifyWithSource: returns {sylls, stressIdx, source} where source ∈
// "table" (CMU-confirmed) | "residue" (unconfirmed) | "archaic" | "rule"
export function syllabifyWithSource(wordDisplay, lexicon) {
  // A compound the lexicon does not hold whole ("Life-giving") divides at its hyphen,
  // each part on its own; the stress is the first part's.
  if (/[A-Za-z]-[A-Za-z]/.test(wordDisplay) && !lookupWord(wordDisplay, lexicon)) {
    const parts = wordDisplay.split(/(?<=[A-Za-z]-)(?=[A-Za-z])/).map((p) => syllabifyWithSource(p, lexicon));
    return { ...parts[0], sylls: parts.flatMap((p) => p.sylls) };
  }
  const m = wordDisplay.match(/[A-Za-z']+/);
  const core = m ? m[0] : wordDisplay;
  const lead = m ? wordDisplay.slice(0, m.index) : "";
  const trail = m ? wordDisplay.slice(m.index + core.length) : "";
  // 1. Lexicon lookup
  const entry = lookupWord(core, lexicon);
  if (entry) {
    const sylls = entry.sylls.map((s, i) => {
      return (i === 0 ? lead : "") + s + (i === entry.sylls.length - 1 ? trail : "");
    });
    const src = (entry.src === "residue" || !entry.confirmed) ? "residue" : "table";
    return { sylls, stressIdx: entry.stressIdx, source: src };
  }
  // 2. Archaic -est/-eth rule
  if (/[^aeiouy](est|eth)$/i.test(core)) {
    const stem = core.slice(0, -3);
    const suf = core.slice(-3);
    const stemSylls = syllabifyRules(stem);
    const sylls = [...stemSylls, suf];
    if (sylls.length > 0) {
      sylls[0] = lead + sylls[0];
      sylls[sylls.length - 1] += trail;
    }
    return { sylls, stressIdx: 0, source: "archaic" };
  }
  // 3. Rule fallback
  const sylls = syllabifyRules(wordDisplay);
  return { sylls, stressIdx: null, source: "rule" };
}

// Build a word object from display text using the lexicon (or rules).
// Returns {display, sylls:[{text, accent}]} where accent comes from stressIdx.
export function wordFromDisplay(wordDisplay, lexicon) {
  const { sylls, stressIdx, source } = syllabifyWithSource(wordDisplay, lexicon);
  const mappedSylls = sylls
    .map((t, i) => {
      const clean = t.replace(/[^A-Za-z''-]/g, "");
      if (!clean) return null;   // drop pure-punctuation fragments
      return {
        text: clean,
        accent: stressIdx !== null
          ? i === stressIdx
          : guessStressHeuristic(wordDisplay, sylls, i),
        source,
      };
    })
    .filter(Boolean);
  if (!mappedSylls.length) return null;  // whole token was punctuation
  return { display: wordDisplay, sylls: mappedSylls };
}

export function bracketSpanToSyllIdx(core, bracketStart, bracketEnd, sylls) {
  const isVowel = (c) => "aeiouy".includes(c.toLowerCase());
  // Build syllable character ranges within `core`.
  const syllRanges = [];
  let pos = 0;
  for (const s of sylls) {
    syllRanges.push({ start: pos, end: pos + s.length - 1 });
    pos += s.length;
  }
  // Find nuclei (first char of each vowel run) in the bracket span.
  let k = bracketStart;
  while (k <= bracketEnd) {
    if (isVowel(core[k])) {
      // This is a nucleus — find which syllable it belongs to.
      const idx = syllRanges.findIndex((r) => k >= r.start && k <= r.end);
      if (idx >= 0) return idx;
      while (k <= bracketEnd && isVowel(core[k])) k++;
    } else k++;
  }
  // No nucleus in bracket span — fallback: syllable with most overlapping chars.
  let max = 0, best = 0;
  syllRanges.forEach((r, si) => {
    const lo = Math.max(r.start, bracketStart);
    const hi = Math.min(r.end, bracketEnd);
    const ov = Math.max(0, hi - lo + 1);
    if (ov > max) { max = ov; best = si; }
  });
  return best;
}

// syllabifyWithDirectorMarks — shared core of both pointing paths.
//
// Both paths reduce to the same question:
//   "Given a word core and its marked spans ([start, end] char offsets), what are
//    the syllables, and which syllable does each mark fall on?"
// The bracket path derives the spans from [ ] positions, the docx path from
// underlined characters.
//
// Rules:
//   1. The whole word marked: lexicon syllables, accent on the lexicon stress.
//   2. Otherwise a mark says WHICH syllable is accented, not where to divide. The
//      ordinary division (syllabifyWithSource) is used when every mark is exactly
//      one of its syllables; if not, the lexicon or the letter rules, each mark
//      going to the syllable holding its first vowel.
//   3. Those give one syllable only: the marks themselves are the division.
//
// Returns { sylls: string[], accents: number[] } with one accent per span, in order.
export function syllabifyWithDirectorMarks(core, spans, lexicon) {
  const entry = lookupWord(core, lexicon);
  // A compound the lexicon does not hold whole: each part with its own marks.
  if (!entry && /[A-Za-z]-[A-Za-z]/.test(core) && !(spans.length === 1 && spans[0][0] <= 0 && spans[0][1] >= core.length - 1)) {
    const sylls = [], accents = spans.map(() => -1);
    let from = 0;
    for (const part of core.split(/(?<=[A-Za-z]-)(?=[A-Za-z])/)) {
      const to = from + part.replace(/-$/, "").length - 1;
      // a mark belongs to the part it begins in
      const mine = spans.map(([s, e], k) => ({ k, s: Math.max(0, s), e })).filter(({ s }) => s >= from && s < from + part.length);
      const one = mine.length
        ? syllabifyWithDirectorMarks(part.replace(/-$/, ""), mine.map(({ s, e }) => [Math.min(s, to) - from, Math.min(e, to) - from]), lexicon)
        : { sylls: syllabifyWithSource(part, lexicon).sylls, accents: [] };
      mine.forEach(({ k }, n) => { accents[k] = sylls.length + one.accents[n]; });
      if (mine.length && part.endsWith("-")) one.sylls = one.sylls.map((t, i) => (i === one.sylls.length - 1 ? t + "-" : t));
      sylls.push(...one.sylls);
      from += part.length;
    }
    return { sylls, accents };
  }
  const base  = entry ? entry.sylls : syllabifyRules(core);
  const marks = spans.map(([s, e]) => [Math.max(0, s), Math.min(core.length - 1, e)]);

  if (marks.length === 1 && marks[0][0] === 0 && marks[0][1] === core.length - 1) {
    return { sylls: entry ? base : syllabifyWithSource(core, lexicon).sylls, accents: [entry ? entry.stressIdx : 0] };
  }
  const ordinary = syllabifyWithSource(core, lexicon).sylls;
  const exact = marks.map(([s, e]) => {
    let p = 0;
    return ordinary.findIndex((t) => { const from = p; p += t.length; return from === s && p - 1 === e; });
  });
  if (ordinary.length > 1 && exact.every((i) => i >= 0)) return { sylls: ordinary, accents: exact };
  if (base.length > 1) {
    return { sylls: base, accents: marks.map(([s, e]) => bracketSpanToSyllIdx(core, s, e, base)) };
  }
  const cuts = [...new Set([0, ...marks.flatMap(([s, e]) => [s, e + 1]), core.length])].sort((a, b) => a - b);
  const sylls = cuts.slice(0, -1).map((from, i) => core.slice(from, cuts[i + 1]));
  return { sylls, accents: marks.map(([s]) => cuts.indexOf(s)) };
}

// One marked span (the common case).
export function syllabifyWithDirectorMark(core, markStart, markEnd, lexicon) {
  const { sylls, accents } = syllabifyWithDirectorMarks(core, [[markStart, markEnd]], lexicon);
  return { sylls, accentIdx: accents[0] };
}

// The split mark: "Moth·er" divides the word where the dots stand, whatever the
// lexicon says.
export const SPLIT = "\u00B7";

// Parse one word token that may carry [bracket] marks and split dots.
// Returns:
//   cleanWord    the token without brackets or dots
//   bracketType  "none" | "whole" | "mid"
//   accents      syllable index of each mark, in order
//   markAt       token offset of each mark's "[" (or -1 when it opened in an earlier token)
//   accentIdx    the first accent, or -1
//   sylls        syllables of the word's letters (absent when unmarked and undotted)
//   split        true when the token carries split dots
export function parseBracketWord(token, lexicon) {
  let clean = "", open = -1, openAt = -1;
  const spans = [], dots = [];
  for (let i = 0; i < token.length; i++) {
    if (token[i] === "[") { open = clean.length; openAt = i; }
    else if (token[i] === "]") {
      spans.push([Math.max(0, open), clean.length - 1, openAt]);
      open = -1; openAt = -1;
    }
    else if (token[i] === SPLIT) dots.push(clean.length);
    else clean += token[i];
  }
  if (open >= 0) spans.push([open, clean.length - 1, openAt]);   // closes in a later token

  const none = { cleanWord: clean, accentIdx: -1, accents: [], markAt: [], bracketType: "none", split: false };
  const alphaMatch = clean.match(/[A-Za-z''-]+/);
  if (!alphaMatch) return none;
  const core = alphaMatch[0];
  const off = alphaMatch.index;

  // Spans and dots in core positions; one that holds no letter of the word is not a mark.
  const marks = spans
    .map(([s, e, at]) => ({ s: Math.max(0, s - off), e: Math.min(core.length - 1, e - off), at }))
    .filter(({ s, e }) => e >= s);
  const cuts = [...new Set(dots.map((d) => d - off).filter((d) => d > 0 && d < core.length))];
  const split = cuts.length > 0;
  if (!marks.length && !split) return none;

  let sylls, accents;
  if (split) {
    const at = [0, ...cuts, core.length];
    sylls = at.slice(0, -1).map((from, i) => core.slice(from, at[i + 1]));
    accents = marks.map(({ s, e }) => bracketSpanToSyllIdx(core, s, e, sylls));
  } else {
    ({ sylls, accents } = syllabifyWithDirectorMarks(core, marks.map(({ s, e }) => [s, e]), lexicon));
  }
  const whole = !split && marks.length === 1 && marks[0].s === 0 && marks[0].e === core.length - 1;
  return {
    cleanWord: clean,
    accentIdx: accents.length ? accents[0] : -1,
    accents,
    markAt: marks.map((m) => m.at),
    bracketType: !marks.length ? "none" : whole ? "whole" : "mid",
    sylls,
    split,
  };
}
