// Menaion V2 adapter — what the services read from a V2 day.
// Plan and rulings: menaion_v2_wirein_spec.md (0, 3, 6). Pure functions, no React.
//
// STATUS: the Hours plan, the Liturgy propers plan and the Little Entrance /
// Beatitudes plan. Vespers reads the service directly (src/lib/vespers-propers.js).
// RULE (Bill, 14 Nov 2026): no shims. The assemblers read these plans as they
// are; nothing here is flattened into the retired V1 field names.
//
// A V2 day is { commemorations: [c0, c1...] }. Each commemoration is ONE printed
// service (ruling 4); saints sharing a service are tagged `saint` on its hymns.
import { ocaMatesFor, ocaMate, textsUnder, stripCaret } from '../oca_hymns/index.js';
import { ods3Cite } from '../ods_v3/orders.js';

export const HOURS = ['1st_hour', '3rd_hour', '6th_hour', '9th_hour'];
const isText = (n) => !!n && typeof n.text === 'string';
const isAbsent = (n) => !!n && n.absent === true;
const labels = (n) => [].concat(n?.label ?? []);
const ofFeast = (n) => labels(n).includes('of_the_feast') || ['feast', 'forefeast'].includes(n?.saint);
const isIkos = (n) => n?.sourceLabel === 'Ikos';
const FEAST_KINDS = ['forefeast', 'afterfeast', 'apodosis'];
// A FEAST DAY CARRYING A SAINT (ruled by Bill, 26 Dec 2026; 01-01, the Circumcision and St.
// Basil): `kind: 'feast'` with `carries_saint`. Its hymns are tagged `feast` or the saint, so
// it is read like a day in a feast period (by the tags), not like a feast that owns its whole
// page. `feastAlone` is the feast that does own its page (12-25).
export const feastWithSaint = (c) => !!c && c.kind === 'feast' && !!c.carries_saint;
export const feastAlone = (c) => !!c && c.kind === 'feast' && !c.carries_saint;

// How the dismissal names a service: its hand-entered `name` (ruling 12; null on a
// feast, where no saint is added) and its rank, which decides Great or Little.
export const dismissalOf = (c) => ({ name: c.name ?? null, rank: c.rank, kind: c.kind });

// The services of a day, default first (ruling 8: the one marked oca_primary).
/**
 * The middle clause of the Entrance verse on a feast of the Lord and in its afterfeast:
 * it is the refrain of the feast's SECOND ANTIPHON (ODS 2nd ed. ch. 2, p. 58), which the
 * Menaion prints at the feast's Liturgy ("O Son of God Who wast born of the Virgin, save
 * us who sing to Thee: Alleluia"). Read from the feast's own entry in the loaded month,
 * found by `feast_ref`; null when that feast is not captured or prints no antiphons.
 */
export function feastSecondAntiphonClause(month, feastRef) {
  if (!month || !feastRef) return null;
  for (const [key, day] of Object.entries(month)) {
    for (const c of (day && day.commemorations) || []) {
      const second = c.kind === 'feast' && c.feast_ref === feastRef && c.liturgy && c.liturgy.antiphons && c.liturgy.antiphons.second;
      if (!second) continue;
      for (const item of second) {
        const m = /^O Son of God,? (.+?),? save us/.exec((item && item.text) || '');
        if (m) return { text: m[1], dateKey: key, refrain: item.text };
      }
    }
  }
  return null;
}

/**
 * The troparia of the FEAST'S OWN canons that a vol. III order appoints at the Beatitudes of a
 * Sunday in the afterfeast ("4 from the appointed ode of both canons of the Nativity"). `picks`
 * is the order's list for the date: [ode, how many from EACH canon], in the order read. Read
 * from the feast's own entry in the loaded month, found by `feast_ref`: the first troparia of
 * the ode after its irmos. Null when the feast is not captured.
 */
export function feastCanonBeatitudes(month, feastRef, picks) {
  if (!month || !feastRef || !picks) return null;
  for (const [key, day] of Object.entries(month)) {
    const i = ((day && day.commemorations) || []).findIndex((c) => c.kind === 'feast' && c.feast_ref === feastRef && c.matins && Array.isArray(c.matins.canons));
    if (i < 0) continue;
    const canons = day.commemorations[i].matins.canons.slice(0, 2); const out = [];
    for (const [ode, n] of picks) canons.forEach((canon, ci) => {
      const items = ((canon.odes && canon.odes[ode] && canon.odes[ode].items) || [])
        .map((it, ii) => ({ it, ii })).filter(({ it }) => isText(it) && !([].concat(it.label || []).some((l) => l === 'refrain' || l === 'rubric')));
      for (const { it, ii } of items.slice(0, n)) out.push({ text: it.text, ode, canon: ci + 1, path: `${key}.c${i}.matins.canons[${ci}].odes.${ode}.items[${ii}]` });
    });
    return out;
  }
  return null;
}

// A MOVABLE SUNDAY (Q-0019, ruled by Bill 24 Dec 2026) is stored under the date the
// book prints it and carries `movable: { from, to, weekday }`. It is served only on
// the day of its weekday inside its window, and comes first there; on every other
// day, its own printed date included, it is hidden.
//   servicesOf(day, key)          the FIXED services of a date (no movable one)
//   allServicesOf(day, key)       everything stored under a date (the reading view, the gates)
//   servicesOn(month, key, dow)   what is served on a date: its movable Sunday first,
//                                 then the fixed services. A movable service keeps the
//                                 path it is stored at ('12-26.c1' on 27 December).
export function allServicesOf(day, key) {
  const list = (day?.commemorations ?? []).map((c, index) => ({ c, index, path: `${key}.c${index}` }));
  return list.sort((a, b) => (b.c.oca_primary ? 1 : 0) - (a.c.oca_primary ? 1 : 0) || a.index - b.index);
}
export function servicesOf(day, key) {
  // An entry of kind `office` is a file for the reading view only (encoding_rule_v2.md 1.9): an
  // Akathist, the Royal Hours. It is never one of the day's services.
  return allServicesOf(day, key).filter((s) => !s.c.movable && s.c.kind !== 'office');
}
// A MOVABLE SUNDAY THE PAGE DIVIDES BY DATE (12-18B: the Sunday before the Nativity is one
// thing on 18 or 19 December, another from the 20th to the 23rd, another on the 24th). The
// capture holds every line; a hymn of some dates only carries `when: [from, to]`. The DATED
// VIEW is the service as it stands on one day: a hymn not of the day is left out (a list
// keeps a gap in its place, so every other hymn keeps the index, and so the path, it is
// stored at); a rubric printed among the hymns of a list is left out too; a dated repeat
// and the dated kind (`repeat_when`, `kind_when`) are applied. The resolvers read the view
// and need know nothing of dates. A service with no `movable` is returned as it is.
const _dated = new WeakMap();
const inWhen = (w, key) => !w || (key >= w[0] && key <= w[1]);
const GAP = Object.freeze({ not_of_this_date: true });
export function datedService(c, key) {
  if (!c || !c.movable || !key) return c;
  let byKey = _dated.get(c); if (!byKey) _dated.set(c, (byKey = new Map()));
  if (byKey.has(key)) return byKey.get(key);
  const out_ = (x) => x && typeof x === 'object' && !Array.isArray(x) && x.when && !inWhen(x.when, key);
  const walk = (v) => {
    if (Array.isArray(v)) return v.map((x) => (out_(x) || (isText(x) && [].concat(x.label ?? []).includes('rubric')) ? GAP : walk(x)));
    if (v && typeof v === 'object') {
      const o = {};
      for (const [k, x] of Object.entries(v)) if (!out_(x)) o[k] = walk(x);
      if (o.repeat_when && inWhen(o.repeat_when.when, key)) o.repeat = o.repeat_when.times;
      return o;
    }
    return v;
  };
  const view = walk(c);
  for (const kw of c.kind_when ?? []) if (inWhen(kw.when, key)) { view.kind = kw.kind; if (kw.feast_ref) view.feast_ref = kw.feast_ref; }
  byKey.set(key, view); return view;
}
// A DOUBLE COMMEMORATION ON A SUNDAY IN A FOREFEAST OR AFTERFEAST (ruled by Bill 26 Dec 2026,
// Q-0027; ODS 2nd ed. ch. 1 section 1F1, p. 24: "the hymns for the second saint are set aside").
// The second saint is the one whose stichera stand second at "Lord, I have cried". The Sunday
// view leaves that saint's hymns out of every list (a gap keeps each other hymn at its stored
// index) and carries `set_aside: [names]`, which the Vespers resolver reads. Sung on any other
// day, and stored, the service is whole.
const _sunday = new WeakMap();
const ASIDE = Object.freeze({ set_aside: true });
export function sundayService(c) {
  if (!c || c.movable || !['forefeast', 'afterfeast'].includes(c.kind)) return c;
  if (_sunday.has(c)) return _sunday.get(c);
  const who = [];
  for (const n of (c.great_vespers ?? c.vespers ?? {}).lic ?? [])
    if (isText(n) && n.saint && !ofFeast(n) && !who.includes(n.saint)) who.push(n.saint);
  const aside = who.slice(1);
  let view = c;
  if (aside.length) {
    const walk = (v) => {
      if (Array.isArray(v)) return v.map((x) => (isText(x) && aside.includes(x.saint) ? ASIDE : walk(x)));
      if (v && typeof v === 'object' && !isText(v)) { const o = {}; for (const [k, x] of Object.entries(v)) o[k] = walk(x); return o; }
      return v;
    };
    view = { ...walk(c), set_aside: aside };
  }
  _sunday.set(c, view); return view;
}
export const movableServes = (m, key, dow) => !!m && dow === m.weekday && key >= m.from && key <= m.to;
export function servicesOn(month, key, dow) {
  const movable = [];
  for (const k of Object.keys(month ?? {}).sort())
    for (const s of allServicesOf(month[k], k)) if (movableServes(s.c.movable, key, dow)) movable.push({ ...s, c: datedService(s.c, key) });
  // The day's own first service stands beside a movable Sunday: `companion` (companionFeast).
  const fixed = servicesOf(month?.[key], key).map((s) => (dow === 0 ? { ...s, c: sundayService(s.c) } : s));
  if (movable.length) return [...movable.map((s) => ({ ...s, companion: fixed[0] ? { c: fixed[0].c, path: fixed[0].path } : null })), ...fixed];
  return [...movable, ...fixed];
}

const vespersOf = (c) => (c.great_vespers ? ['great_vespers', c.great_vespers] : ['vespers', c.vespers ?? {}]);

// Every troparion and kontakion a service prints, in print order, each with the
// path it is stored at. Shape A (entry-level fields) and shape B (positional
// lists) come out alike. Nothing is invented: an absence node stays an absence.
export function hymnsOf(c, base) {
  const [vname, v] = vespersOf(c); const m = c.matins ?? {};
  const tag = (n, path) => ({ ...n, path: `${base}.${path}` });
  const out = { troparia: [], troparion_alt: null, ode3: [], ode6: [], ikoi: [], absent: {} };
  if (isText(c.troparion)) out.troparia.push(tag(c.troparion, 'troparion'));
  else if (isAbsent(c.troparion)) out.absent.troparion = c.troparion;
  (v.troparia ?? []).forEach((n, i) => isText(n) && out.troparia.push(tag(n, `${vname}.troparia[${i}]`)));
  if (isText(v.troparion_alternate)) out.troparion_alt = tag(v.troparion_alternate, `${vname}.troparion_alternate`);
  // Entry-level kontakion: the page prints it once, after Ode VI.
  if (isText(c.kontakion)) out.ode6.push(tag(c.kontakion, 'kontakion'));
  else if (isAbsent(c.kontakion)) out.absent.kontakion = c.kontakion;
  if (isText(c.ikos)) out.ikoi.push(tag(c.ikos, 'ikos'));
  for (const [list, key] of [[out.ode3, 'kontakia_ode3'], [out.ode6, 'kontakia_ode6']])
    (m[key] ?? []).forEach((n, i) => {
      if (!isText(n)) return;
      (isIkos(n) ? out.ikoi : list).push(tag(n, `matins.${key}[${i}]`));
    });
  // A movable Sunday in a forefeast prints the troparion of the forefeast at Matins and at
  // the Liturgy, not at Vespers (12-18B): it is read from Matins.
  if (c.movable && !out.troparia.some(ofFeast))
    (m.troparia ?? []).forEach((n, i) => isText(n) && ofFeast(n) && !out.troparia.some(ofFeast) && out.troparia.push(tag(n, `matins.troparia[${i}]`)));
  return out;
}

// WHAT A MOVABLE SUNDAY TAKES "FROM THE SERVICE OF THE DAY ON WHICH THE SUNDAY FALLS" (ODS vol.
// III, the Sunday before the Nativity from 20 to 23 December): the kontakion of the forefeast,
// the forefeast's stichera of the Vespers Aposticha (for the Litiya), and troparia of the canon
// of the forefeast. `companion` is that day's first fixed service ({ c, path }), which
// servicesOn puts beside a movable Sunday. Nothing is taken that the Sunday's own page prints.
export function companionFeast(companion) {
  if (!companion || !companion.c) return null;
  const { c, path } = companion; const h = hymnsOf(c, path);
  const [vname, v] = vespersOf(c);
  let t = null;
  const aposticha = (Array.isArray(v.aposticha) ? v.aposticha : []).map((n, i) => ({ n, i }))
    .filter(({ n }) => isText(n) && !labels(n).includes('refrain') && ofFeast(n))
    .map(({ n, i }) => { if (n.tone != null) t = n.tone; return { text: n.text, tone: t, spec_mel: n.spec_mel ?? null, path: `${path}.${vname}.aposticha[${i}]` }; });
  // The canon of the forefeast: the one the page titles so, else the first.
  const canons = (c.matins && c.matins.canons) || [];
  let ci = canons.findIndex((k) => /forefeast/i.test(String(k.title ?? ''))); if (ci < 0) ci = 0;
  const ode = (n, count) => (((canons[ci] || {}).odes || {})[n]?.items ?? []).map((it, ii) => ({ it, ii }))
    .filter(({ it }) => isText(it) && !labels(it).some((l) => l === 'refrain' || l === 'rubric')).slice(0, count)
    .map(({ it, ii }) => ({ text: it.text, ode: n, canon: 'forefeast', path: `${path}.matins.canons[${ci}].odes.${n}.items[${ii}]` }));
  return { kontakion: [...h.ode6, ...h.ode3].find(ofFeast) ?? null, troparion: h.troparia.find(ofFeast) ?? null, aposticha, ode, path };
}

// What each of the four Hours reads from the Menaion, by Fekula's rule for the
// section. ODS ch. 2 (weekdays) and ch. 1 (Sundays); the rule applied is returned
// in `rule` with its section number.
//
// opts.sunday: an ordinary Sunday (outside the Pentecostarion). A slot with role
//   'sunday' stands for the resurrectional troparion or kontakion of the tone; the
//   caller supplies it from the Octoechos.
// opts.oca: the OCA mates of this day's hymns (ocaFor) when "Prefer OCA" is on, else
//   null. RULED 15 Nov 2026: Prefer OCA means the MATCHED OCA text of a hymn the
//   tool's own logic has already chosen, never what an OCA document appoints for
//   the date. So the plan is built from the Menaion alone and each chosen hymn is
//   then shown in the OCA's words where the match register holds its mate (and the
//   tone agrees: ocaMate). The Menaion node is kept beside it as `menaion`.
//
// opts.general: the General Menaion (loadMenaionV2General). Read only where the
//   service prints no troparion or kontakion of its own AND names its fallback
//   (`general_fallback`, hand-entered): encoding_rule_v2.md 2.1.
//
// Returns { section, cited, rank, kind, rule, saintName, hours: { <hour>: { troparia:
// [slot...], kontakion: slot } }, troparion_alt, notes }.
// slot = { role: 'sunday'|'feast'|'saint', source: 'octoechos'|'menaion'|'oca'|'none', node }.
const SUNDAY = Object.freeze({ role: 'sunday', source: 'octoechos', node: null });
const SUNDAY_SECTION = { simple: '1A', six_stichera: '1C', doxology: '1C', polyeleos: '1D', vigil: '1E', great_feast: '1E' };

// General Menaion fallback: the named service's hymn, with the printed
// placeholder replaced by the saint's name in this copy only. The tone is the
// one printed at the end of Vespers when the sites differ (ruling 3). Read only
// where the service prints none of its own AND names its fallback.
function generalHymn(c, h, general, field, role, notes) {
  const g = c.general_fallback; const src = g && general?.[g.type]?.[field];
  if (!h.absent[field] || !isText(src)) return null;
  const text = src.text.replace(/\((name|names|Names)\)/g, g.name ?? '$&');
  const tone = src.tone ?? src.verified_sites?.[0]?.tone ?? null;
  notes.push(`${field}: the page prints none; taken from the General Menaion, ${g.type}.`);
  return { role, source: 'general', node: { ...src, text, tone, path: `general.${g.type}.${field}`, generalType: g.type } };
}

export function hoursPlan(c, base, opts = {}) {
  const { oca = null, sunday = false, general = null } = opts;
  const h = hymnsOf(c, base); const notes = [];
  const feastDay = FEAST_KINDS.includes(c.kind) || feastWithSaint(c);
  const section = c.fekula_section;
  const title = [].concat(c.title ?? []).map((t) => t.text ?? t).join(' ');
  const feastTrop = h.troparia.find(ofFeast) ?? null;
  const saintTrops = h.troparia.filter((n) => !ofFeast(n));
  const pick = (list, feast) => list.find((n) => ofFeast(n) === feast) ?? null;
  const feastKont = pick(h.ode6, true) ?? pick(h.ode3, true) ?? (c.movable ? companionFeast(opts.companion)?.kontakion ?? null : null);
  const saintOde3 = pick(h.ode3, false); const saintOde6 = pick(h.ode6, false);
  const own = feastAlone(c) ? 'feast' : 'saint';

  const slot = (node, role) => {
    if (!node) return null;
    const o = ocaMate(oca, node);
    return o ? { role, source: 'oca', node: { ...o, type: node.type ?? null, saint: node.saint ?? null, path: node.path ?? null }, menaion: node } : { role, source: 'menaion', node };   // `path`: the place in our book it stands in
  };
  const fromGeneral = (field, role) => generalHymn(c, h, general, field, role, notes);
  const gap = (what, absent) => {
    notes.push(absent
      ? `${what}: the Menaion prints none (${absent.reason}) and the entry names no General Menaion service for it.`
      : `${what}: none found in this service.`);
    return { role: what, source: 'none', node: null };
  };
  const firstSixth = (hr) => hr === '1st_hour' || hr === '6th_hour';
  let trop; let kont; let rule; let cited = section;

  if (feastDay) {
    const feast = slot(feastTrop, 'feast') ?? gap('troparion of the feast');
    const saint = slot(saintTrops[0], 'saint');
    const fk = slot(feastKont, 'feast') ?? gap('kontakion of the feast');
    const sk = slot(saintOde6 ?? saintOde3, 'saint');
    if (saintTrops.length > 1) notes.push(`${saintTrops.length} troparia of saints are printed; "if there be troparia for two saints, they are alternated" (2G1). The first is shown.`);
    const apodosis = section === '2G3';
    const high = section === '2G2' || section === '2G4';
    if (!sunday) {
      if (apodosis) {
        // 2G3 reads "troparion and kontakion of the feast". Where the day also prints a
        // troparion of its saints, ODS vol. III adds it at Glory (25 Nov, weekday: "At
        // each Hour: troparion of the feast; Glory, troparion of the Hieromartyrs ...
        // kontakion of the feast"). Printed first: it is read when the page prints one.
        trop = () => [feast, ...(saint ? [saint] : [])]; kont = () => fk;
        rule = saint ? '§2G3: troparion of the feast, Glory, of the saints (ODS vol. III, 25 November); kontakion of the feast.'
                     : '§2G3: troparion and kontakion of the feast.';
      }
      else {
        trop = () => [feast, ...(saint ? [saint] : [])];
        if ((high || c.rank === 'doxology') && sk) {
          const saintFirst = section === '2G4';
          kont = (hr) => (firstSixth(hr) === saintFirst ? sk : fk);
          rule = `§${section}: troparion of the feast, Glory, of the saint; kontakion of the ${saintFirst ? 'saint' : 'feast'} at the 1st and 6th Hours, of the ${saintFirst ? 'feast' : 'saint'} at the 3rd and 9th.`;
        } else { kont = () => fk; rule = `§${section}: troparion of the feast, Glory, of the saint; kontakion of the feast only.`; }
      }
    } else if (apodosis) {
      cited = '1F3';
      // ODS 2nd ed. note 25 reasons that nothing of the feast ought to be read at the
      // 9th Hour. It is NOT applied (ruled on the evidence, 14 Nov 2026): the 3rd
      // edition, vol. III, appoints the feast "at each Hour" or by name at the Ninth
      // in every apodosis entry it prints (8 of 8), Sunday and weekday alike.
      trop = () => [SUNDAY, feast];
      kont = (hr) => (firstSixth(hr) ? fk : SUNDAY);
      rule = '§1F3: Sunday troparion and troparion of the feast; kontakion of the feast at the 1st and 6th Hours, the Sunday kontakion at the 3rd and 9th.';
    } else {
      const four = high || c.rank === 'doxology';
      cited = high ? '1F2' : '1F1';
      trop = (hr) => [SUNDAY, firstSixth(hr) ? feast : (saint ?? feast)];
      kont = four
        ? (hr) => ({ '1st_hour': fk, '3rd_hour': SUNDAY, '6th_hour': sk ?? fk, '9th_hour': fk }[hr])
        : (hr) => (firstSixth(hr) ? fk : SUNDAY);
      rule = `§${cited}: Sunday troparion, with the troparion of the feast at the 1st and 6th Hours and of the saint at the 3rd and 9th; kontakion: ${four ? '1st feast, 3rd Sunday, 6th saint, 9th feast' : 'of the feast at the 1st and 6th Hours, the Sunday kontakion at the 3rd and 9th'}.`;
    }
  } else {
    const first = slot(saintTrops[0] ?? feastTrop, own) ?? fromGeneral('troparion', own) ?? gap('troparion', h.absent.troparion);
    const second = slot(saintTrops[1], 'saint');
    const double = section === '2B' && second;
    if (second && !double) notes.push(`${saintTrops.length} troparia are printed; the first is shown.`);
    // Two kontakia (after Ode III and after Ode VI): V1's rule is kept (ruling 10):
    // Ode III at the 1st and 6th Hours, Ode VI at the 3rd and 9th.
    const k6 = saintOde6 ?? feastKont; const k3 = saintOde3;
    const m6 = slot(k6, own); const m3 = slot(k3, own);
    const one = m6 ?? m3 ?? fromGeneral('kontakion', own) ?? null;
    const lordsFeast = c.rank === 'great_feast' && !/THEOTOKOS/i.test(title);
    if (sunday && lordsFeast) notes.push('A feast of the Lord on a Sunday supersedes the Sunday service (ODS ch. 5): the weekday order is given.');
    if (!sunday || lordsFeast) {
      trop = () => (double ? [first, second] : [first]);
      if (m3 && m6) { kont = (hr) => (firstSixth(hr) ? m3 : m6); rule = `§${section}: troparion from the Menaion; two kontakia are printed: that after Ode III at the 1st and 6th Hours, that after Ode VI at the 3rd and 9th.`; }
      else { kont = () => one ?? gap('kontakion', h.absent.kontakion); rule = `§${section}: troparion and kontakion from the Menaion.`; }
    } else {
      cited = double ? '1B' : (SUNDAY_SECTION[c.rank] ?? '1A');
      trop = (hr) => [SUNDAY, double && !firstSixth(hr) ? second : first];
      if (c.rank === 'great_feast') {
        kont = (hr) => (firstSixth(hr) ? SUNDAY : (one ?? SUNDAY));
        rule = '§1E, feast of the Theotokos: Sunday troparion, Glory, of the feast; the Sunday kontakion at the 1st and 6th Hours, that of the feast at the 3rd and 9th.';
      } else if (['doxology', 'polyeleos', 'vigil'].includes(c.rank)) {
        kont = (hr) => (firstSixth(hr) ? (one ?? SUNDAY) : SUNDAY);
        rule = `§${cited}: Sunday troparion, Glory, the troparion from the Menaion; the kontakion from the Menaion at the 1st and 6th Hours, the Sunday kontakion at the 3rd and 9th.`;
      } else {
        kont = () => SUNDAY;
        rule = `§${cited}: Sunday troparion, Glory, the troparion ${double ? 'of the first saint at the 1st and 6th Hours, of the second at the 3rd and 9th' : 'from the Menaion'}; only the Sunday kontakion is read.`;
      }
    }
  }
  let hours = Object.fromEntries(HOURS.map((hr) => [hr, { troparia: trop(hr), kontakion: kont(hr) }]));
  // ODS 3rd ed. vol. III prints an order for this service on this day: it overrides
  // the general rule (ruled 14 Nov 2026). opts.order is the entry from
  // src/data/ods_v3/orders.js; each name in it is bound to what the page prints.
  let ods3 = null;
  if (opts.order?.hours) {
    const o = opts.order.hours; const cite = ods3Cite(opts.order, 'hours'); const unbound = [];
    const bind = (who, what) => {
      if (who === 'sunday') return SUNDAY;
      const list = what === 'troparion' ? h.troparia : [...h.ode6, ...h.ode3];
      // A movable Sunday in a forefeast takes the kontakion of the forefeast from the service of the day (companionFeast).
      // 'feast:ode3' / 'feast:ode6': the kontakion of the feast the page prints after that ode,
      // where it prints two (5 January, ODS vol. III p. 124).
      const byOde = /^feast:ode([36])$/.exec(who);
      if (byOde) return what === 'kontakion' ? slot((byOde[1] === '3' ? h.ode3 : h.ode6).find(ofFeast) ?? null, 'feast') : null;
      if (who === 'feast') return slot(feastAlone(c) ? list[0] : list.find(ofFeast) ?? (c.movable && what === 'kontakion' ? companionFeast(opts.companion)?.kontakion ?? null : null), 'feast');
      if (who === 'saint') return slot(list.find((n) => !ofFeast(n)), 'saint') ?? generalHymn(c, h, general, what, 'saint', notes);
      const tagged = list.find((n) => (n.saint ?? '').includes(who.replace(/^saint:/, '')));
      return tagged ? { role: 'saint', source: 'menaion', node: tagged } : null;
    };
    const key = (x) => [...x.troparia, x.kontakion].map((sl) => sl?.node?.path ?? sl?.role ?? '-').join('|');
    const bound = {};
    for (const hr of HOURS) {
      const t = o.troparia[hr].map((who) => bind(who, 'troparion') ?? (unbound.push(`${hr}: troparion ${who}`), null)).filter(Boolean);
      const k = bind(o.kontakion[hr], 'kontakion') ?? (unbound.push(`${hr}: kontakion ${o.kontakion[hr]}`), null);
      bound[hr] = { troparia: t, kontakion: k };
    }
    if (unbound.length) notes.push(`${cite} appoints hymns this page does not print (${unbound.join('; ')}); the general rule is kept.`);
    else {
      const changed = HOURS.filter((hr) => key(bound[hr]) !== key(hours[hr]));
      const say = (who) => who.replace(/^saint:/, '').replace('sunday', 'of the resurrection').replace(/^feast:ode([36])$/, (_, n) => `of the feast (after Ode ${n === '3' ? 'III' : 'VI'})`).replace(/^feast$/, 'of the feast').replace(/^saint$/, 'of the saints');
      const same = (f) => HOURS.every((hr) => JSON.stringify(f(hr)) === JSON.stringify(f(HOURS[0])));
      const tWords = same((hr) => o.troparia[hr]) ? o.troparia[HOURS[0]].map(say).join(', then ') : HOURS.map((hr) => `${hr.replace('_hour', '')}: ${o.troparia[hr].map(say).join(', ')}`).join('; ');
      const kWords = same((hr) => o.kontakion[hr]) ? say(o.kontakion[HOURS[0]]) : HOURS.map((hr) => `${hr.replace('_hour', '')} ${say(o.kontakion[hr])}`).join(', ');
      ods3 = { id: opts.order.id, cite, changed, general: { rule, cited } };
      hours = bound; rule = `${cite}: troparion ${tWords}; kontakion ${kWords}.`;
    }
  }
  for (const hr of HOURS) for (const t of hours[hr].troparia) if (t.node && t.node.tone == null) notes.push(`The ${t.role} troparion is printed here with no tone.`);
  return { section, cited, rank: c.rank, kind: c.kind, rule, saintName: title, name: c.name ?? null, dismissal: dismissalOf(c), hours, ods3, troparion_alt: h.troparion_alt, notes: [...new Set(notes)] };
}

// What a service prints for the Liturgy, in print order: prokeimena, Alleluia,
// communion verses, the Epistle and Gospel references, and the hymn sung "instead
// of It is truly meet". Both stored shapes are read (one of each, or lists where a
// feast and a saint each have theirs); a verse is attached to the hymn it follows.
// Nothing is supplied that the page does not print.
export function liturgyPlan(c, base) {
  const l = c.liturgy ?? null;
  const title = [].concat(c.title ?? []).map((t) => t.text ?? t).join(' ');
  const empty = { has: false, title, section: c.fekula_section, rank: c.rank, kind: c.kind, dismissal: dismissalOf(c), prokeimena: [], alleluia: [], communion: [], epistles: [], gospels: [], zadostoinik: null };
  if (!l) return empty;
  const isVerse = (n) => labels(n).includes('refrain') || n.sourceLabel === 'Verse';
  const hymns = (single, verse, list) => {
    const out = [];
    const push = (n, path) => out.push({ tone: n.tone ?? null, text: n.text, stichoi: [], feast: ofFeast(n) || feastAlone(c), who: n.saint ?? null, path: `${base}.liturgy.${path}` });
    if (isText(l[single])) { push(l[single], single); if (isText(l[verse])) out[0].stichoi.push(l[verse].text); }
    // A hymn tagged `resurrection` is the Sunday's own, printed on a movable Sunday's page as a
    // reminder (12-26A, Communion Verse I): the Octoechos gives it, so it is not the service's.
    (l[list] ?? []).forEach((n, i) => { if (!isText(n) || n.saint === 'resurrection') return; if (isVerse(n) && out.length) out[out.length - 1].stichoi.push(n.text); else push(n, `${list}[${i}]`); });
    return out;
  };
  const refs = (single, list) => [].concat(l[single] ?? [], l[list] ?? []).filter((r) => r && r.citation).map((r) => {
    const cit = r.citation; const ref = String(cit.verses).includes(':') ? `${cit.book} ${cit.verses}` : `${cit.book} ${cit.chapter}:${cit.verses}`;
    return { ref, pericope: cit.pericope_number ?? null, heading: r.heading ?? null, basis: r.citation_basis ?? 'printed',
      // Whose reading: the page's own heading over it ("FOR THE FEAST:"), as the capture records it.
      // On the feast's own page (kind 'feast') every reading is the feast's, as every hymn is.
      feast: ofFeast(r) || feastAlone(c) || /for the (fore)?feast/i.test(`${r.note ?? ''} ${r.src?.locus ?? ''}`),
      // "Book c:v (§n)" is the form the lectionary helpers read.
      display: ref + (cit.pericope_number != null ? ` (§${cit.pericope_number})` : '') };
  });
  const zad = isText(l.megalynarion) || isText(l.megalynarion_refrain)
    ? { refrain: l.megalynarion_refrain?.text ?? null, irmos: l.megalynarion?.text ?? null, rubric: l.megalynarion_rubric?.text ?? null, path: `${base}.liturgy.megalynarion` } : null;
  return { has: true, title, section: c.fekula_section, rank: c.rank, kind: c.kind, dismissal: dismissalOf(c), prokeimena: hymns('prokeimenon', 'prokeimenon_verse', 'prokeimena'), alleluia: hymns('alleluia', 'alleluia_verse', 'alleluias'),
    communion: hymns('communion_verse', null, 'communion_verses'), epistles: refs('epistle', 'epistles'), gospels: refs('gospel', 'gospels'), zadostoinik: zad };
}

// "On the Beatitudes, 8 Troparia: 4 from the Oktoechos, and 4 from ODE III of the
// canon of the holy prophet." The page's own rubric says how many troparia, from
// where, and in what order; it is read as printed. Returns the parts in the
// rubric's order: { n, from: 'octoechos' | 'menaion', ode, of, feast }.
const BEAT_NUM = { four: 4, six: 6, eight: 8 };
export function parseBeatitudesRubric(text) {
  if (!text) return [];
  const re = /(\d+|four|six|eight)(?:\s+Troparia)?,?\s+(each\s+)?from\s+(the\s+Oktoechos|ODES?\s+([IVX]+)(?:\s+and\s+([IVX]+))?)/gi;
  const hits = [...text.matchAll(re)]; const out = [];
  hits.forEach((m, i) => {
    const n = BEAT_NUM[m[1].toLowerCase()] ?? Number(m[1]);
    const of = text.slice(m.index + m[0].length, hits[i + 1]?.index ?? text.length).replace(/^[\s,]+|[\s,.]+$/g, '').replace(/(^|[\s,]+)and$/i, '').replace(/^of\s+/, '');
    const feast = /feast/i.test(of);
    if (/Oktoechos/i.test(m[3])) out.push({ n, from: 'octoechos', ode: null, of: null, feast: false });
    else if (m[2] && m[5]) out.push({ n, from: 'menaion', ode: m[4].toUpperCase(), of, feast }, { n, from: 'menaion', ode: m[5].toUpperCase(), of, feast });
    else out.push({ n, from: 'menaion', ode: m[5] ? `${m[4].toUpperCase()} and ${m[5].toUpperCase()}` : m[4].toUpperCase(), of, feast });
  });
  // "4 from ODE III and 4 from ODE VI of the canon of the forefeast": the canon is
  // named once, after the last part it covers.
  for (let i = out.length - 2; i >= 0; i--) if (out[i].from === 'menaion' && !out[i].of && out[i + 1].from === 'menaion') { out[i].of = out[i + 1].of; out[i].feast = out[i + 1].feast; }
  return out;
}

// The Beatitude troparia a service prints, set against its own rubric. A troparion
// marked to be sung twice stands twice. `complete` is false when the rubric and the
// printed troparia do not add up; nothing is supplied to make them agree.
export function beatitudesOf(c, base) {
  const l = c.liturgy ?? {};
  const rubric = l.beatitudes_rubric?.text ?? null;
  const items = [];
  (l.beatitudes ?? []).forEach((n, i) => {
    if (!isText(n)) return;
    for (let r = 0; r < (n.repeat ?? 1); r++) items.push({ text: n.text, labels: labels(n), repeat: r > 0, path: `${base}.liturgy.beatitudes[${i}]` });
  });
  const parts = parseBeatitudesRubric(rubric); let k = 0;
  // "10 or 12 Troparia: Consult the Typicon for details" (12-18B): the rubric names no parts
  // and the page prints its own troparia under it. They are one part, as printed.
  if (!parts.length && items.length && /Consult the Typicon/i.test(rubric ?? '')) parts.push({ n: items.length, from: 'menaion', ode: null, of: null, feast: false });
  for (const g of parts) if (g.from === 'menaion') { g.items = items.slice(k, k + g.n); k += g.n; if (feastAlone(c)) g.feast = true; }
  const appointed = parts.filter((g) => g.from === 'menaion').reduce((a, g) => a + g.n, 0);
  const complete = !!rubric && parts.length > 0 && appointed === items.length;
  const note = !rubric ? null : !parts.length ? 'The Beatitudes rubric could not be read into parts.'
    : complete ? null : `The rubric appoints ${appointed} troparia from the Menaion; the page prints ${items.length}.`;
  return { rubric, parts, items, total: parts.reduce((a, g) => a + g.n, 0), complete, note, antiphons: !!l.antiphons };
}

// What a service gives the Liturgy at the Little Entrance: its troparia and
// kontakia as printed for the Liturgy, and its Beatitude troparia. WHICH of them
// are sung, and in what order with the Sunday, the temple and the day of the
// week, is Fekula's table by temple (src/lib/liturgy-entrance.js); this only says
// what the page holds for each place.
//
// PRINTED FIRST: the lists printed at the Liturgy are read where the page has
// them; a troparion or kontakion printed apart for the Liturgy (R-1) is read in
// place of the one at Vespers or Matins; otherwise those are read.
//
// Returns { section, rank, kind, saintName, lordsFeast, feast: { troparion,
// kontakion }, saints: { troparia: [slot], kontakia: [slot] }, alternates,
// rubrics, beatitudes, notes }. slot as in hoursPlan.
export function entrancePlan(c, base, opts = {}) {
  const { general = null, oca = null } = opts;
  const h = hymnsOf(c, base); const l = c.liturgy ?? {}; const notes = [];
  const title = [].concat(c.title ?? []).map((t) => t.text ?? t).join(' ');
  const feastDay = FEAST_KINDS.includes(c.kind) || feastWithSaint(c);
  // A rubric printed among the hymns ("Troparion of the Temple: (Theotokos or Saint)", 01-03)
  // is not a hymn of the list; it keeps its stored index.
  const texts = (key) => (l[key] ?? []).map((n, i) => (isText(n) && ![].concat(n.label ?? []).includes('rubric') ? { ...n, path: `${base}.liturgy.${key}[${i}]` } : null)).filter(Boolean);
  const isAlt = (n) => /^Or this/i.test(n.sourceLabel ?? '');
  const onePerSaint = (list) => { const seen = new Set(); return list.filter((n) => !n.saint || (!seen.has(n.saint) && seen.add(n.saint))); };

  let trops = texts('troparia');
  if (!trops.length) trops = isText(l.liturgy_troparion) ? [{ ...l.liturgy_troparion, path: `${base}.liturgy.liturgy_troparion` }] : h.troparia;
  const alternates = [...trops.filter(isAlt), ...(isText(l.troparion_alternate) ? [{ ...l.troparion_alternate, path: `${base}.liturgy.troparion_alternate` }] : h.troparion_alt ? [h.troparion_alt] : [])];
  trops = trops.filter((n) => !isAlt(n));
  const feastTrop = feastDay ? trops.find(ofFeast) ?? null : null;
  const saintTrops = onePerSaint(feastDay ? trops.filter((n) => !ofFeast(n)) : trops);

  // Kontakia: each with the ode it follows at Matins, where the page says.
  const odeOf = (n) => (/ODE III\b/i.test(n.sourceLabel ?? '') ? 3 : /ODE VI\b/i.test(n.sourceLabel ?? '') ? 6 : null);
  let konts = texts('kontakia').map((n) => ({ ...n, ode: odeOf(n) }));
  if (!konts.length) konts = isText(l.liturgy_kontakion) ? [{ ...l.liturgy_kontakion, path: `${base}.liturgy.liturgy_kontakion`, ode: null }]
    : [...h.ode3.map((n) => ({ ...n, ode: 3 })), ...h.ode6.map((n) => ({ ...n, ode: 6 }))];
  const feastKont = feastDay ? konts.find(ofFeast) ?? (c.movable ? companionFeast(opts.companion)?.kontakion ?? null : null) : null;
  const pool = feastDay ? konts.filter((n) => !ofFeast(n)) : konts;
  // One saint with a kontakion after Ode III and another after Ode VI: the one
  // after Ode VI is the kontakion of the Liturgy (ODS Appendix A-V, note: "we use
  // the kontakion sung after Ode VI of the canon in Matins", stated there for an
  // icon of the Theotokos and applied here by the same reasoning).
  const saintKonts = []; const byWho = new Map();
  for (const n of pool) { const who = n.saint ?? ''; if (!byWho.has(who)) byWho.set(who, []); byWho.get(who).push(n); }
  let droppedOde3 = false;
  for (const list of byWho.values()) {
    const six = list.filter((n) => n.ode === 6); const three = list.filter((n) => n.ode === 3);
    if (six.length && three.length) { droppedOde3 = true; saintKonts.push(...list.filter((n) => n.ode !== 3)); } else saintKonts.push(...list);
  }
  if (droppedOde3) notes.push('Two kontakia are printed for the commemoration; the one after Ode VI is sung at the Liturgy (ODS Appendix A-V note, by the same reasoning).');

  const slot = (node, role) => {
    if (!node) return null;
    const o = ocaMate(oca, node);
    return o ? { role, source: 'oca', node: { ...o, type: node.type ?? null, saint: node.saint ?? null, path: node.path ?? null }, menaion: node } : { role, source: 'menaion', node };   // `path`: the place in our book it stands in
  };
  const own = feastAlone(c) ? 'feast' : 'saint';
  // Each hymn the page gives is shown in the OCA's words where the register holds
  // its mate (ruled 15 Nov 2026: hymn by hymn, never by what the OCA appoints for the date).
  const troparia = saintTrops.map((n) => slot(n, own));
  const kontakia = saintKonts.map((n) => slot(n, own));
  // Where the only troparion printed is the set-aside saint's (sundayService), none is supplied
  // from the General Menaion: the first saint has none, and the feast's is sung (section 2G1, note).
  if (!troparia.length && !c.set_aside?.length) { const t = generalHymn(c, h, general, 'troparion', own, notes); if (t) troparia.push(t); }
  if (!kontakia.length) { const k = generalHymn(c, h, general, 'kontakion', own, notes); if (k) kontakia.push(k); }
  if (alternates.length) notes.push(`${alternates.length === 1 ? 'An alternative troparion is' : 'Alternative troparia are'} printed ("Or this Troparion"); the first printed is shown.`);
  const beatitudes = beatitudesOf(c, base);
  // A feast carrying a saint is not a feast that owns its Liturgy: the resolver is told so.
  return { section: c.fekula_section, rank: c.rank, kind: feastWithSaint(c) ? 'feast_with_saint' : c.kind, saintName: title, name: c.name ?? null,
    setAside: c.set_aside ?? null,   // sundayService: the second saint of a double commemoration, set aside on a Sunday in a feast period
    lordsFeast: c.rank === 'great_feast' && !/THEOTOKOS/i.test(title),
    feast: { troparion: slot(feastTrop, 'feast'), kontakion: slot(feastKont, 'feast') },
    saints: { troparia, kontakia }, alternates,
    rubrics: { troparia: l.troparia_rubric?.text ?? null, kontakion: l.kontakion_rubric?.text ?? null },
    order: opts.order ?? null,   // ODS vol. III's order for this service on this day, when it prints one
    feastBeatitudes: opts.feastBeatitudes ?? null,   // the feast's own canon troparia an order appoints (feastCanonBeatitudes)
    beatitudes, trisagion: isText(l.trisagion_replacement) ? { text: l.trisagion_replacement.text, path: `${base}.liturgy.trisagion_replacement` } : null,
    // The feast's own entry verse, printed "Instead of O come let us worship" (12-25).
    entranceVerse: isText(l.entrance_verse) ? { text: l.entrance_verse.text, rubric: l.entrance_verse_rubric?.text ?? null, path: `${base}.liturgy.entrance_verse` } : null,
    notes: [...new Set(notes)] };
}

// The OCA mates of every hymn under a stored value (a day, a commemoration), from the
// match register: Map<text key, OCA node>, or null when there are none. Hymn to hymn;
// the date plays no part.
export async function ocaFor(stored) {
  const map = await ocaMatesFor(textsUnder(stored));
  return map.size ? map : null;
}

// Text as shown or sung: the undefined OCA '^' mark hidden (Q-0007).
export const shown = (node) => (node ? stripCaret(node.text) : null);
