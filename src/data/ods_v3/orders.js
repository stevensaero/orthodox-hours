// HAND-KEPT. The date-specific orders of Fekula & Williams, The Order of Divine
// Services, 3rd ed. (2009), vol. III: Services of the Menaion.
//
// RULED (Bill, 14 Nov 2026): where vol. III prints an order for a date, it
// OVERRIDES the general rule (ODS 2nd ed. ch. 1 and 2), so the tool stays in step
// with Fekula. The general rule still serves every date vol. III does not cover.
//
// STANDING RULE: no text of the book is stored in this repo. An order is recorded
// as STRUCTURE only (who, how many, in what sequence), in this tool's own
// vocabulary, with the entry id and the printed page it stands on. The book itself
// is on Bill's machine (Fekula_ODS_SOM_V3/intake; see project_notes.md).
//
// An order belongs to ONE printed Menaion service (`service`: its V2 path) on one
// kind of day (`day`: 'sunday' | 'weekday' = Monday through Saturday). Only dates
// Menaion V2 holds are entered; an entry is added when its date is encoded
// (encoding_rule_v2.md). tools/test_ods_v3_orders.mjs checks every order binds to
// the page and reports where it changes what the general rule gives.
//
// VOCABULARY
//   Hours     troparia: who, in the order read. kontakion: who.
//             'sunday' = of the resurrection, tone of the week (Octoechos)
//             'feast'  = of the feast, as this day's page prints it
//             'saint'  = of the day's saint or saints (the first the page prints)
//             'saint:Name' = the hymn the page tags for that saint
//   Liturgy   beatitudes: parts in order. ['resurrection', n] from the Octoechos;
//             ['octoechos', n]; ['feast_canons', n] = n troparia of the feast's own canons, read
//             from the feast's page by `feastOdes` (date -> [ode, how many from each
//             canon]), or from the canon of the forefeast in the service of the day the
//             Sunday falls on by `feastOdesOfDay` ([ode, how many]); ['menaion', from, to] = the page's printed Beatitude
//             troparia from..to (a troparion marked "Twice" counted twice).
//             entrance: the slot words of src/lib/liturgy-entrance.js, either one
//             list or one per temple { lord, theotokos, saint }. A saint slot holds
//             every hymn the page prints for the saints (the last kontakion of
//             several takes the Glory).
//             prokeimenon / alleluia / communion: whose, in order: 'day' (the
//             Sunday's or the weekday's), 'feast', 'saint'.
//             epistle / gospel: likewise; `saturday` gives the Saturday order where
//             the book prints one.
//   Vespers   lic: the stichera at "Lord, I have cried", [whose, how many] in order
//             ('resurrection' from the Octoechos). licGlory / licBothNow: whose hymn.
//             'dogmatikon:week' = in the tone of the week; 'dogmatikon:8' = Tone 8;
//             'theotokion:2' likewise; 'feast' = the feast's hymn. licGlory null =
//             one hymn at "Glory, Both now". `friday` gives what changes on a Friday
//             evening. entrance: true | false. readings: the references, in order.
//             litiya: [whose, how many] (the temple's sticheron is the parish's own),
//             its Glory and Both now; `compose` where it is drawn from other places
//             of the page (closer: where the closing hymn is stored; count: how
//             many of the feast's Aposticha stichera are taken, all where absent).
//             aposticha: from 'menaion' | 'octoechos', how many, Glory, Both now.
//             troparia: the hymns in order; 'GN:' = at "Glory, Both now", 'G:', 'N:'.
//             On a Sunday the troparia are those sung when no Vigil is served; at a
//             Vigil the book appoints "Theotokos Virgin, rejoice", thrice.
//             Little Compline and Matins are not entered: the tool does not yet
//             assemble their propers.
//   dates     [from, to] 'MM-DD': an order the book gives for a Sunday falling in a span of
//             dates (a movable Sunday, stored under the date the Menaion prints it).
//   Days      `day` is 'sunday', 'weekday' or 'saturday'. A 'saturday' order is given only
//             where the book prints the Saturday apart (the Eve of the Nativity); without
//             one, a Saturday follows the 'weekday' order (ruled by Bill, 25 Dec 2026).
//   notServed where the book appoints ANOTHER service in the place of one the tool assembles,
//             the order names it and the tool shows a notice instead of assembling:
//             { hours | typica | liturgy | vespers: 'royal_hours' | 'vesperal_liturgy' |
//             'festal_vespers' }. Such an order has no part of its own for that service.
//             `day: 'any'` is an order the book gives for every day of the week alike.
const HOURS = ['1st_hour', '3rd_hour', '6th_hour', '9th_hour'];
const each = (v) => Object.fromEntries(HOURS.map((h) => [h, v]));
const pairs = (a, b) => ({ '1st_hour': a, '3rd_hour': b, '6th_hour': a, '9th_hour': b });
const byHour = (a, b, c, d) => ({ '1st_hour': a, '3rd_hour': b, '6th_hour': c, '9th_hour': d });

export const ODS3_ORDERS = {
  // 5 September, Prophet Zacharias and Righteous Elizabeth (the polyeleos service, 09-05A.pdf)
  'ods3-0905-sun': {
    service: '09-05.c1', day: 'sunday', pages: [11, 13], rank: 'polyeleos',
    vespers: { page: 11,
      lic: [['resurrection', 4], ['saint:Zacharias', 3], ['saint:Elizabeth', 3]], licGlory: 'saint:Zacharias', licBothNow: 'dogmatikon:week',
      entrance: true, readings: ['Genesis 18:1-14', 'Judges 13:2-20', '1 Kings 1:9-20'],
      litiya: { stichera: [['temple', 1], ['saint', 3]], glory: 'doxasticon:6', bothNow: 'theotokion:6' },
      aposticha: { from: 'octoechos', count: 4, glory: 'saint:Zacharias', bothNow: 'theotokion:2' },
      troparia: ['sunday', 'G:saint', 'N:theotokion:2'] },
    hours: { page: 13, troparia: each(['sunday', 'saint']),
      kontakion: byHour('saint:Zacharias', 'sunday', 'saint:Elizabeth', 'sunday') },
    liturgy: { page: 13,
      beatitudes: [['resurrection', 4], ['menaion', 0, 4], ['menaion', 4, 8]],
      entrance: {
        lord: ['sunday_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:sunday_kontakion'],
        theotokos: ['sunday_troparion', 'temple_troparion', 'saint_troparion', 'sunday_kontakion', 'G:saint_kontakion', 'N:temple_kontakion'],
        saint: ['sunday_troparion', 'temple_troparion', 'saint_troparion', 'sunday_kontakion', 'temple_kontakion', 'G:saint_kontakion', 'N:steadfast_protectress'] },
      prokeimenon: ['day', 'saint'], alleluia: ['day', 'saint'], communion: ['day', 'saint'],
      epistle: ['day', 'saint'], gospel: ['day', 'saint'] },
  },
  'ods3-0905-wkd': {
    service: '09-05.c1', day: 'weekday', pages: [14, 16], rank: 'polyeleos',
    vespers: { page: 14,
      lic: [['saint:Zacharias', 4], ['saint:Elizabeth', 4]], licGlory: 'saint:Zacharias', licBothNow: 'dogmatikon:8',
      entrance: true, readings: ['Genesis 18:1-14', 'Judges 13:2-20', '1 Kings 1:9-20'],
      litiya: { stichera: [['temple', 1], ['saint', 3]], glory: 'doxasticon:6', bothNow: 'theotokion:6' },
      aposticha: { from: 'menaion', count: 3, glory: 'saint:Zacharias', bothNow: 'theotokion:2' },
      troparia: ['saint', 'GN:theotokion:2'],
      friday: { licBothNow: 'dogmatikon:week', troparia: ['saint', 'GN:theotokion:week'] } },
    hours: { page: 16, troparia: each(['saint']), kontakion: pairs('saint:Zacharias', 'saint:Elizabeth') },
    liturgy: { page: 16,
      beatitudes: [['menaion', 0, 4], ['menaion', 4, 8]],
      entrance: {
        lord: ['temple_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:temple_kontakion'],
        theotokos: ['temple_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:temple_kontakion'],
        saint: ['temple_troparion', 'saint_troparion', 'temple_kontakion', 'G:saint_kontakion', 'N:steadfast_protectress'] },
      prokeimenon: ['saint'], alleluia: ['saint'], communion: ['saint'],
      epistle: ['day', 'saint'], gospel: ['day', 'saint'],
      saturday: { epistle: ['saint', 'day'], gospel: ['saint', 'day'] } },
  },

  // 25 November, Apodosis of the Entry; Hieromartyrs Clement of Rome and Peter of Alexandria.
  // (Vol. III also prints a Sunday order with St. Clement of Ochrid, pp. 52-55; the
  // St. Sergius Menaion holds no such service, so it is not entered.)
  'ods3-1125-sun-clement-rome': {
    service: '11-25.c0', day: 'sunday', pages: [50, 52], rank: 'doxology',
    vespers: { page: 50,
      lic: [['resurrection', 4], ['feast', 3], ['saint', 3]], licGlory: 'feast', licBothNow: 'dogmatikon:week',
      entrance: true, readings: [],
      // Three stichera of the feast from the Aposticha of Vespers, without their verses;
      // Glory, Both now, the doxasticon of the feast from the Praises of Matins.
      litiya: { stichera: [['feast', 3]], glory: null, bothNow: 'feast', compose: { closer: 'matins.praises_closer' } },
      aposticha: { from: 'octoechos', count: 4, glory: null, bothNow: 'feast' },
      troparia: ['sunday', 'G:saint', 'N:feast'] },
    hours: { page: 52, troparia: each(['sunday', 'feast']), kontakion: pairs('feast', 'sunday') },
    liturgy: { page: 52,
      // 2 from Ode IX of Canon I and 2 from Ode IX of Canon II: the page prints four of each.
      beatitudes: [['resurrection', 6], ['menaion', 0, 2], ['menaion', 4, 6]],
      entrance: ['sunday_troparion', 'feast_troparion', 'saint_troparion', 'sunday_kontakion', 'G:saint_kontakion', 'N:feast_kontakion'],
      prokeimenon: ['day', 'feast'], alleluia: ['day', 'feast'], communion: ['day', 'feast'],
      epistle: ['day', 'feast'], gospel: ['day', 'feast'] },
  },
  'ods3-1125-wkd': {
    service: '11-25.c0', day: 'weekday', pages: [56, 58], rank: 'doxology',
    vespers: { page: 56,
      lic: [['feast', 3], ['saint', 3]], licGlory: null, licBothNow: 'feast',
      entrance: false, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['saint', 'GN:feast'],
      friday: { licGlory: 'feast', licBothNow: 'dogmatikon:week' } },
    hours: { page: 58, troparia: each(['feast', 'saint']), kontakion: each('feast') },
    liturgy: { page: 58,
      beatitudes: [['menaion', 0, 4], ['menaion', 4, 8]],
      entrance: ['feast_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:feast_kontakion'],
      prokeimenon: ['feast', 'saint'], alleluia: ['feast', 'saint'], communion: ['feast', 'saint'],
      epistle: ['day', 'feast', 'saint'], gospel: ['day', 'feast', 'saint'] },
  },
  // 9 December, the Conception of the Most Holy Theotokos by Saint Anna (12-09.pdf).
  // (The St. Sergius Menaion's second service of the date, the icon "Unexpected Joy",
  // 12-09A.pdf, has no order in vol. III.)
  'ods3-1209-sun': {
    service: '12-09.c0', day: 'sunday', pages: [59, 61], rank: 'doxology',
    vespers: { page: 59,
      lic: [['resurrection', 6], ['feast', 4]], licGlory: 'feast', licBothNow: 'dogmatikon:week',
      entrance: true, readings: [],
      // The first two stichera of the feast from the Aposticha of Vespers, without their
      // verses; Glory, Both now, the third.
      litiya: { stichera: [['temple', 1], ['feast', 2]], glory: null, bothNow: 'feast', compose: { count: 2, closer: 'vespers.aposticha[4]' } },
      aposticha: { from: 'octoechos', count: 4, glory: null, bothNow: 'feast' },
      troparia: ['sunday', 'GN:feast'] },
    hours: { page: 61, troparia: each(['sunday', 'feast']), kontakion: pairs('feast', 'sunday') },
    liturgy: { page: 61,
      // The book heads this with a total of ten and then names 4 of the resurrection and
      // 4 from Ode III of Canon I, which make eight. PROVISIONAL (Q-0016): six of the
      // resurrection, which meets the book's own total and is the general rule (ch. 1 §1C).
      beatitudes: [['resurrection', 6], ['menaion', 0, 4]],
      entrance: {
        lord: ['sunday_troparion', 'feast_troparion', 'G:sunday_kontakion', 'N:feast_kontakion'],
        theotokos: ['sunday_troparion', 'feast_troparion', 'G:sunday_kontakion', 'N:feast_kontakion'],
        saint: ['sunday_troparion', 'feast_troparion', 'temple_troparion', 'sunday_kontakion', 'G:temple_kontakion', 'N:feast_kontakion'] },
      prokeimenon: ['day', 'feast'], alleluia: ['day', 'feast'], communion: ['day', 'feast'],
      epistle: ['day', 'feast'], gospel: ['day', 'feast'] },
  },
  'ods3-1209-wkd': {
    service: '12-09.c0', day: 'weekday', pages: [61, 63], rank: 'doxology',
    vespers: { page: 61,
      lic: [['feast', 6]], licGlory: null, licBothNow: 'feast',
      entrance: false, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['feast'],
      friday: { licGlory: 'feast', licBothNow: 'dogmatikon:week' } },
    hours: { page: 63, troparia: each(['feast']), kontakion: each('feast') },
    liturgy: { page: 63,
      beatitudes: [['menaion', 0, 4], ['menaion', 4, 8]],
      entrance: {
        lord: ['temple_troparion', 'feast_troparion', 'G:temple_kontakion', 'N:feast_kontakion'],
        theotokos: ['feast_troparion', 'GN:feast_kontakion'],
        saint: ['feast_troparion', 'temple_troparion', 'G:temple_kontakion', 'N:feast_kontakion'] },
      prokeimenon: ['feast'], alleluia: ['feast'], communion: ['feast'],
      epistle: ['day', 'feast'], gospel: ['day', 'feast'],
      saturday: { epistle: ['feast', 'day'], gospel: ['feast', 'day'] } },
  },
  // 24 December, the Eve of the Nativity with the Venerable-martyr Eugenia (12-24.pdf). The book
  // prints no rank. Monday to Friday the Royal Hours are served and the Liturgy of St. Basil is
  // joined to the Great Vespers of the feast: the order has Vespers alone, and names what stands
  // in the place of the Hours, the Typica and the Liturgy.
  'ods3-1224-mon-fri': {
    service: '12-24.c0', day: 'weekday', pages: [83, 85], rank: null,
    vespers: { page: 83,
      lic: [['feast', 3], ['saint', 3]], licGlory: null, licBothNow: 'feast',
      entrance: false, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['feast'] },
    notServed: { hours: 'royal_hours', typica: 'royal_hours', liturgy: 'vesperal_liturgy' },
  },
  // 26 December, the Synaxis of the Theotokos (12-26.pdf), Tuesday through Saturday: "a
  // doxology-rank service". The service is the feast's; the kontakion at every Hour and after
  // the Entrance is the Synaxis's ('saint:Synaxis of the Theotokos', as the page tags it).
  // NOT ENTERED: `ods3-1226-mon` (pp. 98-101), which adds the Saints of the Sunday after the
  // Nativity (file 12-26A, stored as 12-26.c1) when the Nativity falls on a Sunday; until then a
  // Monday follows this order.
  // The Great Prokeimenon at Vespers has no word in this vocabulary; the page prints it.
  'ods3-1226-tue-sat': {
    service: '12-26.c0', day: 'weekday', pages: [101, 104], rank: 'doxology',
    vespers: { page: 102,
      lic: [['feast', 6]], licGlory: null, licBothNow: 'feast',
      entrance: true, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['feast'] },
    hours: { page: 103, troparia: each(['feast']), kontakion: each('saint:Synaxis of the Theotokos') },
    liturgy: { page: 103,
      beatitudes: [['menaion', 0, 8]],
      entrance: ['feast_troparion', 'GN:saint_kontakion'],
      prokeimenon: ['saint'], alleluia: ['saint'], communion: ['feast'],
      epistle: ['day', 'saint'], gospel: ['day', 'saint'] },
  },
  // 1 January, the Circumcision of the Lord and St. Basil the Great (01-01.pdf, a feast day
  // carrying a saint), on a weekday (pp. 114-117). No rank is stated. The Liturgy is St.
  // Basil's. NOT ENTERED: what the book adds on a Monday or Tuesday (the prokeimenon, Epistle,
  // Alleluia and Gospel of the Sunday before Theophany) and on a Saturday (the Epistle and
  // Gospel of the Saturday before Theophany); and `ods3-0101-sun`.
  'ods3-0101-wkd': {
    service: '01-01.c0', day: 'weekday', pages: [114, 117], rank: null,
    vespers: { page: 114,
      lic: [['feast', 4], ['saint', 4]], licGlory: 'saint', licBothNow: 'feast',
      entrance: true, readings: ['Genesis 17:1-7, 9-12, 14', 'Proverbs 8:22-30', 'Proverbs 10:31-32, 11:1-12'],
      litiya: { stichera: [['temple', 1], ['saint', 3]], glory: 'doxasticon:6', bothNow: 'feast' },
      aposticha: { from: 'menaion', count: 3, glory: 'saint', bothNow: 'feast' },
      troparia: ['saint', 'GN:feast'] },
    hours: { page: 115, troparia: each(['feast', 'saint']), kontakion: pairs('feast', 'saint') },
    liturgy: { page: 115,
      beatitudes: [['menaion', 0, 8]],
      entrance: ['feast_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:feast_kontakion'],
      prokeimenon: ['feast', 'saint'], alleluia: ['feast', 'saint'], communion: ['feast', 'saint'],
      epistle: ['feast', 'saint'], gospel: ['feast', 'saint'] },
  },
  // The Sunday of the Holy Forefathers (12-11B.pdf, a MOVABLE Sunday stored as 12-11.c2; Q-0019),
  // falling on 11 to 17 December. No rank is stated. The saints of the fixed date are
  // transferred to Little Compline. NOT ENTERED: `ods3-1211x1217-sun-combined` (pp. 66-69, the
  // Sunday combined with a polyeleos-rank commemoration) and `ods3-1217-sun` (pp. 69-, with the
  // Prophet Daniel and the Three Youths): they join two printed services, which the tool does
  // not yet do. Until then the Sunday stands alone and the saint of the date is a choice.
  'ods3-1211x1217-sun': {
    service: '12-11.c2', day: 'sunday', dates: ['12-11', '12-17'], pages: [64, 66], rank: null,
    vespers: { page: 64,
      lic: [['resurrection', 6], ['saint', 4]], licGlory: 'saint', licBothNow: 'dogmatikon:week',
      entrance: true, readings: [],
      litiya: { stichera: [['temple', 1]], glory: 'doxasticon:1', bothNow: 'theotokion:1' },
      aposticha: { from: 'octoechos', count: 4, glory: 'saint', bothNow: 'theotokion:3' },
      troparia: ['sunday', 'GN:saint'] },
    hours: { page: 66, troparia: each(['sunday', 'saint']), kontakion: each('saint') },
    liturgy: { page: 66,
      beatitudes: [['resurrection', 6], ['menaion', 0, 4]],
      entrance: ['sunday_troparion', 'saint_troparion', 'GN:saint_kontakion'],
      prokeimenon: ['saint'], alleluia: ['saint'], communion: ['day', 'saint'],
      epistle: ['saint'], gospel: ['saint'] },
  },
  // The Sunday before the Nativity, the Holy Fathers (12-18B.pdf, a MOVABLE Sunday stored as
  // 12-18.c2, which its own page divides by date; Q-0019). No rank is stated. Three orders:
  //   18 or 19 December, outside the forefeast (pp. 72-74);
  //   20 to 23 December, in the forefeast (pp. 74-77), which takes from "the service of the
  //     day on which the Sunday falls" the kontakion of the forefeast, three stichera for the
  //     Litiya and the troparia of Ode VI of the canon of the forefeast (`feastOdesOfDay`);
  //   24 December, the Eve (`ods3-1224-sun`): NOT ENTERED.
  // NOT ENTERED either: `ods3-1220x1223-sun-combined` (with a polyeleos-rank commemoration).
  'ods3-1218x1219-sun': {
    service: '12-18.c2', day: 'sunday', dates: ['12-18', '12-19'], pages: [72, 74], rank: null,
    vespers: { page: 72,
      lic: [['resurrection', 6], ['saint', 4]], licGlory: 'saint', licBothNow: 'dogmatikon:week',
      entrance: true, readings: ['Genesis 14:14-20', 'Deuteronomy 1:8-11, 15-17', 'Deuteronomy 10:14-21'],
      litiya: { stichera: [['temple', 1], ['saint', 1]], glory: 'doxasticon:3', bothNow: 'theotokion:3' },
      aposticha: { from: 'octoechos', count: 4, glory: 'saint', bothNow: 'theotokion:2' },
      troparia: ['sunday', 'G:saint', 'N:theotokion:2'] },
    hours: { page: 74, troparia: each(['sunday', 'saint']), kontakion: each('saint') },
    liturgy: { page: 74,
      beatitudes: [['resurrection', 6], ['menaion', 0, 4]],
      entrance: ['sunday_troparion', 'saint_troparion', 'GN:saint_kontakion'],
      prokeimenon: ['saint'], alleluia: ['saint'], communion: ['day', 'saint'],
      epistle: ['saint'], gospel: ['saint'] },
  },
  'ods3-1220x1223-sun': {
    service: '12-18.c2', day: 'sunday', dates: ['12-20', '12-23'], pages: [74, 77], rank: null,
    vespers: { page: 74,
      lic: [['resurrection', 4], ['feast', 3], ['saint', 3]], licGlory: 'saint', licBothNow: 'feast',
      entrance: true, readings: ['Genesis 14:14-20', 'Deuteronomy 1:8-11, 15-17', 'Deuteronomy 10:14-21'],
      litiya: { stichera: [['feast', 3], ['saint', 1]], glory: 'doxasticon:3', bothNow: 'feast' },
      aposticha: { from: 'octoechos', count: 4, glory: 'saint', bothNow: 'feast' },
      troparia: ['sunday', 'G:saint', 'N:feast'] },
    hours: { page: 76, troparia: pairs(['sunday', 'feast'], ['sunday', 'saint']), kontakion: pairs('feast', 'saint') },
    liturgy: { page: 77,
      beatitudes: [['resurrection', 4], ['menaion', 0, 4], ['feast_canons', 4]],
      feastOdesOfDay: [[6, 4]],
      entrance: ['sunday_troparion', 'saint_troparion', 'feast_troparion', 'G:saint_kontakion', 'N:feast_kontakion'],
      prokeimenon: ['saint'], alleluia: ['saint'], communion: ['day', 'saint'],
      epistle: ['saint'], gospel: ['saint'] },
  },
  // The Sunday after the Nativity (12-26A.pdf, a MOVABLE Sunday stored as 12-26.c1; Q-0019),
  // falling on 26 to 30 December. No rank is stated ("not stated by the editor"). The saints
  // of the fixed date are transferred to Little Compline. At the Beatitudes the four of the
  // feast are from "the appointed ode of both canons of the Nativity", which the book lists
  // by date (`feastOdes`: [ode, how many from EACH canon]); they are read from the feast's
  // own page (12-25). NOT ENTERED: `ods3-1231-sun` (pp. 108-110), the Sunday that is the
  // Apodosis; `ods3-1226-mon`, which joins these Saints to the Synaxis on a Monday.
  'ods3-1226x1230-sun': {
    service: '12-26.c1', day: 'sunday', dates: ['12-26', '12-30'], pages: [104, 107], rank: null,
    vespers: { page: 104,
      lic: [['resurrection', 3], ['feast', 4], ['saint', 3]], licGlory: 'saint', licBothNow: 'dogmatikon:week',
      entrance: true, readings: [],
      litiya: { stichera: [['feast', 4]], glory: null, bothNow: 'feast' },
      aposticha: { from: 'octoechos', count: 4, glory: 'saint', bothNow: 'feast' },
      troparia: ['sunday', 'G:saint', 'N:feast'] },
    hours: { page: 107, troparia: pairs(['sunday', 'feast'], ['sunday', 'saint']), kontakion: pairs('feast', 'saint') },
    liturgy: { page: 107,
      beatitudes: [['resurrection', 4], ['feast_canons', 4], ['menaion', 0, 4]],
      feastOdes: { '12-26': [[3, 1], [6, 1]], '12-27': [[1, 2]], '12-28': [[4, 1], [5, 1]], '12-29': [[7, 2]], '12-30': [[8, 2]] },
      entrance: ['sunday_troparion', 'feast_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:feast_kontakion'],
      prokeimenon: ['day', 'saint'], alleluia: ['day', 'saint'], communion: ['day', 'saint'],
      epistle: ['saint', 'day'], gospel: ['saint', 'day'] },
  },
  // 25 December, the Nativity of Christ (12-25.pdf), any day. ONLY its Vespers is marked here: the
  // Vespers of the feast (eight lessons with their troparia, Epistle, Gospel, no Aposticha;
  // joined to the Liturgy of St. Basil on a weekday) is not assembled, and the tool says so. The
  // Hours and the Liturgy of the feast are given by the general rule from the service's own
  // hymns, antiphons and entry verse; their parts are NOT entered as an order yet (owed).
  'ods3-1225-any': {
    service: '12-25.c0', day: 'any', pages: [95, 98], rank: null,
    notServed: { vespers: 'festal_vespers' },
  },
  // 7 January, the Synaxis of the Forerunner (01-07.pdf), Monday to Saturday (pp. 140-142): "a
  // doxology-rank service". The Beatitudes are entered as the page prints them (two of Ode III
  // of Canon I, each twice, and four of the forerunner); the book takes two from each canon of
  // the feast. NOT ENTERED: the prokeimenon and Alleluia OF THE FEAST, which the book appoints
  // before the forerunner's and this page does not print.
  'ods3-0107-wkd': {
    service: '01-07.c0', day: 'weekday', pages: [140, 142], rank: 'doxology',
    vespers: { page: 140,
      lic: [['feast', 3], ['saint', 3]], licGlory: 'saint', licBothNow: 'feast',
      entrance: true, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: 'saint', bothNow: 'feast' },
      troparia: ['saint', 'GN:feast'] },
    hours: { page: 141, troparia: each(['feast', 'saint']), kontakion: pairs('feast', 'saint') },
    liturgy: { page: 142,
      beatitudes: [['menaion', 0, 8]],
      entrance: ['feast_troparion', 'saint_troparion', 'G:saint_kontakion', 'N:feast_kontakion'],
      prokeimenon: ['saint'], alleluia: ['saint'], communion: ['feast', 'saint'],
      epistle: ['day', 'saint'], gospel: ['day', 'saint'] },
  },
  // 7 January on a Sunday (pp. 137-140). Entered: the Hours. NOT ENTERED: Vespers, whose four
  // stichera of the feast and whose Litiya are those of the eve of 6 January (another page:
  // 01-06), and the Liturgy, whose prokeimenon, Epistle, Alleluia and Gospel are those of the
  // Sunday after Theophany. Until then they come out by the general rule.
  'ods3-0107-sun': {
    service: '01-07.c0', day: 'sunday', pages: [137, 140], rank: 'doxology',
    hours: { page: 139, troparia: pairs(['sunday', 'feast'], ['sunday', 'saint']), kontakion: pairs('feast', 'saint') },
  },
  // 6 January, Theophany (01-06.pdf), any day. As at the Nativity, ONLY its Vespers is marked:
  // the Vespers of the feast (thirteen lessons with their troparia, Epistle, Gospel, the Great
  // Blessing of Waters; joined to the Liturgy of St. Basil on a weekday) is not assembled, and
  // the tool says so. The Hours and the Liturgy are given by the general rule (owed as an order).
  'ods3-0106-any': {
    service: '01-06.c0', day: 'any', pages: [133, 136], rank: null,
    notServed: { vespers: 'festal_vespers' },
  },
  // Saturday: the ordinary Hours and a morning Liturgy of St. John Chrysostom. The Liturgy is
  // NOT entered: its Beatitudes are drawn from Odes III and VI of the canon of the forefeast,
  // which the page does not print as Beatitudes, and the tool does not yet draw them (owed;
  // project_notes.md, v0.60.10). `ods3-1224-sun` is not entered either: it is the service of the
  // Sunday before the Nativity (12-18B), which is not built yet (Q-0019).
  'ods3-1224-sat': {
    service: '12-24.c0', day: 'saturday', pages: [85, 87], rank: null,
    vespers: { page: 85,
      lic: [['feast', 3], ['saint', 3]], licGlory: null, licBothNow: 'feast',
      entrance: false, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['feast'] },
    hours: { page: 87, troparia: each(['feast']), kontakion: each('feast') },
  },
  // 5 January, the Eve of Theophany with the Martyrs Theopemptus and Theonas and the Venerable
  // Syncletica (01-05.pdf). The book prints no rank. Monday to Friday the Royal Hours are served
  // and the Liturgy of St. Basil is joined to the Great Vespers of the feast: the order has
  // Vespers alone, and names what stands in the place of the Hours, the Typica and the Liturgy.
  'ods3-0105-mon-fri': {
    service: '01-05.c0', day: 'weekday', pages: [121, 122], rank: null,
    vespers: { page: 121,
      lic: [['saint', 3], ['saint', 3]], licGlory: null, licBothNow: 'feast',
      entrance: false, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['feast'] },
    notServed: { hours: 'royal_hours', typica: 'royal_hours', liturgy: 'vesperal_liturgy' },
  },
  // Saturday: the Royal Hours are moved to Friday and the Hours are read as usual, with the two
  // kontakia of the forefeast by turns ('feast:ode3', 'feast:ode6': the kontakion the page prints
  // after that ode). NOT ENTERED: the Liturgy (pp. 124-125), whose Beatitudes are drawn from
  // Odes III and VI of the canon of the forefeast and whose readings are those of the Saturday
  // before Theophany; owed with `ods3-1224-sat`'s.
  'ods3-0105-sat': {
    service: '01-05.c0', day: 'saturday', pages: [122, 125], rank: null,
    vespers: { page: 122,
      lic: [['saint', 3], ['saint', 3]], licGlory: null, licBothNow: 'feast',
      entrance: false, readings: [],
      aposticha: { from: 'menaion', count: 3, glory: null, bothNow: 'feast' },
      troparia: ['feast'] },
    hours: { page: 124, troparia: each(['feast']), kontakion: pairs('feast:ode3', 'feast:ode6') },
  },
  // Sunday: the canon and stichera of the Venerable Syncletica are transferred (the second saint
  // set aside: encoding_rule_v2.md 1.10, which gives this Vespers by rule: four of the
  // resurrection, three of the forefeast from the Vespers Aposticha, three of the martyrs; the
  // Litiya from the Matins Aposticha). Entered: the Hours. NOT ENTERED: the Liturgy (pp. 119-121).
  'ods3-0105-sun': {
    service: '01-05.c0', day: 'sunday', pages: [118, 121], rank: null,
    hours: { page: 119, troparia: each(['sunday', 'feast']), kontakion: byHour('feast:ode3', 'sunday', 'feast:ode6', 'sunday') },
  },
};

// The order for one Menaion V2 service on one day, or null. `dow`: 0 = Sunday.
// `dateKey` ('MM-DD'): the day served, for an order the book gives for a span of dates
// (`dates: [from, to]`, a movable Sunday). Without it such an order is returned as found.
export function ods3OrderFor(servicePath, dow, dateKey = null) {
  const inDates = (o) => !o.dates || !dateKey || (dateKey >= o.dates[0] && dateKey <= o.dates[1]);
  const find = (day) => { for (const [id, o] of Object.entries(ODS3_ORDERS)) if (o.service === servicePath && o.day === day && inDates(o)) return { id, ...o }; return null; };
  if (dow === 0) return find('sunday') ?? find('any');
  return (dow === 6 ? find('saturday') : null) ?? find('weekday') ?? find('any');
}

// "ODS vol. III, p. 58 (ods3-1125-wkd)": how an order is cited wherever it is applied.
export const ods3Cite = (order, part) => `ODS 3rd ed. vol. III, p. ${order[part]?.page ?? order.pages[0]} (${order.id})`;
