// Gate: the date-specific orders of ODS 3rd ed. vol. III (src/data/ods_v3/orders.js)
// as applied by the tool's own code. For every order:
//   - its service must exist in Menaion V2 and every name in it must bind to a hymn
//     the page prints (a name that binds to nothing fails);
//   - what the tool gives WITH the order must be exactly the order;
//   - and the general rule (ODS 2nd ed. ch. 1, 2) is run beside it, to report where
//     vol. III changes the result. A change is not an error: it is the override at work.
// Vespers is CHECKED place by place against the tool's resolvers (printed first, then
// the general rule); where they differ the gate fails until the order drives that place.
// OWED lists parts of an order the code does not yet drive; the gate fails if a part
// is neither driven nor listed there.
//   node tools/test_ods_v3_orders.mjs
import { loadMenaionV2Month, loadMenaionV2General } from '../src/data/menaion_v2/index.js';
import { servicesOf, allServicesOf, hoursPlan, entrancePlan, liturgyPlan, feastCanonBeatitudes, datedService, companionFeast, HOURS } from '../src/data/menaion_v2/adapter.js';
import { resolveEntrance, resolveBeatitudes } from '../src/lib/liturgy-entrance.js';
import { resolveLiturgyPropers } from '../src/lib/liturgy-propers.js';
import { readingsForDay } from '../src/lib/readings.js';
import { resolveLicClosers, resolveLicStichera, resolveAposticha, resolveLitiya, resolveVespersTroparia, resolveVespersReadings } from '../src/lib/vespers-propers.js';
import { ODS3_ORDERS, ods3OrderFor } from '../src/data/ods_v3/orders.js';
import * as OctoV2 from '../src/data/octoechos_v2/adapter.js';

for (let t = 1; t <= 8; t++) await OctoV2.loadV2Tone(t);
const general = await loadMenaionV2General();
let bad = 0; const fail = (m) => { bad++; console.log('  ERROR', m); };
// Parts of an order recorded here but not yet driving the tool.
const OWED = {};
const DRIVEN = new Set(['page', 'beatitudes', 'feastOdes', 'feastOdesOfDay', 'entrance', 'prokeimenon', 'alleluia', 'communion', 'epistle', 'gospel', 'saturday']);

const TEMPLES = Object.fromEntries(['lord', 'theotokos', 'saint'].map((type) => [type, { type, label: type, troparion: { tone: 4, text: 'T' }, kontakion: { tone: 3, text: 'K' } }]));
const src = (temple) => ({ temple,
  sundayTroparion: (t) => OctoV2.getV2Troparion(t), sundayKontakion: (t) => OctoV2.getV2Kontakion(t),
  dowKontakia: () => [{ label: 'day', tone: 2, text: 'x' }], dowTroparia: () => [{ label: 'day', tone: 2, text: 'x' }],
  departedKontakion: { tone: 8, text: 'x' }, protectress: { tone: 6, text: 'x' },
  sunProkeimenon: (t) => OctoV2.getV2LiturgyProkeimenon(t), sunAlleluia: (t) => OctoV2.getV2LiturgyAlleluia(t),
  dailyPropers: (k) => OctoV2.getV2DailyLiturgyPropers(k),
  sundayBeatitudes: (t) => OctoV2.resolveV2Ref(`tone${t}.liturgy.beatitudes`, t) || null,
  weekdayBeatitudes: (t, d) => OctoV2.resolveV2Ref(`tone${t}.liturgy_weekday.${d}.beatitudes`, t) || null });
const slotsOf = (els) => els.filter((e) => /^lit-tk-\d+-/.test(e.id)).map((e) => (/^(Glory… Now and ever…|Glory…|Now and ever…)/.exec(e.label)?.[1] ?? '').replace('Glory… Now and ever…', 'GN:').replace('Glory…', 'G:').replace('Now and ever…', 'N:') + e.id.replace(/^lit-tk-\d+-/, '').replace(/-\d+$/, ''));
// A saint slot holds every hymn the page prints for the saints: fold repeats for comparison.
const fold = (list) => list.map((x) => x.replace(/^(G|N|GN):/, '')).filter((x, i, a) => x !== a[i - 1]).join(',');

const octo = {
  sundayDogmatikon: (t) => OctoV2.getV2SundayVespers(t)?.dogmatikon ?? null, dogmatikon: (t) => OctoV2.getV2Dogmatikon(t),
  doxTheotokion: (t, eve) => OctoV2.getV2DoxasticonTheotokion(t, eve), evening: (t, eve) => OctoV2.getV2WeekdayVespers(t, eve)?.lic_theotokion ?? null,
  sundayLic: (t) => OctoV2.getV2SundayVespers(t)?.lic ?? [], eveningLic: (t, eve) => OctoV2.getV2WeekdayVespers(t, eve)?.lic ?? [],
  apostichaTheotokion: (t) => OctoV2.getV2ApostichaTheotokion(t), sundayApostichaTheotokion: (t) => OctoV2.getV2SundayVespers(t)?.aposticha_theotokion ?? null,
  eveningApostichaTheotokion: (t, eve) => OctoV2.getV2WeekdayVespers(t, eve)?.aposticha_theotokion ?? null,
  resTroparion: (t) => OctoV2.getV2Troparion(t), resDismissalTheotokion: (t) => OctoV2.getV2ResDismissalTheotokion(t), dailyDismissalTheotokion: (t, eve) => OctoV2.getV2DailyDismissalTheotokion(t, eve) };
// Vespers of an order, checked against the tool's own resolvers on one evening.
// WEEK is a tone of the week no hymn of these services is in, so "tone of the week" is unambiguous.
const WEEK = 5;
let COMPANION = null;   // the day's own service beside a movable Sunday (set per order)
function checkVespers(id, o, c, base, eveDow, label, report) {
  const V = { ...o.vespers, ...(eveDow === 5 ? o.vespers.friday ?? {} : {}) }; const order = { id, ...o }; const a = { c, base, eveDow, tone: WEEK, octo, order };
  const bad = (what, got, want) => fail(`${id} Vespers (${label}) ${what}: tool ${got}; the order ${want}`);
  const tn = (x) => (x === 'week' ? WEEK : Number(x));
  // a hymn against a name: 'feast', 'saint', 'saint:Name', 'doxasticon:6', 'dogmatikon:week', 'theotokion:2'
  const is = (sl, want) => { if (want == null) return sl == null; if (!sl) return false; const [k, arg] = want.split(':');
    if (k === 'feast') return sl.kind === 'feast';
    if (k === 'saint') return sl.kind !== 'feast' && sl.source === 'menaion' && (!arg || (sl.node?.saint ?? '').includes(arg));
    return sl.kind === k && (sl.tone ?? sl.node?.tone) === tn(arg); };
  const show = (sl) => (sl ? `${sl.kind}/T${sl.tone ?? sl.node?.tone}${sl.node?.saint ? '(' + sl.node.saint + ')' : ''}` : 'none');
  // Lord, I have cried
  const st = resolveLicStichera(a); const runs = [];
  for (const x of st.stichera) { const g = x.group === 'saint' && x.who ? 'saint:' + x.who : x.group; if (runs.length && runs.at(-1)[0] === g) runs.at(-1)[1]++; else runs.push([g, 1]); }
  const wantRuns = V.lic.map(([w, n]) => `${w}x${n}`); const gotRuns = runs.map(([g, n], i) => `${V.lic[i] && g.startsWith(V.lic[i][0]) ? V.lic[i][0] : g}x${n}`);
  if (gotRuns.join(' ') !== wantRuns.join(' ')) bad('stichera', runs.map((r) => r.join('x')).join(' + '), wantRuns.join(' + '));
  const cl = resolveLicClosers(a);
  if (V.licGlory == null ? !(cl.combined && is(cl.bothNow, V.licBothNow)) : !(is(cl.glory, V.licGlory) && is(cl.bothNow, V.licBothNow))) bad('Glory / Both now', `${show(cl.glory)} / ${show(cl.bothNow)}${cl.combined ? ' (one hymn)' : ''}`, `${V.licGlory ?? 'one hymn'} / ${V.licBothNow}`);
  // Entrance and readings
  const rd = resolveVespersReadings(a);
  if (rd.entrance !== V.entrance) bad('entrance', rd.entrance, V.entrance);
  const refs = rd.readings.map((r) => r.display ?? r.ref ?? '');
  if (refs.length !== V.readings.length || V.readings.some((r, i) => !refs[i].includes(r))) bad('readings', refs.join(' ; ') || 'none', V.readings.join(' ; ') || 'none');
  // Litiya (the temple's sticheron is the parish's own and is not counted)
  const li = resolveLitiya({ c, base, eveDow, order, companion: companionFeast(COMPANION) }); const liBare = resolveLitiya({ c, base, eveDow });
  if (V.litiya) {
    const n = V.litiya.stichera.filter(([w]) => w !== 'temple').reduce((x, [, k]) => x + k, 0);
    if (!li) bad('Litiya', 'none', `${n} stichera`);
    else {
      if (li.stichera.length !== n) bad('Litiya stichera', li.stichera.length, n);
      if (V.litiya.glory == null ? !(li.combined && is(li.bothNow, V.litiya.bothNow)) : !(is(li.glory, V.litiya.glory) && is(li.bothNow, V.litiya.bothNow))) bad('Litiya Glory / Both now', `${show(li.glory)} / ${show(li.bothNow)}`, `${V.litiya.glory ?? 'one hymn'} / ${V.litiya.bothNow}`);
      if (V.litiya.compose && li.bothNow?.node?.path !== `${base}.${V.litiya.compose.closer}`) bad('Litiya closing hymn', li.bothNow?.node?.path, V.litiya.compose.closer);
      if (!liBare) report.add(`Vespers (${label}) Litiya: CHANGES the general rule (none shown) to the one the order composes`);
    }
  } else if (li) bad('Litiya', `${li.stichera.length} stichera`, 'none appointed');
  // Aposticha
  const ap = resolveAposticha(a); const A = V.aposticha;
  if (ap.stichera.source !== A.from) bad('Aposticha stichera', ap.stichera.source, A.from);
  if (A.from === 'menaion') { const k = ap.stichera.items.filter((x) => x.kind === 'sticheron').length; if (k !== A.count) bad('Aposticha count', k, A.count); }
  if (A.glory == null ? !(ap.combined && is(ap.bothNow, A.bothNow)) : !(is(ap.glory, A.glory) && is(ap.bothNow, A.bothNow))) bad('Aposticha Glory / Both now', `${show(ap.glory)} / ${show(ap.bothNow)}`, `${A.glory ?? 'one hymn'} / ${A.bothNow}`);
  // Troparia
  const tr = resolveVespersTroparia({ ...a, own: {} });
  const got = tr.items.map((i) => ({ glory: 'G:', bothNow: 'N:', gloryBothNow: 'GN:' }[i.lead] ?? '') + (i.kind === 'theotokion' ? 'theotokion:' + (i.tone === WEEK ? 'week' : i.tone) : i.kind));
  const want = V.troparia.map((w) => w.replace(/saint:.*/, 'saint'));
  if (got.join(' | ') !== want.join(' | ')) bad('troparia', got.join(' | '), want.join(' | '));
}

let orders = 0; let changes = 0;
for (const [id, o] of Object.entries(ODS3_ORDERS)) {
  orders++; const order = { id, ...o }; const key = o.service.slice(0, 5);
  const svc = allServicesOf((await loadMenaionV2Month(key.slice(0, 2)))?.[key], key).find((x) => x.path === o.service);
  if (!svc) { fail(`${id}: ${o.service} is not in Menaion V2`); continue; }
  // A movable Sunday is run as it stands on the first date of the order (its dated view), with
  // the first fixed service of that date beside it, as the tool gives it (servicesOn).
  const onDate = svc.c.movable && o.dates ? o.dates[0] : null;
  const c = onDate ? datedService(svc.c, onDate) : svc.c;
  const fixedOfDay = onDate ? servicesOf((await loadMenaionV2Month(onDate.slice(0, 2)))?.[onDate], onDate)[0] : null;
  COMPANION = fixedOfDay ? { c: fixedOfDay.c, path: fixedOfDay.path } : null;
  const sunday = o.day === 'sunday'; const saturday = o.day === 'saturday'; const dow = sunday ? 0 : saturday ? 6 : 3;
  // rank null: the book prints no rank for the entry (the Eve of the Nativity).
  if (o.rank != null && o.rank !== c.rank) fail(`${id}: vol. III prints ${o.rank}; Menaion V2 stores ${c.rank}`);
  const period = ['forefeast', 'afterfeast', 'apodosis'].includes(c.kind) ? c.kind : null;
  const ld = { dow, isSunday: sunday, tone: 3, season: period ?? (sunday ? 'sunday' : 'ordinary'), feastPeriod: period ? { periodType: period, feast: { name: 'the feast', forLord: false } } : null };
  const report = []; report.add = (m) => { changes++; report.push(m); };

  // Vespers: the evening before. A weekday order is run on a Tuesday and a Friday
  // evening, a Sunday order on Saturday evening.
  if (o.vespers) {
    const before = bad;
    if (sunday) checkVespers(id, o, c, svc.path, 6, 'Saturday evening', report);
    else if (saturday) checkVespers(id, o, c, svc.path, 5, 'Friday evening', report);
    // A weekday order that has a Saturday order beside it is not run on a Friday evening.
    else { checkVespers(id, o, c, svc.path, 2, 'Tuesday evening', report); if (!Object.values(ODS3_ORDERS).some((p) => p.service === o.service && p.day === 'saturday')) checkVespers(id, o, c, svc.path, 5, 'Friday evening', report); }
    if (bad === before && !report.some((r) => /^Vespers/.test(r))) report.push('Vespers: the tool already gives the order (stichera, Glory and Both now, entrance, readings, Litiya, Aposticha, troparia)');
    else if (bad === before) report.push('Vespers: otherwise the tool already gives the order');
  }

  // A service the book replaces: the order must not also carry a part for it, and the
  // look-up the tool uses must return this order on its day.
  if (o.notServed) {
    for (const [k, v] of Object.entries(o.notServed)) {
      if (!['hours', 'typica', 'liturgy', 'vespers'].includes(k) || !['royal_hours', 'vesperal_liturgy', 'festal_vespers'].includes(v)) fail(`${id}: notServed.${k} = ${v} is not in the vocabulary`);
      if (o[k]) fail(`${id}: ${k} is both entered and marked not served`);
    }
    if (ods3OrderFor(o.service, dow)?.id !== id) fail(`${id}: the tool's look-up does not return this order on its day`);
    report.push(`Not served: ${Object.entries(o.notServed).map(([k, v]) => `${k} -> ${v}`).join(', ')} (the tool shows a notice)`);
  }
  if (saturday && ods3OrderFor(o.service, 6)?.id !== id) fail(`${id}: the tool's look-up does not return the Saturday order on a Saturday`);

  // Hours
  if (o.hours) {
    const g = hoursPlan(c, svc.path, { general, sunday, companion: COMPANION }); const w = hoursPlan(c, svc.path, { general, sunday, order, companion: COMPANION });
    if (!w.ods3) fail(`${id}: Hours order did not bind: ${w.notes.filter((n) => /ODS/.test(n)).join(' ')}`);
    else {
      if (!w.rule.startsWith('ODS 3rd ed. vol. III, p. ' + o.hours.page)) fail(`${id}: the Hours rule does not cite vol. III: ${w.rule}`);
      for (const hr of HOURS) {
        const got = w.hours[hr]; const want = o.hours;
        if (got.troparia.length !== want.troparia[hr].length) fail(`${id}: ${hr} has ${got.troparia.length} troparia, the order ${want.troparia[hr].length}`);
        const kw = want.kontakion[hr]; const k = got.kontakion;
        const byOde = /^feast:ode([36])$/.exec(kw);
        const ok = byOde ? k.role === 'feast' && (k.node?.path ?? '').includes(`kontakia_ode${byOde[1]}`) : kw === 'sunday' ? k.role === 'sunday' : kw === 'feast' ? k.role === 'feast' : kw === 'saint' ? k.role === 'saint' : (k.node?.saint ?? '').includes(kw.slice(6));
        if (!ok) fail(`${id}: ${hr} kontakion is not ${kw}`);
      }
      report.push(`Hours: ${w.ods3.changed.length ? 'CHANGES ' + w.ods3.changed.join(', ') + ' (general rule §' + g.cited + ')' : 'the general rule (§' + g.cited + ') already agrees'}`);
      if (w.ods3.changed.length) changes++;
    }
  }
  // Liturgy
  if (o.liturgy) {
    for (const part of Object.keys(o.liturgy)) if (!DRIVEN.has(part) && !OWED[part]) fail(`${id}: liturgy.${part} is neither driven nor listed as owed`);
    // An order that takes troparia of the feast's own canons by date (a movable Sunday): every
    // date it lists must find its four on the feast's page; the first date is run below.
    const month = await loadMenaionV2Month(key.slice(0, 2)); const fo = o.liturgy.feastOdes; let feastBeatitudes = null;
    if (fo) for (const [dk, picks] of Object.entries(fo)) {
      const got = feastCanonBeatitudes(month, c.feast_ref, picks); const want = o.liturgy.beatitudes.find((p) => p[0] === 'feast_canons')?.[1];
      if (!got || got.length !== want) fail(`${id}: ${dk}: the feast's canons give ${got ? got.length : 'no'} Beatitude troparia; the order appoints ${want}`);
      feastBeatitudes ??= got;
      if (o.dates && (dk < o.dates[0] || dk > o.dates[1])) fail(`${id}: feastOdes lists ${dk}, outside the order's dates`);
    }
    if (o.liturgy.feastOdesOfDay) {
      feastBeatitudes = COMPANION ? o.liturgy.feastOdesOfDay.flatMap(([ode, n]) => companionFeast(COMPANION).ode(ode, n)) : null;
      if (!feastBeatitudes || !feastBeatitudes.length) fail(`${id}: the service of ${onDate} gives no troparia of the canon of the forefeast`);
    }
    const plan = entrancePlan(c, svc.path, { general, order, feastBeatitudes, companion: COMPANION }); const bare = { ...plan, order: null };
    for (const [type, temple] of Object.entries(TEMPLES)) {
      const want = Array.isArray(o.liturgy.entrance) ? o.liturgy.entrance : o.liturgy.entrance[type];
      const w = resolveEntrance({ liturgicalData: ld, menaion: plan, sources: src(temple) }); const g = resolveEntrance({ liturgicalData: ld, menaion: bare, sources: src(temple) });
      if (w.unresolved) fail(`${id}: entrance (${type} temple) has an unresolved hymn`);
      if (fold(slotsOf(w.elements)) !== fold(want)) fail(`${id}: entrance (${type} temple)\n      tool:  ${fold(slotsOf(w.elements))}\n      order: ${fold(want)}`);
      // Glory and Both now must stand where the order puts them.
      const marks = (l) => l.filter((x) => /^(G|N|GN):/.test(x)).filter((x, i, a) => x !== a[i - 1]).join(',');
      if (marks(slotsOf(w.elements)) !== marks(want)) fail(`${id}: entrance (${type} temple) Glory / Both now: tool ${marks(slotsOf(w.elements))}, order ${marks(want)}`);
      const same = slotsOf(w.elements).join() === slotsOf(g.elements).join();
      if (!same) { changes++; report.push(`Entrance, ${type} temple: CHANGES the general rule (${g.section}): ${slotsOf(g.elements).join(' ')}  ->  ${slotsOf(w.elements).join(' ')}`); }
      else if (type === 'saint') report.push(`Entrance: the general rule (${g.section}) already agrees in all temples it was run for`);
    }
    const wb = resolveBeatitudes({ liturgicalData: ld, menaion: plan, sources: src(TEMPLES.saint) }); const gb = resolveBeatitudes({ liturgicalData: ld, menaion: bare, sources: src(TEMPLES.saint) });
    if (wb.unresolved) fail(`${id}: Beatitudes ${wb.troparia.length} of ${wb.count}`);
    const bt = (b) => b.troparia.map((x) => x.text.slice(0, 24)).join('|');
    if (bt(wb) !== bt(gb)) { changes++; report.push(`Beatitudes: CHANGES the general rule (${gb.section}, ${gb.troparia.length}) to ${wb.troparia.length}: ${o.liturgy.beatitudes.map((p) => p[0] === 'menaion' ? `${p[2] - p[1]} Menaion` : `${p[1]} ${p[0]}`).join(' + ')}`); }
    else report.push(`Beatitudes: the general rule (${gb.section}) already agrees`);
    const lp = liturgyPlan(c, svc.path);
    const wp = resolveLiturgyPropers({ liturgicalData: ld, menaionPlan: lp, order, sources: src(TEMPLES.saint) });
    if (!wp.ods3) fail(`${id}: the sung propers did not take the order`);
    else for (const [k, part] of [['prokeimena', 'prokeimenon'], ['alleluia', 'alleluia'], ['communion', 'communion']]) {
      const who = (x) => (x.origin === 'menaion' ? (x.feast ? 'feast' : 'saint') : 'day');
      const got = wp[k].map(who).filter((x, i, a) => x !== a[i - 1]); const want = o.liturgy[part];
      // On a Sunday the communion verse of the day is the book's own printed text, not an element.
      const wantHere = k === 'communion' && sunday ? want.filter((x) => x !== 'day') : want;
      if (got.join() !== wantHere.join()) fail(`${id}: ${part}: tool ${got.join('+') || 'none'}, order ${wantHere.join('+')}`);
      const gen = wp.ods3.general[k].map(who).filter((x, i, a) => x !== a[i - 1]);
      if (gen.join() !== got.join()) { changes++; report.push(`${part}: CHANGES the general rule (${gen.join(' + ')}) to ${got.join(' + ')}`); }
    }
    // Epistle and Gospel, on the day and (where the order prints one) on a Saturday.
    const refs = { e: lp.epistles, g: lp.gospels }; const daily = { e: 'Romans 5:1-10 (§88)', g: 'Matthew 6:22-33 (§18)' };
    for (const sat of (o.liturgy.saturday ? [false, true] : [false])) {
      const l2 = sat ? { ...ld, dow: 6 } : ld;
      const first = lp.epistles[0] || lp.gospels[0] ? { e: lp.epistles[0]?.display ?? null, g: lp.gospels[0]?.display ?? null } : null;
      const w = readingsForDay({ liturgicalData: l2, rank: c.rank, kind: c.kind, dailyReading: daily, feastReading: first, menaionRefs: refs, order });
      const g = readingsForDay({ liturgicalData: l2, rank: c.rank, kind: c.kind, dailyReading: daily, feastReading: first, menaionRefs: refs });
      if (!w.ods3) { fail(`${id}: the readings did not take the order`); continue; }
      if (w.ods3.unbound.length) fail(`${id}: the order names readings the page does not print: ${w.ods3.unbound.join(', ')}`);
      for (const [slot, part] of [['e', 'epistle'], ['g', 'gospel']]) {
        const want = (sat && o.liturgy.saturday[part]) || o.liturgy[part];
        const seq = (r) => (r.groups.find((x) => x.slot === slot)?.items ?? []).map((x) => (x.source === 'day' ? 'day' : x.who ?? 'menaion'));
        if (seq(w).join() !== want.join()) fail(`${id}: ${part}${sat ? ' (Saturday)' : ''}: tool ${seq(w).join('+')}, order ${want.join('+')}`);
        const gs = (g.groups.find((x) => x.slot === slot)?.items ?? []).map((x) => x.ref).join(' ; '); const ws = (w.groups.find((x) => x.slot === slot)?.items ?? []).map((x) => x.ref).join(' ; ');
        if (gs !== ws) { changes++; report.push(`${part}${sat ? ' (Saturday)' : ''}: CHANGES the general rule (${gs})  ->  ${ws}`); }
      }
    }
    for (const part of Object.keys(o.liturgy)) if (OWED[part] && part !== 'saturday') report.push(`${part}: recorded (${o.liturgy[part].join(' + ')}); NOT YET DRIVEN: ${OWED[part]}`);
  }
  console.log(`${id}  ${o.service}  ${o.day}  pp. ${o.pages.join('-')}`); for (const r of report) console.log('    ' + r);
}
console.log(`ODS vol. III orders: ${orders} orders, ${changes} places where the order changes the general rule, ${bad} errors`);
process.exit(bad ? 1 : 0);
