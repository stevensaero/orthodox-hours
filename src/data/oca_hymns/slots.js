// HAND-KEPT. BACKEND ONLY since 15 Nov 2026 (ruled by Bill): the running tool no longer reads
// this file. It records what the OCA appointed on a date IN 2026, so the tests can compare the
// tool's own render of that day with the OCA text (by_date.js). What the reader sees under
// "Prefer OCA texts" comes from the match register alone, hymn by hymn.
//
// Which OCA hymn fills which place on a Menaion date.
// `doc` is a captured document (docs/<doc>.js); `head` is the heading the hymn is
// printed under in it, copied exactly. Only dates Menaion V2 holds are mapped; the
// other captured documents wait in docs/ until their dates are encoded.
// tools/validate_oca_hymns.mjs fails if a head is missing or resolves to two texts.
//
// Slots: troparion, kontakion = the day's own commemoration (the oca_primary service).
//        troparion_alt, kontakion_alt = printed as an alternative ("or this Troparion").
//        troparion_2, kontakion_2 = a further commemoration of the day.
//        feast_troparion, feast_kontakion = the feast, on its afterfeast and leavetaking days.
//
// `replaces` (ruled 14 Nov 2026): an OCA hymn stands in for ITS OWN counterpart in
// the Menaion and for nothing else. Where the Menaion prints two kontakia for the
// saint, the kontakion slot must say which one the OCA text is: 'ode3' or 'ode6'
// (the same hymn in another translation), or 'all' when it is neither, in which
// case the OCA's one kontakion is read at every Hour. Give [head, replaces].
const at = (doc, slots) => Object.fromEntries(Object.entries(slots).map(([k, v]) =>
  [k, Array.isArray(v) ? { doc, head: v[0], replaces: v[1] } : { doc, head: v }]));

export const OCA_SLOTS = {
  // Thursday 7 January 2027: the Synaxis of the Forerunner in the afterfeast of Theophany (01-07.c0).
  '01-07': at('2027-0107-texts-tt', {
    troparion: 'Tone 2 Troparion (Forerunner)', kontakion: 'Tone 6 Kontakion (Forerunner)',
    feast_troparion: 'Tone 1 Troparion (Feast)', feast_kontakion: 'Tone 4 Kontakion (Feast)',
  }),
  // 6 January 2027, Theophany: the OCA has four texts (the Great Blessing of Waters, Great
  // Compline, Matins, the Liturgy). The slots are read from the Liturgy text.
  '01-06': at('2027-0106-texts-divlit-tt', { troparion: 'Tone 1 Troparion', kontakion: 'Tone 4 Kontakion' }),
  // Tuesday 5 January 2027, the Eve of Theophany (01-05.c0): the OCA's Vespers text, sung on the
  // evening of 4 January. Its Royal Hours and Vesperal Liturgy texts wait on 01-05A and 01-06.
  '01-05': at('2027-0105-texts-vespers-tt', { feast_troparion: 'Tone 4 Troparion of the Forefeast' }),
  // Monday 4 January 2027: the Synaxis of the Seventy in the forefeast of Theophany (01-04.c0).
  '01-04': at('2027-0104-texts-tt', {
    troparion: 'Tone 3 Troparion (Apostles)', kontakion: 'Tone 2 Kontakion (Apostles)',
    feast_troparion: 'Tone 4 Troparion (Forefeast)', feast_kontakion: 'Tone 4 Kontakion (Forefeast)',
  }),
  // Sunday 3 January 2027, the Sunday before Theophany: the Prophet Malachi in the forefeast
  // (01-03.c0). The OCA text has a kontakion of the prophet and no hymn of the Martyr Gordius.
  '01-03': at('2027-0103-texts-tt', {
    kontakion: 'Tone 4 Kontakion (Prophet Malachi)',
    feast_troparion: 'Tone 4 Troparion (Forefeast)', feast_kontakion: 'Tone 4 Kontakion (Forefeast)',
  }),
  // Saturday 2 January 2027: St. Seraphim of Sarov in the forefeast of Theophany (01-02.c0).
  '01-02': at('2027-0102-texts-tt', {
    troparion: 'Tone 4 Troparion (St. Seraphim)', kontakion: 'Tone 2 Kontakion (St. Seraphim)',
    feast_troparion: 'Tone 4 Troparion (Forefeast)', feast_kontakion: 'Tone 4 Kontakion (Forefeast)' }),
  // Friday 1 January 2027: the Circumcision of the Lord and St. Basil the Great (01-01, a feast
  // day carrying a saint): the day's own slots are St. Basil's, the feast's the Circumcision's.
  '01-01': at('2027-0101-texts-tt', {
    troparion: 'Tone 1 Troparion (St. Basil)', kontakion: 'Tone 4 Kontakion (St. Basil)',
    feast_troparion: 'Tone 1 Troparion (Circumcision)', feast_kontakion: 'Tone 3 Kontakion (Feast)' }),
  '09-06': at('2026-0906-texts-tt', {
    troparion: 'Tone 4 Troparion (Archangel Michael)', kontakion: 'Tone 2 Kontakion (Archangel Michael)' }),
  '09-08': at('2026-0908-texts-tt', { troparion: 'Tone 4 Troparion', kontakion: 'Tone 4 Kontakion' }),
  '09-27': at('2026-0927-texts-tt--', {
    // "Like stars you have shone upon the world" is neither of the Menaion's two (Tone 4 after
    // Ode III, "The Church, making every effort"; Tone 4 after Ode VI, "Having endured").
    troparion: 'Tone 3 Troparion (St. Callistratus)', kontakion: ['Tone 4 Kontakion (St. Callistratus)', 'all'] }),
  '10-04': at('2026-1004-texts-tt', {
    // "Hierarch of Athens, we praise thee ... awesome and ineffable things" is the Menaion's
    // Tone 8 kontakion after Ode III ("Taught by thee things strange and ineffable").
    troparion: 'Tone 1 Troparion (St. Hierotheus)', kontakion: ['Tone 8 Kontakion (St. Hierotheus)', 'ode3'] }),
  '11-14': at('2026-1114-texts-tt', { troparion: 'Tone 3 Troparion', kontakion: 'Tone 8 Kontakion' }),
  '11-15': at('2026-1115-texts-tt-', {
    troparion: 'Tone 5 Troparion (Martyrs)', kontakion: 'Tone 2 Kontakion (Martyrs)' }),
  '11-16': at('2026-1116-texts-tt', {
    troparion: 'Tone 3 Troparion', troparion_alt: 'Tone 3 (or this Troparion)', kontakion: 'Tone 4 Kontakion' }),
  '11-21': at('2026-1121-texts-tt', { troparion: 'Tone 4 Troparion', kontakion: 'Tone 4 Kontakion' }),
  '11-22': at('2026-1122-texts-tt', {
    troparion: 'Tone 3 Troparion (Apostles)', kontakion: 'Tone 2 Kontakion (Apostles)',
    feast_troparion: 'Tone 4 Troparion (Feast)', feast_kontakion: 'Tone 4 Kontakion (Feast)' }),
  // The OCA prints St. Clement's troparion first and, under a starred note, the
  // troparion and kontakion "when both Hieromartyr Clement and Hieromartyr Peter
  // are celebrated together". No kontakion of St. Clement alone is printed.
  '11-25': at('2026-1125-texts-tt', {
    troparion: 'Tone 4* Troparion (St. Clement)',
    troparion_alt: 'Tone 4 Troparion (Sts. Clement and Peter)', kontakion_alt: 'Tone 4 Kontakion (Sts. Clement and Peter)',
    feast_troparion: 'Tone 4 Troparion (Feast)', feast_kontakion: 'Tone 4 Kontakion (Feast)' }),
  '11-29': at('2026-1129-texts-tt', {
    troparion: 'Tone 4 Troparion (Martyrs)', kontakion: 'Tone 4 Kontakion (Martyrs)' }),
  '11-30': at('2026-1130-texts-tt', { troparion: 'Tone 4 Troparion', kontakion: 'Tone 2 Kontakion' }),
  // One Menaion service for two saints. The OCA text also prints a troparion and a
  // kontakion of the Hieromartyr Alexander Hotovitzky, whom the St. Sergius Menaion
  // does not have on this date: nothing of ours for them to stand beside.
  '12-04': at('2026-1204-texts-tt', {
    troparion: 'Tone 8 Troparion (St. Barbara)', kontakion: 'Tone 4 Kontakion (St. Barbara)',
    troparion_2: 'Tone 8 Troparion (St. John)', kontakion_2: 'Tone 4 Kontakion (St. John)' }),
  '12-05': at('2026-1205-texts-tt', { troparion: 'Tone 8 Troparion', kontakion: 'Tone 8 Kontakion' }),
  '12-06': at('2026-1206-texts-tt', {
    troparion: 'Tone 4 Troparion (St. Nicholas)', kontakion: 'Tone 3 Kontakion (St. Nicholas)' }),
  '12-07': at('2026-1207-texts-tt', { troparion: 'Tone 4 Troparion (St. Ambrose)', kontakion: 'Tone 3 Kontakion (St. Ambrose)' }),
  // The OCA text is of the Conception alone; it has nothing of the icon "Unexpected Joy"
  // (12-09.c1), the Menaion's second service of the date.
  '12-09': at('2026-1209-texts-tt', { troparion: 'Tone 4 Troparion', kontakion: 'Tone 4 Kontakion' }),
  // Sunday 13 December 2026: the Sunday of the Forefathers with St. Herman. The day's own
  // slots are the Forefathers' (12-11B, a movable Sunday stored as 12-11.c2 and first on this
  // day; Q-0019); St. Herman's are the further commemoration (12-13.c0). The OCA's troparion of
  // St. Herman is Tone 7 and its kontakion Tone 3; the St. Sergius Menaion's are Tone 4 and
  // Tone 8: different hymns (Q-0021).
  '12-13': at('2026-1213-texts-tt', {
    troparion: 'Tone 2 Troparion (Forefathers)', kontakion: 'Tone 6 Kontakion (Forefathers)',
    troparion_2: 'Tone 7 Troparion (St. Herman)', kontakion_2: 'Tone 3 Kontakion (St. Herman)' }),
  // Monday 21 December 2026: the forefeast with the Virgin-martyr Juliana (12-21.c0); nothing
  // of St. Peter of Kiev (12-21.c1). The OCA's kontakion of St. Juliana is Tone 1; the
  // Menaion's is Tone 3: different hymns. The troparion of the forefeast is printed twice in
  // the document with one letter's difference ("it" / "It"), so its heading names two texts
  // and has no slot; the kontakion of the forefeast is the Tone 2 one of Matins and Compline.
  '12-21': at('2026-1221-texts-tt', {
    troparion: 'Tone 4 Troparion (St. Juliana)', kontakion: 'Tone 1 Kontakion (St. Juliana)',
    feast_kontakion: 'Tone 2 Kontakion (Forefeast)' }),
  // 22 and 23 December 2026: the forefeast with the day's saint, as the Menaion (c0). No slot
  // for the troparion of the forefeast (its heading names two texts, as on 12-21).
  '12-22': at('2026-1222-texts-tt', {
    troparion: 'Tone 4 Troparion (St. Anastasia)', kontakion: 'Tone 2 Kontakion (St. Anastasia)',
    feast_kontakion: 'Tone 3 Kontakion (Forefeast)' }),
  // The OCA prints the general troparion of martyrs (starred) and a troparion of the Ten
  // Martyrs of Crete in Tone 3 beside it; its kontakion of the martyrs is Tone 3, the
  // Menaion's Tone 4: different hymns. Nothing of St. Nahum (12-23.c1).
  '12-23': at('2026-1223-texts-tt', {
    troparion: 'Tone 4 Troparion* (Ten Martyrs)', troparion_alt: 'Tone 3 Troparion (Ten Martyrs of Crete)',
    kontakion: 'Tone 3 Kontakion (Ten Martyrs)', feast_kontakion: 'Tone 3 Kontakion (Forefeast)' }),
  // 25 December 2026: the OCA has three texts (Great Compline, Matins, the Liturgy). The slots
  // are read from the Liturgy text; the feast's own troparion and kontakion.
  '12-25': at('2026-1225-texts-divlit-tt', { troparion: 'Tone 4 Troparion', kontakion: 'Tone 3 Kontakion' }),
  // Saturday 26 December 2026: the Synaxis. The troparion is the feast's, the kontakion the Synaxis's.
  '12-26': at('2026-1226-texts-tt', {
    feast_troparion: 'Tone 4 Troparion (Feast)', kontakion: 'Tone 6 Kontakion (Synaxis of the Theotokos)' }),
  // Sunday 20 December 2026: the Sunday before the Nativity, the Holy Fathers, in the forefeast
  // (file 12-18B, a movable Sunday stored as 12-18.c2 and served on this day; Q-0019). The
  // troparion of the forefeast is printed more than once in the document with a difference
  // between the printings, so its heading names two texts and is not slotted (as on 12-21).
  '12-20': at('2026-1220-texts-tt', {
    troparion: 'Tone 2 Troparion (Holy Fathers)', kontakion: 'Tone 1 Kontakion (Fathers)',
    feast_kontakion: 'Tone 3 Kontakion (Forefeast)' }),
  // Sunday 27 December 2026: the Sunday after the Nativity, the Righteous Ones (file 12-26A, a
  // movable Sunday stored as 12-26.c1 and served on this day; Q-0019).
  '12-27': at('2026-1227-texts-tt', {
    troparion: 'Tone 2 Troparion (Righteous Ones)', kontakion: 'Tone 3 Kontakion (Righteous Ones)',
    feast_troparion: 'Tone 4 Troparion (Feast)', feast_kontakion: 'Tone 3 Kontakion (Feast)' }),
};

// A date the Menaion holds, with an OCA service text, that has nothing to place: the
// date and WHY. tools/validate_oca_hymns.mjs fails on an encoded date with an OCA text
// that is in neither list (encoding_rule_v2.md 3.7).
export const OCA_NO_SLOTS = {
  // Thursday 24 December 2026: the OCA's two texts are the Royal Hours and the Vesperal
  // Liturgy of the feast. File 12-24 prints Vespers (of the evening before), Compline and
  // Matins; nothing of them is in those texts. The tool has no Royal Hours (ruled 24 Dec 2026).
  '12-24': 'The OCA texts of 2026 are the Royal Hours and the Vesperal Liturgy of the Nativity; file 12-24 holds Vespers, Compline and Matins only.',
};
