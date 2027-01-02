/**
 * test_director_marks.mjs
 *
 * Pointing by click (src/lib/director-marks.js): a click on a syllable is written
 * into the hymn's text and read back, in every active tone. Checks that
 *   - each possible click marks, confirms or clears exactly its own syllable, divides
 *     no word differently, and leaves every other character of the text alone;
 *   - the machine's drafts are its own pointing, and go black only as they should;
 *   - a word split holds through marks, in plain text and in pointed text;
 *   - drafts keep their places while the text is typed in.
 *
 * Usage: node tools/test_director_marks.mjs
 */
import { readFileSync } from "fs";
import { PH_DEFS, ROT_DEFS } from "../src/lib/phrase-defs.js";
import { pointLine } from "../src/lib/pointing.js";
import {
  parseTruthLines, autoEncodeLines, writeLine, toggleMark, draftMachineMarks, splitWord, carryDrafts,
} from "../src/lib/director-marks.js";

const load = (f) => JSON.parse(readFileSync(new URL(`../public/lexicon/${f}`, import.meta.url), "utf8"));
const lexicon = { ...load("syllable-table.json"), ...load("name-residue.json") };

const OLGA = `God has chosen a humble mother from Alaska
to be an example for all the servants of God;
He has given us Saint Olga as a helper in afflictions
and as a guide to leading a life of sacrificial love.
Therefore we entreat thee, O holy mother Olga:
pray that we, thy sinful children, may be saved
and rejoice with thee in the Kingdom of Heaven.`;
// Punctuation, line marks, hyphens, an archaic verb, a repeated syllable, an odd gap.
const HARD = `"O Life-giving Lord,"  Thou lovest mankind! |
Hosanna, hosanna in the highest; |
Thou entreatest banana — the - own Lord's own;//
have mercy on us.`;

let pass = 0, fail = 0;
const ok = (cond, what) => { if (cond) pass++; else { fail++; if (fail <= 20) console.log(`✗ ${what}`); } };
const same = (a, b, what) => ok(JSON.stringify(a) === JSON.stringify(b), `${what}\n    got  ${JSON.stringify(a)}\n    want ${JSON.stringify(b)}`);
const shape = (ls) => ls.map((l) => l.words.map((w) => w.sylls.map((s) => s.text)));
const marks = (ls) => ls.map((l) => l.words.map((w) => w.sylls.map((s) => (s.accent ? (s.draft ? "d" : "D") : "."))));
const bare = (t) => t.replace(/[[\]·]/g, "");
const redAre = (text, drafts) => drafts.every((d) => text[d] === "[");

for (const tone of Object.keys(PH_DEFS).map(Number)) {
  const rot = ROT_DEFS[tone], PH = PH_DEFS[tone];
  const read = (t, d) => parseTruthLines(t, lexicon, rot, d);
  for (const [name, plain] of [["Olga", OLGA], ["hard", HARD]]) {
    const at = `T${tone} ${name}`;
    const start = read(plain, []);
    const drafted = draftMachineMarks(plain, [], lexicon, PH, tone);
    const lines = read(drafted.text, drafted.drafts);

    same(bare(drafted.text), plain, `${at}: drafting changes only brackets`);
    same(shape(lines), shape(start), `${at}: drafting divides no word differently`);
    const machine = autoEncodeLines(start, lexicon, PH, tone);
    same(lines.map((l) => l.words.map((w) => w.sylls.map((s) => s.accent))),
         machine.map((l) => l.words.map((w) => w.sylls.map((s) => s.accent))), `${at}: the drafts are the machine's pointing`);
    const sung = (ls) => ls.map((l) => pointLine(l, PH, tone).map((r) => r.pitches.join("·")));
    same(sung(lines), sung(machine), `${at}: drafts sing as the machine sings`);
    ok(lines.every((l) => l.words.every((w) => w.sylls.every((s) => s.accent === s.draft))), `${at}: every machine mark is a draft`);
    same(draftMachineMarks(drafted.text, drafted.drafts, lexicon, PH, tone), drafted, `${at}: drafting twice changes nothing`);

    // Every click, from plain text and from the drafts.
    for (const from of [{ text: plain, drafts: [] }, drafted]) {
      const before = read(from.text, from.drafts);
      before.forEach((l, li) => l.words.forEach((w, wi) => w.sylls.forEach((s, si) => {
        const where = `${at} ${li + 1}:${w.display}/${s.text}`;
        const want = marks(before);
        if (s.accent && s.draft) want[li][wi][si] = "D";
        else if (s.accent) want[li][wi][si] = ".";
        else want[li][wi] = want[li][wi].map((m, i) => (i === si ? "D" : m === "d" ? "." : m));
        const after = toggleMark(from.text, from.drafts, lexicon, li, wi, si);
        const now = read(after.text, after.drafts);
        same(marks(now), want, `${where}: marks`);
        same(shape(now), shape(before), `${where}: word division`);
        same(bare(after.text), plain, `${where}: the rest of the text`);
        ok(redAre(after.text, after.drafts), `${where}: drafts sit on brackets`);
        // The line still points, one role to a syllable.
        now.forEach((ln) => same(pointLine(ln, PH, tone).map((r) => r.text), ln.words.flatMap((x) => x.sylls.map((y) => y.text)), `${where}: a role for each syllable`));
      })));
    }

    // Every syllable of every word at once: marks never displace each other.
    let all = { text: plain, drafts: [] };
    start.forEach((l, li) => l.words.forEach((w, wi) => w.sylls.forEach((_, si) => { all = toggleMark(all.text, all.drafts, lexicon, li, wi, si); })));
    ok(marks(read(all.text, all.drafts)).flat(2).every((m) => m === "D"), `${at}: all syllables marked together`);
    same(shape(read(all.text, all.drafts)), shape(start), `${at}: all marked, division holds`);
    start.forEach((l, li) => l.words.forEach((w, wi) => w.sylls.forEach((_, si) => { all = toggleMark(all.text, all.drafts, lexicon, li, wi, si); })));
    same(all, { text: plain, drafts: [] }, `${at}: all marks off gives the text back`);
  }
}

// ── The cases by name ─────────────────────────────────────────────────────────
{
  const d = draftMachineMarks(OLGA, [], lexicon, PH_DEFS[4], 4);
  const line = (x, n) => x.text.split("\n")[n];
  same(line(d, 0), "God has chosen a humble mother from [A]laska", "the machine's Alaska");
  const c = toggleMark(d.text, d.drafts, lexicon, 0, 7, 1);
  same([line(c, 0), c.drafts.length], ["God has chosen a humble mother from A[las]ka", d.drafts.length - 1], "a click moves the machine's mark within the word");
  const confirm = toggleMark(d.text, d.drafts, lexicon, 0, 7, 0);
  same([confirm.text, confirm.drafts.length], [d.text, d.drafts.length - 1], "a click on a red mark confirms it");

  same(parseTruthLines("the ser[vants] [of] [God];", lexicon)[0].words.map((w) => w.sylls.map((s) => s.text + (s.accent ? "'" : ""))),
       [["the"], ["ser", "vants'"], ["of'"], ["God'"]], "typed letters keep their capitals");
  const two = parseTruthLines("[sac]ri[fi]cial", lexicon)[0].words[0];
  same(two.sylls.map((s) => s.accent), [true, false, true, false], "two marks in one word");
  same(writeLine({ words: [two] }).text, "[sac]ri[fi]cial", "two marks written back");

  const parts = (t) => parseTruthLines(t, lexicon)[0].words[0].sylls.map((x) => x.text + (x.accent ? "'" : ""));
  same(parts("Life-giving"), ["Life-", "giv", "ing"], "a hyphenated word keeps all its syllables");
  same(parts("[Life]-giving"), ["Life-'", "giv", "ing"], "a mark before the hyphen");
  same(parts("thrice-[bless]ed"), ["thrice-", "bless'", "ed"], "a mark after the hyphen");

  // Splitting
  const s = splitWord(OLGA, [], lexicon, 0, 5, [4]);
  same(s.text, OLGA.replaceAll("mother", "moth·er"), "a split follows the word through the hymn");
  const m = toggleMark(s.text, s.drafts, lexicon, 0, 5, 0);
  same(line(m, 0), "God has chosen a humble [moth]·er from Alaska", "a mark on a split word");
  same(splitWord(m.text, m.drafts, lexicon, 0, 5, [3]).text.split("\n")[0], "God has chosen a humble [mot]·her from Alaska", "the mark keeps its vowel when the split moves");
  same(line(splitWord(m.text, m.drafts, lexicon, 0, 7, [5]), 0), "God has chosen a humble [moth]·er from Alask·a", "three syllables to two");
  same(parseTruthLines("Heaven·ly love·d", lexicon)[0].words.map((w) => w.sylls.map((x) => x.text)), [["Heaven", "ly"], ["love", "d"]], "dots decide over the lexicon");
  same(autoEncodeLines(parseTruthLines(s.text, lexicon, ROT_DEFS[4]), lexicon, PH_DEFS[4], 4)[0].words[5].sylls.map((x) => x.text), ["moth", "er"], "the machine sings the director's split");
  const ds = splitWord(d.text, d.drafts, lexicon, 0, 7, [4]);
  same([line(ds, 0), ds.drafts.length], ["God has chosen a humble mother from [Alas]·ka", d.drafts.length], "a draft stays a draft through a split");

  // Typing
  const edit = (after) => carryDrafts(d.text, after, d.drafts);
  const front = "Glory. " + d.text;
  ok(redAre(front, edit(front)) && edit(front).length === d.drafts.length, "typing before the drafts moves them along");
  const end = d.text + " Amen.";
  same(edit(end), d.drafts, "typing after the drafts leaves them");
  const typed = d.text.replace("[A]laska", "A[las]ka");
  ok(redAre(typed, edit(typed)) && edit(typed).length === d.drafts.length - 1, "a bracket typed over a draft is the director's");
  same(edit(""), [], "clearing the text clears the drafts");

  // A mark around several words
  same(marks(parseTruthLines("O [hear me] Lord", lexicon))[0].flat().join(""), ".DD.", "a bracket around two words marks both");
}

console.log(`\ndirector marks: ${pass} checks passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
