// ── DIRECTOR MARKS ────────────────────────────────────────────────────────────
// The pointing text is the one record of how a hymn is pointed. This module reads
// it into lines, writes marks and word splits back into it, and runs the machine's
// own accenter. Pure: no React, no component state. Shared by the trainer and
// tools/test_director_marks.mjs.
//
// Text grammar, one verse per line:
//   [syll]    an accented syllable. A word may carry several: [sac]ri[fi]cial
//   Moth·er   a split: the word divides at the dots, whatever the lexicon says
//   |  //     ordinary line end; penultimate line
//
// DRAFTS. A mark the machine wrote and the director has not confirmed is a draft.
// The text cannot say so itself, so drafts are kept beside it as the offsets of
// their "[" characters. carryDrafts() keeps the offsets true as the text is typed in.

import { STOP, SPLIT, lookupWord, syllabifyWithSource, parseBracketWord } from "./syllabify.js";
import { ROT_DEFS, phraseForLine } from "./phrase-defs.js";

const isLetter = (ch) => /[A-Za-z]/.test(ch);
const clean = (s) => s.replace(/[^A-Za-z''-]/g, "");

// ── READING ───────────────────────────────────────────────────────────────────

// The word tokens of one raw line with their offsets in the whole text, without
// the "//" and trailing "|" line marks.
function lineTokens(raw, base) {
  const toks = [...raw.replaceAll("//", "  ").matchAll(/\S+/g)]   // two for two: offsets hold
    .map((m) => ({ tok: m[0], at: base + m.index }));
  const last = toks[toks.length - 1];
  if (last) last.tok = last.tok.replace(/\|$/, "");
  return toks.filter(({ tok }) => tok);
}

// parseTruthLines: text → [{ phrase, barlineAfter, words }], brackets as the only
// accent authority (an unmarked word is unaccented). Each word keeps `at` and `len`,
// its place in the text, which the writers below use; each syllable carries
// { text, accent, source, draft }.
export function parseTruthLines(rawText, lexicon, rot, drafts = []) {
  const draftAt = new Set(drafts);
  const rows = [];
  let base = 0;
  rawText.split("\n").forEach((raw) => {
    const toks = lineTokens(raw, base);
    if (toks.length) rows.push({ toks, isPenultimate: raw.includes("//") });
    base += raw.length + 1;
  });

  return rows.map(({ toks, isPenultimate }, i) => {
    const isLast = i === rows.length - 1;
    const words = toks.map(({ tok, at }) => {
      const w = parseBracketWord(tok, lexicon);
      if (!isLetter(w.cleanWord)) return null;   // a dash standing alone is not sung
      // A mid-word mark or a split decides the division; otherwise the lexicon/rules.
      const texts = w.split || w.bracketType === "mid"
        ? w.sylls
        : syllabifyWithSource(clean(w.cleanWord) || w.cleanWord, lexicon).sylls;
      const sylls = texts
        .map((t, si) => {
          const text = clean(t);
          if (!text) return null;
          const m = w.accents.indexOf(si);
          const markAt = m < 0 ? -1 : w.markAt[m];
          const draft = markAt >= 0 && draftAt.has(at + markAt);
          // Some phrases (Tone 4 C and E) take their figure only from a director's
          // mark, source "truth". A draft is not one: it sings as the machine sings.
          return { text, accent: m >= 0, source: w.bracketType !== "none" && !draft ? "truth" : "auto", draft };
        })
        .filter(Boolean);
      if (!sylls.length) return null;
      return { display: w.cleanWord, sylls, split: w.split, at, len: tok.length };
    }).filter(Boolean);
    return {
      phrase: phraseForLine(i, rows.length, rot || ROT_DEFS[1]),
      words,
      barlineAfter: isLast ? "final" : isPenultimate ? "penultimate" : "single",
    };
  });
}

// ── WRITING ───────────────────────────────────────────────────────────────────

// One word back to text. Returns { text, drafts } with drafts as offsets within it.
// Brackets hug the letters, so punctuation stays outside them.
function writeWord(word) {
  const display = word.display || word.sylls.map((s) => s.text).join("");
  const letters = [...display].map((ch, i) => (isLetter(ch) ? i : -1)).filter((i) => i >= 0);
  const open = new Map(), close = new Set(), dot = new Set();
  let n = 0;
  word.sylls.forEach((s, si) => {
    const count = [...s.text].filter(isLetter).length;
    const first = letters[n], last = letters[n + count - 1];
    n += count;
    if (first === undefined || last === undefined) return;
    if (word.split && si > 0) dot.add(first);
    if (s.accent) { open.set(first, !!s.draft); close.add(last); }
  });
  let text = "";
  const drafts = [];
  [...display].forEach((ch, i) => {
    if (dot.has(i)) text += SPLIT;
    if (open.has(i)) { if (open.get(i)) drafts.push(text.length); text += "["; }
    text += ch;
    if (close.has(i)) text += "]";
  });
  return { text, drafts };
}

// A pointed line as bracketed text, { text, drafts }.
export function writeLine(line) {
  let text = "";
  const drafts = [];
  (line?.words || []).forEach((w, i) => {
    if (i) text += " ";
    const one = writeWord(w);
    one.drafts.forEach((d) => drafts.push(text.length + d));
    text += one.text;
  });
  return { text, drafts };
}

// Put new words in the place of old ones in the text. edits: [{ word, next }].
// Everything else in the text, spacing and line marks included, is left as it is.
function replaceWords(text, drafts, edits) {
  let out = text, marks = [...drafts];
  [...edits].sort((a, b) => b.word.at - a.word.at).forEach(({ word, next }) => {
    const end = word.at + word.len;
    const one = writeWord(next);
    const grow = one.text.length - word.len;
    marks = marks
      .filter((d) => d < word.at || d >= end)
      .map((d) => (d >= end ? d + grow : d))
      .concat(one.drafts.map((d) => word.at + d));
    out = out.slice(0, word.at) + one.text + out.slice(end);
  });
  return { text: out, drafts: marks.sort((a, b) => a - b) };
}

// A click on a syllable.
//   no mark         → the director's mark; the machine's unconfirmed guess elsewhere
//                     in the same word gives way to it
//   a draft mark    → confirmed
//   a director mark → taken off
export function toggleMark(text, drafts, lexicon, li, wi, si) {
  const word = parseTruthLines(text, lexicon, null, drafts)[li]?.words[wi];
  if (!word?.sylls[si]) return { text, drafts };
  const { accent, draft } = word.sylls[si];
  const sylls = word.sylls.map((s, i) => {
    if (i === si) return { ...s, accent: !accent || draft, draft: false };
    return !accent && s.draft ? { ...s, accent: false, draft: false } : s;
  });
  return replaceWords(text, drafts, [{ word, next: { ...word, sylls } }]);
}

// Every line that carries no mark takes the machine's marks, as drafts.
export function draftMachineMarks(text, drafts, lexicon, phDefs, tone) {
  const lines = parseTruthLines(text, lexicon, ROT_DEFS[tone], drafts);
  const machine = autoEncodeLines(lines, lexicon, phDefs, tone);
  const edits = [];
  lines.forEach((line, li) => {
    if (line.words.some((w) => w.sylls.some((s) => s.accent))) return;
    line.words.forEach((word, wi) => {
      const sylls = word.sylls.map((s, si) => {
        const on = machine[li].words[wi].sylls[si].accent;
        return { ...s, accent: on, draft: on };
      });
      if (sylls.some((s) => s.accent)) edits.push({ word, next: { ...word, sylls } });
    });
  });
  return replaceWords(text, drafts, edits);
}

// Divide a word at other places. cuts: counts of letters before each division,
// e.g. [4] for Moth·er; [] for one syllable. Every occurrence of the word in the
// text is divided the same way, and a mark stays with the vowel it was on.
export function splitWord(text, drafts, lexicon, li, wi, cuts) {
  const lines = parseTruthLines(text, lexicon, null, drafts);
  const target = lines[li]?.words[wi];
  if (!target) return { text, drafts };
  const keyOf = (w) => [...w.display].filter(isLetter).join("").toLowerCase();
  const key = keyOf(target);
  const edits = lines.flatMap((l) => l.words).filter((w) => keyOf(w) === key).map((word) => {
    const letters = [...word.display].filter(isLetter).join("");
    const at = [0, ...cuts, letters.length];
    const sylls = at.slice(0, -1).map((from, i) => ({ text: letters.slice(from, at[i + 1]), accent: false, draft: false }));
    let p = 0;
    word.sylls.forEach((s) => {
      const t = [...s.text].filter(isLetter).join("");
      if (s.accent) {
        const v = t.search(/[aeiouy]/i);
        const pos = p + Math.max(0, v);
        const i = at.findIndex((from, k) => pos >= from && pos < at[k + 1]);
        // where two marks meet in one syllable, a director's mark outranks a draft
        sylls[i] = { ...sylls[i], draft: sylls[i].accent ? sylls[i].draft && s.draft : s.draft, accent: true };
      }
      p += t.length;
    });
    return { word, next: { ...word, sylls, split: cuts.length > 0 } };
  });
  return replaceWords(text, drafts, edits);
}

// The text was typed in: keep each draft that stands outside the edited stretch.
// A bracket inside it has been typed by the director, so it is no longer a draft.
export function carryDrafts(before, after, drafts) {
  if (!drafts.length) return drafts;
  const max = Math.min(before.length, after.length);
  let head = 0;
  while (head < max && before[head] === after[head]) head++;
  let tail = 0;
  while (tail < max - head && before[before.length - 1 - tail] === after[after.length - 1 - tail]) tail++;
  return drafts
    .filter((d) => d < head || d >= before.length - tail)
    .map((d) => (d < head ? d : d + after.length - before.length));
}

// ── THE MACHINE ───────────────────────────────────────────────────────────────
// ── PHRASE-STRUCTURAL AUTO ACCENT ENGINE (v0.5.1) ──────────────────────────
// Takes a words array already syllabified (the lexicon has done its job), and the phrase type. Reads the existing `accent` flag as a STRESS
// CANDIDATE signal (is this syllable naturally stressed?), then applies the
// tutorial's phrase structural rules to mark exactly the right 1-2 syllables:
//
//   Anchor    (all phrases)    : last internally stressed syllable
//                                (with the existing monosyllable-final backup)
//   Intonation (Phrases A + C) : first stressed syllable
//
// Everything else gets accent = false.
// Accuracy ceiling = lexicon quality. Logic is phrase-structural, not word-level.
function autoAccentLine(words, phrase, PH, tone) {
  // Build flat syllable list, reading accent as "stressed" candidate.
  const flat = [];
  words.forEach((w, wi) => {
    w.sylls.forEach((s, si) => {
      flat.push({ text: s.text, stressed: s.accent, single: w.sylls.length === 1, wi, si });
    });
  });
  if (!flat.length) return words;

  const lastIdx = flat.length - 1;
  // Filter STOP-list words from anchor candidates. The lexicon marks function
  // words (the, from, or, as, this, he, our, etc.) as stressed, which causes
  // the backup rule to land on them. The STOP list is defined by grammatical
  // function — not test fixtures — so it is the correct filter here.
  // Note: "me" and "thee" are NOT in STOP and remain valid anchor candidates.
  // Guard: s.single ensures we only filter monosyllabic words. A syllable whose
  // text happens to spell a STOP word but belongs to a polysyllabic word (e.g.
  // "in" from "incense", "or" from "glory", "as" from "Pascha") must NOT be
  // filtered — it is a syllable fragment, not a function word.
  const stressedIdxs = flat
    .map((s, i) => (s.stressed && !(s.single && STOP.has(s.text.toLowerCase())) ? i : -1))
    .filter((i) => i >= 0);

  // ── Anchor: last internally stressed syllable ──────────────────────────
  let anchorIdx = lastIdx; // fallback: use last syllable if nothing is stressed
  if (stressedIdxs.length > 0) {
    let c = stressedIdxs[stressedIdxs.length - 1];
    // Last-internal backup: final stressed monosyllable → step back one.
    if (c === lastIdx && flat[lastIdx].single && stressedIdxs.length >= 2) {
      c = stressedIdxs[stressedIdxs.length - 2];
    }
    anchorIdx = c;
  }

  // ── Intonation: first stressed syllable (only for phrases where inton:true) ──
  let intonIdx = -1;
  if (PH[phrase] && PH[phrase].inton && stressedIdxs.length > 0) {
    const first = stressedIdxs[0];
    // Don't double-mark: if only one stressed syllable in the phrase it serves
    // as the anchor; no separate intonation mark.
    if (first !== anchorIdx) intonIdx = first;
  }

  // ── Tone 1 Phrase D: two-accent cadence (primary anchor + secondary accent) ──
  // Primary anchor (ti) = first stressed syllable → drives cadence boundary.
  // Secondary accent (re) = last internal stressed syllable (already anchorIdx).
  // Both must be in accentSet so pointLine() sees two marks and uses two-accent path.
  let phraseD1PrimaryIdx = -1;
  if (tone === 1 && phrase === "D" && stressedIdxs.length >= 2) {
    const c = stressedIdxs[0]; // first stressed syllable = primary anchor
    if (c !== anchorIdx) phraseD1PrimaryIdx = c;
  }

  // ── Tone 3 Final Phrase: two-anchor cadence (first anchor + second anchor) ──
  // The two-part cadence requires two internal accent marks (31/31 corpus instances).
  // Mark the second-to-last stressed syllable as the first cadence anchor.
  let firstAnchorIdx = -1;
  if (tone === 3 && phrase === "Final" && stressedIdxs.length >= 2) {
    let c = stressedIdxs[stressedIdxs.length - 2];
    // Apply the same monosyllable backup: if this candidate is the very last syllable
    // and a standalone monosyllable, step back once more.
    if (c === lastIdx && flat[lastIdx].single && stressedIdxs.length >= 3) {
      c = stressedIdxs[stressedIdxs.length - 3];
    }
    if (c !== anchorIdx) firstAnchorIdx = c;
  }

  // ── Rebuild words: accent = true only at anchor + intonation + first Final anchor ──
  const accentSet = new Set([anchorIdx]);
  if (intonIdx >= 0) accentSet.add(intonIdx);
  if (firstAnchorIdx >= 0) accentSet.add(firstAnchorIdx);
  if (phraseD1PrimaryIdx >= 0) accentSet.add(phraseD1PrimaryIdx);

  let fi = 0;
  return words.map((w) => ({
    ...w,
    sylls: w.sylls.map((s) => ({ ...s, accent: accentSet.has(fi++) })),
  }));
}

// autoEncodeLines: the machine's pointing of the same lines. It keeps the word
// divisions it is given (a director's split is not its business) and takes the
// stress of each word from the lexicon, matched by the syllable's text, or by the
// most shared letters where the two divide the word differently.
export function autoEncodeLines(lines, lexicon, PH, tone) {
  return lines.map((line) => {
    const words = line.words.map((w) => {
      const entry = lookupWord(clean(w.display), lexicon);
      let stressIdx = 0;
      if (entry) {
        const stressed = (entry.sylls[entry.stressIdx] || "").toLowerCase();
        stressIdx = w.sylls.findIndex((s) => s.text.toLowerCase() === stressed);
        if (stressIdx < 0) {
          const shared = w.sylls.map((s) => [...stressed].filter((c) => s.text.toLowerCase().includes(c)).length);
          stressIdx = shared.indexOf(Math.max(...shared));
        }
      }
      const source = entry ? (entry.src === "residue" || !entry.confirmed ? "residue" : "table") : "rule";
      return { display: w.display, split: w.split, sylls: w.sylls.map((s, i) => ({ text: s.text, accent: i === stressIdx, source })) };
    });
    return { phrase: line.phrase, barlineAfter: line.barlineAfter, words: autoAccentLine(words, line.phrase, PH, tone) };
  });
}
