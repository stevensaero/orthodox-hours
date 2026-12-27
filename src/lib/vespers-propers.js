// Vespers: which hymn stands at each movable place. Plain module, no React, so the
// gate (tools/test_menaion_v2_vespers.mjs) runs the same code the tool does.
//
// PRINTED FIRST (Bill, 14 Nov 2026). At every place the Menaion page is read
// before any rule is applied:
//   1. the page prints the hymn        -> that hymn
//   2. the page prints only a rubric   -> the Octoechos, in the tone the rubric names
//   3. the page prints nothing         -> Fekula's rule for the section
// The Sunday cycle (Saturday evening) is laid over all three, as ch. 1 directs.
// V1 went wrong here because it started at step 3.
//
// BUILT SO FAR: "Lord, I have cried" (stichera, Glory, Both now); the Aposticha
// (whose stichera, Glory, Both now); the Litiya (what the page prints, and no more);
// the troparia at the end (never a kontakion); the entrance and the readings.
import { ocaMate, stripCaret } from '../data/oca_hymns/index.js';

// ── "Prefer OCA texts" at Vespers (Bill, 15 Nov 2026) ────────────────────────
// Every resolver below takes an optional `oca`: the register mates of the hymns in
// play (Map<text key, OCA node>; hours-tool.jsx builds it from the Menaion day and
// the Octoechos tone). The service is decided from OUR books exactly as without it;
// then each hymn that was chosen is shown in the OCA's words where it has a matched
// OCA text and the tone agrees. Hymn by hymn: never what an OCA document appoints
// for the date. A group may therefore be mixed (ruled: "mix freely"); each hymn says
// whose words it is in. Psalm verses and aposticha verses are not hymns and are
// never touched.
//   x: a flat item { text, tone, ... } or a slot { tone, node: { text, ... } }.
//   The tone is the one the resolver worked out for the PLACE (a sticheron takes it
//   from the heading above its group), which is what the tone guard needs.
// A swapped item gains `oca: { id, from }` and keeps its path in our book.
// An OCA text carries its OWN tone (ruled 15 Nov 2026). The guard lets one through in
// another tone only where a person confirmed the match across tones; it is then sung
// in the OCA's tone, and the place says so.
const sung = (o) => (o.toneDiffers && o.tone != null ? { tone: o.tone } : {});
export function ocaWords(x, oca) {
  if (!x || !oca || x.oca || x.kind === 'verse') return x;
  if (x.node && typeof x.node.text === 'string') {
    if (x.node.source === 'oca') return x;
    const o = ocaMate(oca, { text: x.node.text, tone: x.tone ?? x.node.tone ?? null });
    return o ? { ...x, ...sung(o), oca: { id: o.id, from: o.from }, node: { ...x.node, text: stripCaret(o.text), tier: o.tier, director: o.director, pointed: o.pointed, source: 'oca', ours: x.node.text, ...sung(o) } } : x;
  }
  if (typeof x.text === 'string') {
    const o = ocaMate(oca, { text: x.text, tone: x.tone ?? null });
    return o ? { ...x, ...sung(o), oca: { id: o.id, from: o.from }, text: stripCaret(o.text), ours: x.text } : x;
  }
  return x;
}
const each = (list, oca) => (Array.isArray(list) ? list.map((x) => ocaWords(x, oca)) : list);

const ROMAN = { I: 1, II: 2, III: 3, IV: 4, V: 5, VI: 6, VII: 7, VIII: 8 };
const EVES = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri']; // the evening Vespers is sung on
const isText = (n) => !!n && typeof n.text === 'string';
export const rubricTone = (node) => {
  const m = isText(node) && node.text.match(/\bTone ([IV]+)\b/);
  return m ? ROMAN[m[1]] ?? null : null;
};

// c: a Menaion V2 commemoration; base: its path ('11-16.c0').
// eveDow: the evening of the week Vespers is sung on, 0 = Sunday evening ... 5 =
//   Friday evening, 6 = Saturday evening (the Sunday service).
// tone: the tone of the week that evening belongs to.
// octo: { sundayDogmatikon(tone), dogmatikon(tone), doxTheotokion(tone, eve), evening(tone, eve) }
// Returns { glory, bothNow, combined, rule, notes }. A slot is
//   { kind: 'doxasticon'|'feast'|'theotokion'|'dogmatikon'|'stavrotheotokion',
//     source: 'menaion'|'octoechos', tone, node, basis: 'printed'|'rubric'|'rule' }.
// `combined`: Glory and Both now are sung together before the one hymn in bothNow.
function _resolveLicClosers({ c, base, eveDow, tone, octo, order = null }) {
  const vname = c.great_vespers ? 'great_vespers' : 'vespers'; const v = c[vname] ?? {};
  const at = (key, node) => ({ ...node, path: `${base}.${vname}.${key}` });
  const notes = [];
  const printed = (key, kind) => (isText(v[key]) ? { kind, source: 'menaion', tone: v[key].tone ?? null, node: at(key, v[key]), basis: 'printed' } : null);
  const fromOcto = (kind, t, node, basis) => (node ? { kind, source: 'octoechos', tone: node.tone ?? t, node, basis } : null);
  const dox = printed('lic_glory', 'doxasticon');
  const closerKind = v.lic_closer?.type === 'of_the_feast' ? 'feast' : 'theotokion';
  const closer = printed('lic_closer', closerKind);
  const feast = closer?.kind === 'feast' ? closer : null;
  const theot = closer?.kind === 'theotokion' ? closer : null;
  const dogma = printed('dogmatikon', 'dogmatikon');
  const stavro = printed('lic_stavrotheotokion', 'stavrotheotokion');
  const named = rubricTone(v.lic_closer_rubric);
  const saturday = eveDow === 6; const friday = eveDow === 5;
  const eve = EVES[eveDow];
  const stavroEvening = eveDow === 2 || eveDow === 4; // Tuesday and Thursday evenings: Wednesday and Friday
  const theotokosFeast = c.kind === 'feast' && c.rank === 'great_feast';
  const high = ['doxology', 'polyeleos', 'vigil'].includes(c.rank);
  const out = (glory, bothNow, rule, combined = false) => ({ glory, bothNow, combined, rule, notes });

  // A great feast: Glory, Both now, the doxasticon of the feast, on any evening (ch. 1 §1E for Sunday).
  if (theotokosFeast && feast) return out(null, feast, 'Glory, Both now: the doxasticon of the feast, as the page prints it (Sunday: §1E, a feast of the Theotokos).', true);

  // A movable Sunday's page is Saturday evening's own: where it prints a Both now of the
  // forefeast, that is sung and not the dogmatikon (12-18B from 20 December; ODS vol. III p. 75).
  if (saturday && c.movable && feast) return out(dox, feast, 'Saturday evening: Glory, the doxasticon; Both now, of the forefeast, as the Sunday\'s own page prints it.', !dox);
  if (saturday) {
    // ch. 1, every section: "Now and ever ... the dogmaticon in the tone of the week."
    // §1F1: Glory is the saint's doxasticon, "otherwise the doxasticon of the feast (written at Now and ever)".
    const glory = dox ?? feast;
    if (theot || dogma || named) notes.push('The page prints a weekday Both now; on a Saturday evening the dogmaticon in the tone of the week is sung instead (ch. 1).');
    return out(glory, fromOcto('dogmatikon', tone, octo.sundayDogmatikon(tone), 'rule'),
      `Saturday evening: Glory, ${glory ? (glory.kind === 'feast' ? 'the doxasticon of the feast' : 'the doxasticon from the Menaion') : 'none'}; Both now, the dogmaticon in the tone of the week (Fekula ch. 1).`);
  }

  // ── weekday evenings ──
  if (feast) {
    // ODS 3rd ed. vol. III, where it prints this date's order (src/data/ods_v3/orders.js),
    // drives the Friday evening of a feast the chapters do not treat (9 December, a
    // doxology-rank feast of the Theotokos): Glory, of the feast; Both now, the dogmaticon.
    const fri = friday ? order?.vespers?.friday : null;
    if (fri && fri.licGlory === 'feast' && fri.licBothNow === 'dogmatikon:week' && !dox) {
      return out(feast, fromOcto('dogmatikon', tone, octo.dogmatikon(tone), 'rule'), `ODS 3rd ed. vol. III, p. ${order.vespers.page} (${order.id}), Friday evening: Glory, of the feast; Both now, the dogmaticon in the tone of the week.`);
    }
    // §2G3: "if it be Friday evening: Glory ... of the feast; Now and ever ... dogmaticon in the tone of the week."
    if (friday && c.fekula_section === '2G3' && !dox) {
      return out(feast, fromOcto('dogmatikon', tone, octo.dogmatikon(tone), 'rule'), '§2G3, Friday evening: Glory, of the feast; Both now, the dogmaticon in the tone of the week.');
    }
    return out(dox, feast, dox ? 'Glory, the doxasticon of the saint; Both now, of the feast, as the page prints them.' : 'Glory, Both now: of the feast, as the page prints it.', !dox);
  }
  const fridayProper = () => fromOcto('dogmatikon', tone, octo.evening(tone, 'fri'), 'rule');
  if (dogma) {
    // The page prints the dogmatic theotokion itself (polyeleos and above).
    if (friday && dogma.tone !== tone) {
      notes.push(`The page prints the dogmaticon in Tone ${dogma.tone}; on Friday evening Fekula ch. 6 §III appoints the tone of the week (Tone ${tone}).`);
      return out(dox, fromOcto('dogmatikon', tone, octo.dogmatikon(tone), 'rule'), 'Friday evening: Both now, the dogmaticon in the tone of the week (Fekula ch. 6 §III).');
    }
    return out(dox, dogma, 'Both now: the dogmatic theotokion the page prints.');
  }
  if (theot || named != null || stavro) {
    if (stavroEvening && stavro) return out(dox, stavro, 'Tuesday or Thursday evening: the stavrotheotokion the page prints.');
    if (friday) return out(dox, fridayProper(), 'Friday evening: Both now, the dogmatic theotokion in the tone of the week (Fekula §2A).');
    if (theot) return out(dox, theot, 'Both now: the theotokion the page prints.');
    const t = named ?? dox?.tone ?? tone;
    const node = octo.doxTheotokion(t, eve);
    if (node) return out(dox, fromOcto('theotokion', t, node, named != null ? 'rubric' : 'rule'), `Both now: the theotokion in Tone ${t}${named != null ? ', the tone the page\'s rubric names' : ', the tone of the Glory'}, from the Octoechos (Fekula ch. 6 §II).`);
    notes.push('No Octoechos theotokion was found for this tone and evening.');
  }
  // Nothing printed for the Both now: the rule for the section.
  if (high) {
    const t = friday ? tone : (dox?.tone ?? tone);
    return out(dox, fromOcto('dogmatikon', t, octo.dogmatikon(t), 'rule'), `Both now: the dogmaticon in the tone of the ${friday ? 'week (Friday evening)' : 'Glory'} (Fekula ch. 6 §III).`);
  }
  if (dox && !friday) {
    const node = octo.doxTheotokion(dox.tone, eve);
    if (node) return out(dox, fromOcto('theotokion', dox.tone, node, 'rule'), `Both now: the theotokion in the tone of the Glory (Tone ${dox.tone}), from the Octoechos (Fekula ch. 6 §II).`);
  }
  if (friday) return out(dox, fridayProper(), 'Friday evening: Both now, the dogmatic theotokion in the tone of the week (Fekula §2A).');
  return out(dox, fromOcto('theotokion', tone, octo.evening(tone, eve), 'rule'), 'Both now: the theotokion of the evening in the tone of the week, from the Octoechos (Fekula §2A).');
}

// ── "Lord, I have cried": the stichera ──────────────────────────────────────
// The page says how many stichera of the day are sung and prints them, with
// "Twice" / "Thrice" where one is repeated. That is read first:
//   weekday   the page's own count; where it prints fewer than six (a simple
//             service prints three) the Octoechos supplies the first ones (§2A).
//   Saturday  ten in all (ch. 1). The Octoechos gives the resurrection stichera
//   evening   and the page's are fitted to what is left: 7 + 3 simple (§1A),
//             4 + 3 + 3 two saints (§1B), 6 + 4 six-stichera and doxology (§1C),
//             4 + 6 polyeleos, vigil and feasts of the Theotokos (§1D, §1E),
//             4 + 3 + 3 or 3 + 3 + 4 in a forefeast or afterfeast (§1F1, §1F2),
//             4 + 6 at an apodosis (§1F3).
// octo adds: sundayLic(tone) -> the 7 resurrection stichera; eveningLic(tone, eve).
// Returns { count, stichera: [{ text, tone, source, group, path, spec_mel, nth, of }], rule, notes }.
const SUNDAY_MENAION = { simple: 3, six_stichera: 4, doxology: 4, polyeleos: 6, vigil: 6, great_feast: 6 };
const feastTag = (n) => ['feast', 'forefeast'].includes(n.saint) || [].concat(n.label ?? []).includes('of_the_feast');

// n singings shared over the printed stichera, front-loaded and even: 3 into 4 is
// [1,1,2,3]; 3 into 6 is each twice; 3 into 8 is 3,3,2. With more printed than sung,
// the first n are taken.
function fit(items, n) {
  if (n <= 0 || !items.length) return [];
  if (items.length >= n) return items.slice(0, n).map((it) => ({ ...it, nth: 1, of: 1 }));
  const each = Math.floor(n / items.length); const extra = n % items.length; const out = [];
  items.forEach((it, i) => { const k = each + (i < extra ? 1 : 0); for (let j = 1; j <= k; j++) out.push({ ...it, nth: j, of: k }); });
  return out;
}

function _resolveLicStichera({ c, base, eveDow, tone, octo }) {
  const vname = c.great_vespers ? 'great_vespers' : 'vespers'; const v = c[vname] ?? {};
  const notes = []; const saturday = eveDow === 6; const eve = EVES[eveDow];
  // The printed stichera, each with the tone it stands under (printed once per group).
  let lastTone = null; let lastMel = null;
  // Each keeps the index it is stored at (a movable Sunday's dated view leaves a gap where a
  // hymn is not of the date: adapter.js datedService).
  const printed = (v.lic ?? []).map((n, i) => ({ n, i })).filter(({ n }) => isText(n)).map(({ n, i }) => {
    if (n.tone != null) { lastTone = n.tone; lastMel = n.spec_mel ?? null; }
    return { text: n.text, tone: lastTone, spec_mel: n.spec_mel ?? lastMel, source: 'Menaion', path: `${base}.${vname}.lic[${i}]`,
      group: feastTag(n) || (c.kind === 'feast' && !c.carries_saint) ? 'feast' : 'saint', who: n.saint ?? null, times: n.repeat ?? 1 };
  });
  // A double commemoration on a Sunday in a forefeast or afterfeast whose second saint is set
  // aside (adapter.js sundayService; Q-0027): where the page prints no stichera of the feast
  // here, the three "of the feast" (section 1F1) are those of the Vespers Aposticha.
  if (saturday && c.set_aside?.length && !printed.some((p) => p.group === 'feast')) {
    let t = null;
    const feast = (Array.isArray(v.aposticha) ? v.aposticha : []).map((n, i) => ({ n, i }))
      .filter(({ n }) => isText(n) && !([].concat(n.label ?? []).includes('refrain')) && feastTag(n))
      .map(({ n, i }) => { if (n.tone != null) t = n.tone; return { text: n.text, tone: t, spec_mel: n.spec_mel ?? null, source: 'Menaion', path: `${base}.${vname}.aposticha[${i}]`, group: 'feast', who: n.saint ?? null, times: 1 }; }).slice(0, 3);
    if (feast.length) { printed.unshift(...feast); notes.push('The page prints no stichera of the feast at "Lord, I have cried": the three of the feast are taken from the Vespers Aposticha, and the second saint of the day is set aside (ODS ch. 1 section 1F1; ruled 26 Dec 2026).'); }
  }
  const asPrinted = printed.flatMap((it) => Array.from({ length: it.times }, (_, j) => ({ ...it, nth: j + 1, of: it.times })));
  const fromOcto = (list, k) => (list ?? []).slice(0, k).map((n) => ({ text: n.text, tone: n.tone ?? tone, source: 'Octoechos', group: 'resurrection', node: n, nth: 1, of: 1 }));
  const done = (stichera, rule) => ({ count: stichera.length, stichera, rule, notes });

  if (!saturday) {
    const total = Math.max(6, asPrinted.length);
    const k = total - asPrinted.length;
    const first = fromOcto(octo.eveningLic(tone, eve), k).map((x) => ({ ...x, group: 'octoechos' }));
    if (first.length < k) notes.push(`The Octoechos gave ${first.length} of the ${k} stichera it owes for this evening.`);
    return done([...first, ...asPrinted], k
      ? `${total} stichera: ${k} from the Octoechos, then the ${asPrinted.length} the page prints (Fekula §2A).`
      : `${total} stichera, as the page prints them${printed.some((p) => p.times > 1) ? ', with its repeats' : ''}.`);
  }

  // Saturday evening: ten, the resurrection stichera first.
  const groups = [];
  for (const it of printed) { const g = groups[groups.length - 1]; if (g && g.key === it.group + '|' + it.who) g.items.push(it); else groups.push({ key: it.group + '|' + it.who, group: it.group, items: [it] }); }
  const sums = groups.map((g) => g.items.reduce((a, it) => a + it.times, 0));
  let plan; let rule;
  // A feast day carrying a saint (01-01) is read by its tags, like a day in a feast period.
  const feastDay = ['forefeast', 'afterfeast', 'apodosis'].includes(c.kind) || (c.kind === 'feast' && !!c.carries_saint);
  if (!groups.length) { plan = []; rule = 'Ten stichera, all of the resurrection: the Menaion prints none for this date.'; }
  else if (c.fekula_section === '2G3' || (c.kind === 'apodosis' && groups.length === 1)) {
    plan = [fit(groups.flatMap((g) => g.items), 6)]; rule = '§1F3: four of the resurrection and six of the feast.';
  } else if (groups.length >= 2) {
    // Two bodies of stichera (feast and saint, or two saints). Three and three leave four
    // for the resurrection (§1B; §1F1 simple). Where the saint has more, the resurrection
    // gives up one: three, three of the feast, four of the saint (§1F1 six-stichera, §1F2).
    const total = sums.reduce((a, b) => a + b, 0);
    if (total <= 6) { plan = groups.map((g, i) => fit(g.items, sums[i])); rule = `§${feastDay ? '1F1' : '1B'}: four of the resurrection, then ${sums.join(' and ')} as the page prints them.`; }
    // In a feast period the page that prints exactly seven leaves three for the resurrection:
    // they are sung as printed (12-26A: four of the feast and three of the righteous ones; ODS
    // vol. III p. 104 gives the same 3, 4 and 3).
    else if (feastDay && total === 7) { plan = groups.map((g, i) => fit(g.items, sums[i])); rule = `§1F2: three of the resurrection, then ${sums.join(' and ')} as the page prints them.`; }
    else if (!feastDay) {
      // Two saints outside a feast period: four of the resurrection and six from the
      // Menaion (§1B "three of the first saint and three of the second"; §1D "four from
      // the Octoechos and six from the Menaion"), shared evenly. The resurrection gives
      // up one only in a feast period. (ODS vol. III, 5 September: 4, 3 and 3.)
      const each = Math.floor(6 / groups.length);
      plan = groups.map((g, i) => fit(g.items, i === groups.length - 1 ? 6 - each * (groups.length - 1) : each));
      rule = `§${c.rank === 'simple' ? '1B' : { six_stichera: '1C', doxology: '1C', polyeleos: '1D' }[c.rank] ?? '1E'}: four of the resurrection and six from the Menaion, ${plan.map((x) => x.length).join(' and ')}.`;
    }
    else { plan = groups.map((g, i) => fit(g.items, i === groups.length - 1 ? 7 - sums.slice(0, -1).reduce((a, b) => a + Math.min(b, 3), 0) : Math.min(sums[i], 3))); rule = '§1F2: three of the resurrection, three, and four of the saint.'; }
  } else if (c.movable) {
    // A movable Sunday carries no rank (encoding_rule_v2.md 1.7): its page is a Sunday's own
    // and prints the stichera it sings. They are sung as printed; the resurrection has the rest.
    plan = [fit(groups[0].items, sums[0])];
    rule = `${10 - sums[0]} of the resurrection and the ${sums[0]} the page prints for this Sunday.`;
  } else {
    const n = SUNDAY_MENAION[c.rank] ?? 3;
    plan = [fit(groups[0].items, n)];
    rule = `§${{ simple: '1A', six_stichera: '1C', doxology: '1C', polyeleos: '1D' }[c.rank] ?? '1E'}: ${10 - n} of the resurrection and ${n} from the Menaion.`;
    if (groups[0].items.length > n) notes.push(`The page prints ${groups[0].items.length} different stichera; ${n} are sung on a Saturday evening and the first ${n} are taken. Not confirmed against a source.`);
  }
  const menaion = plan.flat();
  const res = fromOcto(octo.sundayLic(tone), 10 - menaion.length);
  if (res.length < 10 - menaion.length) notes.push(`The Octoechos gave ${res.length} of the ${10 - menaion.length} resurrection stichera.`);
  return done([...res, ...menaion], 'Saturday evening, ten stichera. ' + rule);
}

// ── The Aposticha ───────────────────────────────────────────────────────────
// Whose stichera, then the Glory and the Both now. Printed first, as above.
//   stichera  the page prints its own with their verses (polyeleos and feasts) or
//             says nothing, and then they are the Octoechos's. On a Saturday evening
//             they are always the Octoechos's (ch. 1), save on a feast of the Theotokos.
//   Glory     the doxasticon the page prints. Where the page heads it "Glory ...,
//             Both now ...", it is sung once for both.
//   Both now  the hymn the page prints (of the feast, or a theotokion); else the
//             Octoechos theotokion in the tone of the Glory; else that of the evening.
// octo adds: apostichaTheotokion(tone) (the resurrectional one, by the tone of the
//   Glory), sundayApostichaTheotokion(tone), eveningApostichaTheotokion(tone, eve).
// Returns { stichera: { source: 'menaion', items } | { source: 'octoechos' }, glory,
//   bothNow, combined, rule, notes }.
function _resolveAposticha({ c, base, eveDow, tone, octo }) {
  const vname = c.great_vespers ? 'great_vespers' : 'vespers'; const v = c[vname] ?? {};
  const at = (key, node) => ({ ...node, path: `${base}.${vname}.${key}` });
  const notes = []; const saturday = eveDow === 6; const friday = eveDow === 5; const eve = EVES[eveDow];
  const stavroEvening = eveDow === 2 || eveDow === 4;
  const printed = (key, kind) => (isText(v[key]) ? { kind, source: 'menaion', tone: v[key].tone ?? null, node: at(key, v[key]), basis: 'printed' } : null);
  const fromOcto = (kind, t, node, basis) => (node ? { kind, source: 'octoechos', tone: node.tone ?? t, node, basis } : null);
  const dox = printed('aposticha_glory', 'doxasticon');
  const doxIsBoth = dox && [].concat(v.aposticha_glory.label ?? []).includes('both_now');
  // A movable Sunday the page divides by date keeps the Both now of its other dates under
  // `aposticha_closer_alternate`; the dated view holds only the one of the day.
  const closer = printed('aposticha_closer', v.aposticha_closer?.type === 'of_the_feast' ? 'feast' : 'theotokion')
    ?? printed('aposticha_closer_alternate', v.aposticha_closer_alternate?.type === 'of_the_feast' ? 'feast' : 'theotokion');
  const feast = closer?.kind === 'feast' ? closer : null;
  const theot = closer?.kind === 'theotokion' ? closer : null;
  const stavro = printed('aposticha_stavrotheotokion', 'stavrotheotokion');
  const named = rubricTone(v.aposticha_closer_rubric);
  const theotokosFeast = c.kind === 'feast' && c.rank === 'great_feast';
  // The page's own stichera with their verses, each under the tone it is printed in.
  let lastTone = null;
  const own = Array.isArray(v.aposticha) ? v.aposticha.map((n, i) => ({ n, i })).filter(({ n }) => isText(n)).map(({ n, i }) => {
    const verse = [].concat(n.label ?? []).includes('refrain');
    if (!verse && n.tone != null) lastTone = n.tone;
    return { kind: verse ? 'verse' : 'sticheron', text: n.text, tone: verse ? null : lastTone, spec_mel: n.spec_mel ?? null, path: `${base}.${vname}.aposticha[${i}]` };
  }) : null;
  const useOwn = own && own.length && (!saturday || theotokosFeast);
  const stichera = useOwn ? { source: 'menaion', items: own } : { source: 'octoechos' };
  if (own && own.length && !useOwn) notes.push('The page prints stichera for the Aposticha; on a Saturday evening the stichera of the Octoechos are sung (ch. 1).');
  const whose = useOwn ? 'the stichera the page prints, with their verses' : `the stichera of the Octoechos${saturday ? ' (resurrection)' : ''}`;
  const out = (glory, bothNow, rule, combined = false) => ({ stichera, glory, bothNow, combined, rule: `Aposticha: ${whose}. ${rule}`, notes });

  if (doxIsBoth) return out(null, dox, 'Glory, Both now: the one hymn the page prints for both.', true);
  if (feast) return out(dox, feast, dox ? 'Glory, the doxasticon; Both now, of the feast, as the page prints them.' : 'Glory, Both now: of the feast, as the page prints it.', !dox);
  if (saturday) {
    if (dox) return out(dox, fromOcto('theotokion', dox.tone, octo.apostichaTheotokion(dox.tone), 'rule'), `Glory, the doxasticon from the Menaion; Both now, the resurrectional theotokion in the tone of the Glory (Tone ${dox.tone}; Fekula §1C).`);
    return out(null, fromOcto('theotokion', tone, octo.sundayApostichaTheotokion(tone), 'rule'), 'Glory, Both now: the theotokion of the Sunday Aposticha in the tone of the week (Fekula §1A).', true);
  }
  if (stavroEvening && stavro) return out(dox, stavro, 'Tuesday or Thursday evening: the stavrotheotokion the page prints.', !dox);
  if (theot) return out(dox, theot, 'Both now: the theotokion the page prints.', !dox);
  const t = named ?? dox?.tone ?? null;
  if (t != null) {
    const node = octo.doxTheotokion(t, friday ? 'fri' : eve);
    if (node) return out(dox, fromOcto('theotokion', t, node, named != null ? 'rubric' : 'rule'), `Both now: the theotokion in Tone ${t}${named != null ? ', the tone the page\'s rubric names' : ', the tone of the Glory'}, from the Octoechos (Fekula ch. 6 §II).`, !dox);
    if (stavro) return out(dox, stavro, 'Both now: the stavrotheotokion the page prints (the Octoechos has no theotokion at this place for this evening).', !dox);
    notes.push('No Octoechos theotokion was found for this tone and evening.');
  }
  return out(dox, fromOcto('theotokion', tone, octo.eveningApostichaTheotokion(tone, eve), 'rule'), 'Both now: the theotokion of the evening\'s Aposticha in the tone of the week, from the Octoechos.', !dox);
}

// ── The Litiya ──────────────────────────────────────────────────────────────
// PRINTED ONLY (Bill, 14 Nov 2026): a Litiya is shown when the page prints one, with
// the stichera, Glory and Both now the page prints, and nothing is supplied where
// the page is silent.
// ONE composed case is built, because it comes wholly from the day's own page and
// was checked against the OCA text for 22 Nov 2026: on a Saturday evening in a
// forefeast or afterfeast, simple to doxology rank (Fekula §1F1), "Stichera of the
// feast, from the Vespers Aposticha; Glory, Both now, sticheron of the feast, from
// the Matins Aposticha." NOT BUILT: the other Saturday-evening Litiyas of ch. 1,
// which begin with the temple's sticheron and draw on the Octoechos.
// Returns null, or { rubric, stichera: [{ text, tone, path }], glory, bothNow, combined, composed }.
function _resolveLitiya({ c, base, eveDow = null, order = null, companion = null }) {
  const vname = c.great_vespers ? 'great_vespers' : 'vespers'; const v = c[vname] ?? {};
  // ODS 3rd ed. vol. III composes the Litiya for this date from hymns the page prints
  // elsewhere (src/data/ods_v3/orders.js: `compose`): the feast's stichera of the
  // Vespers Aposticha without their verses, and one closing hymn named by its place.
  const comp = order?.vespers?.litiya?.compose;
  if (comp && v.litiya == null) {
    // On the feast's own page every sticheron is the feast's.
    const ofFeast = (n) => (c.kind === 'feast' && !c.carries_saint) || ['feast', 'forefeast'].includes(n.saint) || [].concat(n.label ?? []).includes('of_the_feast');
    let t = null;
    const stichera = (Array.isArray(v.aposticha) ? v.aposticha : []).map((n, i) => ({ n, i }))
      .filter(({ n }) => isText(n) && !([].concat(n.label ?? []).includes('refrain')) && ofFeast(n))
      .map(({ n, i }) => { if (n.tone != null) t = n.tone; return { text: n.text, tone: t, spec_mel: n.spec_mel ?? null, path: `${base}.${vname}.aposticha[${i}]` }; });
    // `count`: only the first so many of them; the closer may be one of the list ("vespers.aposticha[4]").
    if (comp.count != null) stichera.length = Math.min(stichera.length, comp.count);
    const closer = comp.closer.split(/[.[\]]/).filter(Boolean).reduce((o, k) => o?.[k], c);
    const how = /aposticha\[/.test(comp.closer)
      ? `the first ${stichera.length} stichera of the feast from the Vespers Aposticha, without their verses; Glory, Both now, the last sticheron of that Aposticha`
      : 'the stichera of the feast from the Vespers Aposticha, without their verses; Glory, Both now, the doxasticon of the feast from the Praises of Matins';
    if (stichera.length && isText(closer)) return { rubric: null, stichera, glory: null, combined: true, composed: `ODS 3rd ed. vol. III, p. ${order.vespers.page} (${order.id})`, how,
      bothNow: { kind: 'feast', source: 'menaion', tone: closer.tone ?? null, node: { ...closer, path: `${base}.${comp.closer}` }, basis: 'rule' } };
  }
  if (v.litiya == null && eveDow === 6 && ['forefeast', 'afterfeast'].includes(c.kind) && c.fekula_section === '2G1') {
    const ofFeast = (n) => ['feast', 'forefeast'].includes(n.saint) || [].concat(n.label ?? []).includes('of_the_feast');
    let t = null;
    // Where the Vespers Aposticha was sung at "Lord, I have cried" (a double commemoration with
    // its second saint set aside and no stichera of the feast printed there; Q-0027, ruled 26 Dec
    // 2026), the Litiya takes the stichera of the Matins Aposticha.
    const fromMatins = !!c.set_aside?.length && !(v.lic ?? []).some((n) => isText(n) && ofFeast(n)) && Array.isArray(c.matins?.aposticha);
    const [sname, src] = fromMatins ? ['matins', c.matins.aposticha] : [vname, Array.isArray(v.aposticha) ? v.aposticha : []];
    const stichera = src.map((n, i) => ({ n, i }))
      .filter(({ n }) => isText(n) && !([].concat(n.label ?? []).includes('refrain')) && ofFeast(n))
      .map(({ n, i }) => { if (n.tone != null) t = n.tone; return { text: n.text, tone: t, spec_mel: n.spec_mel ?? null, path: `${base}.${sname}.aposticha[${i}]` }; });
    const closer = c.matins?.aposticha_closer;
    if (!stichera.length || !isText(closer) || closer.type !== 'of_the_feast') return null;
    return { rubric: null, stichera, glory: null, combined: true, composed: '§1F1',
      bothNow: { kind: 'feast', source: 'menaion', tone: closer.tone ?? null, node: { ...closer, path: `${base}.matins.aposticha_closer` }, basis: 'rule' } };
  }
  // A page that prints only the Glory and the Both now of the Litiya (12-11B: "the Sticheron of
  // the temple, and Glory ..."): the stichera are the temple's own, which the parish supplies.
  if (v.litiya == null && !isText(v.litiya_glory)) return null;
  // Two stored shapes: the list itself, or { rubric, stichera } where the rubric sits inside.
  const nested = v.litiya != null && !Array.isArray(v.litiya) && Array.isArray(v.litiya.stichera);
  const list = nested ? v.litiya.stichera : [].concat(v.litiya ?? []);
  const rubric = nested ? v.litiya.rubric : v.litiya_rubric;
  let lastTone = rubricTone(rubric);
  const stichera = list.map((n, i) => ({ n, i })).filter(({ n }) => isText(n)).map(({ n, i }) => {
    if (n.tone != null) lastTone = n.tone;
    return { text: n.text, tone: lastTone, spec_mel: n.spec_mel ?? null, path: `${base}.${vname}.litiya${nested ? '.stichera' : ''}[${i}]` };
  });
  // A movable Sunday in a forefeast: ODS vol. III puts before the page's own sticheron the
  // stichera of the forefeast "from the Aposticha of Vespers of the day on which the Sunday
  // falls, without their psalm verses" (`companion`: adapter.js companionFeast).
  const ofDay = order?.vespers?.litiya?.stichera?.find(([who]) => who === 'feast');
  let composed = null;
  if (c.movable && ofDay && companion && companion.aposticha.length && !list.some((n) => isText(n) && feastTag(n))) { stichera.unshift(...companion.aposticha.slice(0, ofDay[1])); composed = `ODS 3rd ed. vol. III, p. ${order.vespers.page} (${order.id})`; }
  const slot = (key, kind) => (isText(v[key]) ? { kind, source: 'menaion', tone: v[key].tone ?? null, node: { ...v[key], path: `${base}.${vname}.${key}` }, basis: 'printed' } : null);
  const glory = slot('litiya_glory', 'doxasticon');
  const bothNow = slot('litiya_closer', v.litiya_closer?.type === 'of_the_feast' ? 'feast' : 'theotokion')
    ?? slot('litiya_closer_alternate', v.litiya_closer_alternate?.type === 'of_the_feast' ? 'feast' : 'theotokion');
  return { rubric: isText(rubric) ? rubric.text : null, stichera, glory, bothNow, combined: !glory && !!bothNow,
    ...(composed ? { composed, how: 'the stichera of the forefeast from the Vespers Aposticha of the day on which the Sunday falls, without their verses; then the sticheron, the Glory and the Both now the Sunday\'s page prints' } : {}) };
}

// ── The troparia at the end of Vespers ──────────────────────────────────────
// NO KONTAKION IS SUNG AT VESPERS. Every Vespers order in Fekula ch. 1 and ch. 2
// ends "For the troparia" and names troparia and a theotokion; none of the 45 OCA
// texts prints a kontakion there. (V1 put the saint's kontakion at Both now on
// weekdays. That was wrong.)
//   The troparia the page prints, in its order and under its own "Glory" and "Both
//   now" headings; in a feast period the page itself closes with the troparion of
//   the feast. Otherwise, at Both now, a theotokion (Fekula ch. 6):
//     the page prints one                  that one
//     doxology, polyeleos, vigil           the resurrectional dismissal theotokion in
//                                          the tone of the last troparion (§III)
//     simple, double, six-stichera         the theotokion of the day, in that tone (§II)
//     Friday evening, any rank             the dismissal theotokion in the tone of the WEEK
//   Saturday evening: the Sunday troparion first; Glory, the saint's; Both now, the
//   feast's, else the dismissal theotokion in the tone of the last troparion (§I).
// own: { saint, feast } slots from the day's Hours plan, so the OCA hymn or the
//   General Menaion fallback stands here exactly as it does at the Hours.
// octo adds: resTroparion(tone), resDismissalTheotokion(tone), dailyDismissalTheotokion(tone, eve).
// Returns { items: [{ lead, kind, source, tone, node }], rule, notes }; lead is
//   null | 'glory' | 'bothNow' | 'gloryBothNow'.
function _resolveVespersTroparia({ c, base, eveDow, tone, octo, own = {}, order = null }) {
  const vname = c.great_vespers ? 'great_vespers' : 'vespers'; const v = c[vname] ?? {};
  const notes = []; const saturday = eveDow === 6; const friday = eveDow === 5; const eve = EVES[eveDow];
  const high = ['doxology', 'polyeleos', 'vigil', 'great_feast'].includes(c.rank);
  // Fekula's chapters name four great feasts of the Theotokos (ch. 1 §1E, note 17). Where
  // ODS 3rd ed. vol. III prints the order of a lesser one (9 December) and gives its
  // troparion alone, with no theotokion after it, the order drives this place.
  const ordered = order?.vespers ? { ...order.vespers, ...(friday ? order.vespers.friday ?? {} : {}) }.troparia : null;
  const feastAlone = c.kind === 'feast' && Array.isArray(ordered) && ordered.every((w) => /^(sunday|(GN:)?feast)$/.test(w));
  const cite = feastAlone ? `ODS 3rd ed. vol. III, p. ${order.vespers.page} (${order.id})` : null;
  const theotokosFeast = (c.kind === 'feast' && c.rank === 'great_feast') || feastAlone;
  const list = [];
  if (isText(c.troparion)) list.push({ node: { ...c.troparion, path: `${base}.troparion` }, feast: theotokosFeast, labels: [] });
  (v.troparia ?? []).forEach((n, i) => isText(n) && list.push({ node: { ...n, path: `${base}.${vname}.troparia[${i}]` }, labels: [].concat(n.label ?? []),
    feast: ['feast', 'forefeast'].includes(n.saint) || [].concat(n.label ?? []).includes('of_the_feast') }));
  // The OCA hymn or the General Menaion fallback, where the Hours plan chose one.
  const swap = (slot, isFeast) => {
    if (!slot?.node || slot.source === 'menaion') return;
    const i = list.findIndex((x) => x.feast === isFeast);
    const entry = { node: slot.node, feast: isFeast, labels: i >= 0 ? list[i].labels : [], source: slot.source };
    if (i >= 0) list[i] = entry; else if (!isFeast) list.unshift(entry);
  };
  // A movable Sunday in a forefeast prints the troparion of the forefeast at Matins, not at
  // Vespers (12-18B, 20 to 23 December): it is read from there.
  if (c.movable && !list.some((x) => x.feast))
    (c.matins?.troparia ?? []).forEach((n, i) => { if (isText(n) && !list.some((x) => x.feast) && (['feast', 'forefeast'].includes(n.saint) || [].concat(n.label ?? []).includes('of_the_feast'))) list.push({ node: { ...n, path: `${base}.matins.troparia[${i}]` }, labels: [], feast: true }); });
  swap(own.saint, false); swap(own.feast, true);
  let lastTone = null;
  const item = (x, lead, kind) => { if (x.node.tone != null) lastTone = x.node.tone;
    return { lead, kind, source: x.source ?? 'menaion', tone: x.node.tone ?? lastTone, node: x.node }; };
  const theot = (t, node, lead) => (node ? { lead, kind: 'theotokion', source: 'octoechos', tone: node.tone ?? t, node } : { lead, kind: 'theotokion', source: 'none', tone: t, node: null });
  const saints = list.filter((x) => !x.feast); const feast = list.find((x) => x.feast) ?? null;

  if (saturday) {
    const sunday = { lead: null, kind: 'sunday', source: 'octoechos', tone, node: octo.resTroparion(tone) };
    if (theotokosFeast && feast) return { items: [sunday, item(feast, 'gloryBothNow', 'feast')], rule: `${cite ?? '§1E'}, a feast of the Theotokos: the Sunday troparion; Glory, Both now, the troparion of the feast.`, notes };
    // A movable Sunday's page is Saturday evening's own: where it heads its troparion "Glory ...,
    // Both now ...", that is how it is sung, with no theotokion after it (12-11B; ODS vol. III p. 64).
    if (c.movable && !feast && saints.length === 1 && saints[0].labels.includes('glory') && saints[0].labels.includes('both_now'))
      return { items: [sunday, item(saints[0], 'gloryBothNow', 'saint')], rule: 'Saturday evening: the Sunday troparion; Glory, Both now, the troparion of the Sunday\'s commemoration, as the page heads it.', notes };
    const items = [sunday];
    if (saints[0]) items.push(item(saints[0], 'glory', 'saint'));
    if (saints.length > 1) notes.push('Three troparia are never sung at Vespers before the theotokion: the second saint\'s is left out (Fekula §1B, note 9).');
    const lead = saints[0] ? 'bothNow' : 'gloryBothNow';
    if (feast) { items.push(item(feast, lead, 'feast')); return { items, rule: 'Saturday evening: the Sunday troparion; Glory, of the saint; Both now, the troparion of the feast (Fekula §1F).', notes }; }
    const t = lastTone ?? tone;
    items.push(theot(t, octo.resDismissalTheotokion(t), lead));
    return { items, rule: `Saturday evening: the Sunday troparion; Glory, from the Menaion; Both now, the dismissal theotokion in the tone of the last troparion (Tone ${t}; Fekula ch. 6 §I).`, notes };
  }

  if (!list.length) {
    notes.push('The Menaion prints no troparion for this service.');
    return { items: [], rule: 'No troparion is printed.', notes };
  }
  if (theotokosFeast) return { items: [item(feast ?? list[0], null, 'feast')], rule: cite ? `${cite}: the troparion of the feast, with no theotokion after it.` : 'The troparion of the feast.', notes };
  // As printed: each troparion under the heading the page gives it.
  const leadOf = (x, i) => { const g = x.labels.includes('glory'), b = x.labels.includes('both_now'); return g && b ? 'gloryBothNow' : g ? 'glory' : b ? 'bothNow' : (i > 0 && !x.feast && saints.length === 2 && x === saints[1] ? 'glory' : null); };
  const items = list.map((x, i) => item(x, leadOf(x, i), x.feast ? 'feast' : 'saint'));
  if (feast) return { items, rule: 'The troparia as the page prints them, closing with the troparion of the feast.', notes };
  const lead = items.some((x) => x.lead === 'glory') ? 'bothNow' : 'gloryBothNow';
  const t = lastTone ?? tone;
  if (friday) { items.push(theot(tone, octo.resDismissalTheotokion(tone), lead)); return { items, rule: `Friday evening: Both now, the dismissal theotokion in the tone of the week (Tone ${tone}; Fekula ch. 6 §II and §III).`, notes }; }
  if (isText(v.troparion_closer)) { items.push({ lead, kind: 'theotokion', source: 'menaion', tone: v.troparion_closer.tone ?? t, node: { ...v.troparion_closer, path: `${base}.${vname}.troparion_closer` } }); return { items, rule: 'Both now: the theotokion the page prints.', notes }; }
  if (high) { items.push(theot(t, octo.resDismissalTheotokion(t), lead)); return { items, rule: `Both now: the dismissal theotokion in the tone of the last troparion (Tone ${t}; Fekula ch. 6 §III).`, notes }; }
  items.push(theot(t, octo.dailyDismissalTheotokion(t, eve), lead));
  return { items, rule: `Both now: the theotokion of the day in the tone of the last troparion (Tone ${t}; Fekula ch. 6 §II).`, notes };
}

// ── The entrance and the Old Testament (or apostolic) readings ──────────────
// Printed first: there are readings when the page prints them, and they are the
// ones it prints. The Menaion capture holds each reading's heading and citation,
// not its text (ruling R-4): the scripture viewer supplies the passage.
// An entrance is made when the page says so ("Entrance. Prokeimenon of the day.
// Three lessons:"), and always on a Saturday evening. A doxology service has none:
// its page prints no entrance, and ODS vol. III says of 25 November "No entrance".
// The readings are the Menaion's alone. (Ruled 15 Nov 2026: nothing is taken from an
//   OCA document by its date. Where the OCA text for a day appoints another lesson,
//   as for the Apostles Philip and Matthew, 1 Peter where the Menaion prints 1 John,
//   that is reported by tools/test_menaion_v2_vespers.mjs for a ruling, not shown.)
// Returns { entrance, entranceRubric, readings: [{ display, ref, heading, basis, source, note, path }] }.
export function resolveVespersReadings({ c, base, eveDow }) {
  const vname = c.great_vespers ? 'great_vespers' : 'vespers'; const v = c[vname] ?? {};
  const rubric = isText(v.entrance_rubric) ? v.entrance_rubric.text : null;
  const readings = (v.readings ?? []).filter((r) => r && r.citation).map((r, i) => {
    const cit = r.citation;
    const ref = String(cit.verses).includes(':') ? `${cit.book} ${cit.verses}` : `${cit.book} ${cit.chapter}:${cit.verses}`;
    const identified = r.citation_basis === 'identified';
    return { ref, heading: r.heading ?? null, basis: r.citation_basis ?? 'printed', note: r.provenance_note ?? r.note ?? null,
      path: `${base}.${vname}.readings[${i}]`,
      // "(Book c:v)" is the form the scripture link reads the reference from.
      display: `${r.heading ?? 'A reading'} (${ref})${identified ? ' — the page prints no reference; this one is identified from the opening words' : ''}` };
  });
  readings.forEach((r) => { r.source = 'menaion'; });
  return { entrance: eveDow === 6 || /entrance/i.test(rubric ?? '') || readings.length > 0, entranceRubric: rubric, readings };
}

// ── The same five, with the OCA's words laid over what was chosen ────────────
export function resolveLicClosers(a) { const r = _resolveLicClosers(a); return a.oca ? { ...r, glory: ocaWords(r.glory, a.oca), bothNow: ocaWords(r.bothNow, a.oca) } : r; }
export function resolveLicStichera(a) { const r = _resolveLicStichera(a); return a.oca ? { ...r, stichera: each(r.stichera, a.oca) } : r; }
export function resolveAposticha(a) {
  const r = _resolveAposticha(a); if (!a.oca) return r;
  return { ...r, stichera: r.stichera.items ? { ...r.stichera, items: each(r.stichera.items, a.oca) } : r.stichera, glory: ocaWords(r.glory, a.oca), bothNow: ocaWords(r.bothNow, a.oca) };
}
export function resolveLitiya(a) { const r = _resolveLitiya(a); return r && a.oca ? { ...r, stichera: each(r.stichera, a.oca), glory: ocaWords(r.glory, a.oca), bothNow: ocaWords(r.bothNow, a.oca) } : r; }
export function resolveVespersTroparia(a) { const r = _resolveVespersTroparia(a); return a.oca ? { ...r, items: each(r.items, a.oca) } : r; }
