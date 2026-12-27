// src/data/open_questions.js — THE OPEN-QUESTION REGISTER, for every book.
//
// Established 14 Nov 2026 (Bill). One register for the whole tool: a question
// may come from the daily Menaion, the General Menaion, the Octoechos, the
// Pentecostarion, the Lenten Triodion (not yet built), or any other liturgical
// source. Each row names its SOURCE work and its SUBJECT, and the Open
// Questions page (/questions) groups by either.
//
// Capture never waits on a question: what the page prints is stored verbatim,
// and a field that needs liturgical JUDGMENT takes its best-supported value and
// a row here. The register is how the books can be encoded by a layman and
// reviewed by people who know more.
//
// THE LADDER, in order, before a row is written:
//   1. fekula  — the chapter text, and ODS vol. III for the date where it has one
//   2. oca     — oca.org (second in the project's source authority)
//   3. web     — any other source, NAMED. A web answer is evidence, never a
//                ruling: it does not acquire Fekula's authority by being found.
//   4. the row — what the page prints, what each rung said, the value stored
//                meanwhile, and what changes in an assembled service if the
//                answer goes the other way.
//
// status: 'open'              nothing above settles it
//         'provisional_web'   Fekula and OCA are silent; a named web source
//                             supports the stored value
//         'answered'          settled; `resolution` says by what. Rows are
//                             never deleted.
//
// ROW FIELDS
//   id        Q-NNNN, one sequence across all books
//   source    key of SOURCES     subject   key of SUBJECTS
//   title     a few words; it becomes the e-mail subject line
//   path      where the stored value lives, in the source book's own path
//             grammar. The Menaion gate resolves Menaion paths; a row for a
//             book with no gate yet carries `locus` (plain words) instead.
//   responses [{ date, role, summary, source }] — answers received. The
//             respondent is recorded by ROLE ("OCA priest"), never by name or
//             address, unless they have agreed to be named.
//
// The gate (validate_menaion_v2.mjs) checks every row: vocabulary, a unique id,
// a path or locus, and each rung saying what was actually done there, including
// a plain "not searched, because ...". An empty rung is a hard-fail; an honest
// gap is not.

// Where answers are sent (Bill, 14 Nov 2026): a mailbox kept for this purpose and
// checked at the start of encoding sessions. Set here and nowhere else. If it is
// ever emptied, the page shows the questions and offers no e-mail button.
export const CONTACT_EMAIL = 'stevensaero.mail@gmail.com';

// The works a question can come from. Add a line to add a work; `href` builds
// the link from a row to the place in that work's viewer, where there is one.
export const SOURCES = {
  menaion:         { label: 'Menaion (daily services)',
                     href: q => { const m = /^(\d{2}-\d{2})\./.exec(q.path ?? ''); return m ? `/orthodox-hours/menaion-v2?comm=${m[1]}#${encodeURIComponent(q.path)}` : null; } },
  general_menaion: { label: 'General Menaion',
                     href: q => q.path ? `/orthodox-hours/menaion-v2#${encodeURIComponent(q.path)}` : null },
  octoechos:       { label: 'Octoechos',
                     href: q => q.path ? `/orthodox-hours/octoechos-v2#${encodeURIComponent(q.path)}` : '/orthodox-hours/octoechos-v2' },
  pentecostarion:  { label: 'Pentecostarion', href: () => '/orthodox-hours/pentecostarion' },
  triodion:        { label: 'Lenten Triodion', href: () => null },
  horologion:      { label: 'Horologion (the Hours)', href: () => null },
  psalter:         { label: 'Psalter', href: () => '/orthodox-hours/psalter' },
  liturgy:         { label: 'Divine Liturgy', href: () => null },
  oca_hymns:       { label: 'OCA service texts', href: () => null },
  typikon:         { label: 'Order of services (Fekula, Typikon)', href: () => null },
  other:           { label: 'Other sources', href: () => null },
};

export const SUBJECTS = {
  rank:            'Rank of a service',
  combination:     'Two commemorations on one day',
  hymn_selection:  'Which hymn is taken',
  rubric:          'A rubric or heading',
  printed_text:    'Printed text that may be an error',
  readings:        'Scripture readings',
  calendar:        'Calendar and dates',
  pointing:        'Chant pointing and tones',
  source_gap:      'A source we could not consult',
  other:           'Other',
};

// The e-mail link for one question. Plain mailto, no script.
//
// Two bodies. The FULL body restates the question as a quoted line, the way a
// reply shows the message it answers, so the writer has it in front of them
// (Bill, 14 Nov 2026). The SHORT body, for iPhone and iPad, quotes as much of
// the question as fits: iOS Mail silently drops a long pre-filled body and opens
// a blank message past about 100 encoded characters. The subject carries the
// number and title in both.
// The iPhone/iPad body: as much of the quoted question as fits in IOS_BODY_LIMIT
// ENCODED characters (a space costs three), cut at a word and closed with "...",
// then a blank line to type under. Whole question if it fits.
export const IOS_BODY_LIMIT = 100;
export function shortBody(q) {
  const head = `> ${q.id}: `, tail = '\n\n';
  const fits = t => encodeURIComponent(head + t + tail).length <= IOS_BODY_LIMIT;
  if (fits(q.question)) return head + q.question + tail;
  let kept = '';
  for (const w of q.question.split(' ')) {
    const next = kept ? `${kept} ${w}` : w;
    if (!fits(next + '...')) break;
    kept = next;
  }
  return head + kept.replace(/[\s,;:(]+$/, '') + '...' + tail;
}

export function mailtoFor(q, email = CONTACT_EMAIL, { short = false } = {}) {
  if (!email) return null;
  const subject = `Orthodox Hours ${q.id}: ${q.title}`;
  const body = short ? shortBody(q) : `> ${q.id}: ${q.question}\n\nMy answer, and my source:\n\n`;
  return `mailto:${email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
}

// General feedback, not tied to a question (Bill, 14 Nov 2026): "I found a bug"
// and "I have a suggestion". Each is a plain mailto with a fixed subject prefix,
// so the mailbox can be searched by kind, and a body short enough for iOS Mail.
// At session start these are read ALONGSIDE the question answers and run
// against the open questions: a general remark often settles a specific one.
export const FEEDBACK = {
  bug:        { label: 'I found a bug',       subject: 'Orthodox Hours bug report',
                body: 'What I saw, and the date and service I was viewing:\n\n' },
  suggestion: { label: 'I have a suggestion', subject: 'Orthodox Hours suggestion',
                body: 'My suggestion, and any source for it:\n\n' },
};
// Sending decisions from the OCA match review page. The decisions themselves are
// far too long for a pre-filled body (iOS Mail silently truncates one past about
// 100 characters), so the body only says to paste them.
export function matchDecisionsMailto(email = CONTACT_EMAIL) {
  if (!email) return null;
  return `mailto:${email}?subject=${encodeURIComponent('OCA match decisions')}&body=${encodeURIComponent('Paste the copied decisions below this line.')}`;
}
export function feedbackMailto(kind, email = CONTACT_EMAIL) {
  const f = FEEDBACK[kind];
  if (!email || !f) return null;
  return `mailto:${email}?subject=${encodeURIComponent(f.subject)}&body=${encodeURIComponent(f.body)}`;
}

export const QUESTION_STATUS = ['open', 'provisional_web', 'answered'];

export default [
  {
    id: 'Q-0001', source: 'menaion', subject: 'rank',
    title: 'Apostle Philip: Polyeleos or Vigil?',
    path: '11-14.c0.rank', status: 'provisional_web', opened: '2026-11-14',
    question: 'Apostle Philip (14 November): is the service Polyeleos rank or Vigil rank?',
    printed: 'No Little Vespers. 8 stichera at Lord I have cried; Entrance and three lessons; a Litiya with its own stichera; at the blessing of the Loaves the troparion "(Twice)" and "Virgin Theotokos, rejoice" "(Once)"; Matins with Polyeleos and magnification; Great Doxology.',
    consulted: {
      fekula: 'ODS vol. III has no 11-14 entry. Ch. 2: the printed outline matches the Vigil service (2F, pp. 50-52) point for point: "eight or ten stichera", the Litya, "Troparion from the Menaion, twice, and O Theotokos Virgin rejoice, once", the Blessing of the Loaves. The Polyeleos service (2E) has "six or eight" stichera. Fekula does not name this date.',
      oca: 'oca.org lists the Holy, All-Praised Apostle Philip first on 14 November. The troparia page gives no rank symbol. The OCA service text for 14 November 2026 (Department of Liturgical Music and Translations) gives Great Vespers with 8 stichera (two repeats each), the Dogmatikon, three readings from 1 Peter, and a Litya only "if the rector desires"; it marks nothing as a Vigil. The same form is given for the Apostle Matthew (16 Nov) and the Apostle Andrew (30 Nov). That is the shape of a Polyeleos service to which a Vigil may be added.',
      web: 'orthochristian.com calendar, 14 November (O.S.): "Совершается служба с полиелеем" (a service with Polyeleos) for the Apostle Philip. mci.archpitt.org Menaion, November 14, labels the day "Polyeleos".',
    },
    provisional: 'polyeleos, Fekula 2E: the encoding_rule_v2.md 1.1 waterfall (Vigil only where the Menaion prints a Little Vespers), supported by the two calendars above. The same holds for the Apostle Matthew (16 Nov) and the Apostle Andrew (30 Nov, changed from vigil to polyeleos on 14 Nov 2026).',
    impact: 'If Vigil: Vespers and Matins are joined, the Litiya and blessing of the Loaves are served, and the troparion is sung twice with "Virgin Theotokos, rejoice" once, as the page prints. If Polyeleos without Vigil: the troparion once with its theotokion, and the Litiya only by local custom. The Hours are unaffected.',
  },
  {
    id: 'Q-0002', source: 'menaion', subject: 'combination',
    title: 'Two separate services printed for one date',
    path: '11-14.c1.rank', status: 'open', opened: '2026-11-14',
    question: 'Where the Menaion prints a second, separate service for a date (14 Nov St. Gregory Palamas; 26 Nov St. Innocent of Irkutsk; 27 Nov the Kursk-Root Icon), which service does an OCA parish serve, what rank is the second service, and what becomes of the first saint?',
    printed: '14 Nov (11-14A, Palamas): AT GREAT VESPERS, 6 stichera, three lessons, blessing of the Loaves, "But if a vigil is not served", Polyeleos, Great Doxology; no Litiya. 26 Nov (11-26A, Innocent): the same with 8 stichera and a Litiya; the first file is Alypius the Stylite, a simple service. 27 Nov (11-27A, Kursk-Root Icon): Great Vespers, 8 stichera, Litiya, Polyeleos; no blessing of the Loaves rubric and no Great Doxology rubric; the first file is James the Persian, six stichera, with Palladius at Compline. Each second file is complete in itself and shares nothing with the first. 1 Dec (12-01A, Philaret the Merciful) and 2 Dec (12-02A, the venerable John, Heraclemon, Andrew and Theophilus of Egypt; the heading also gives 12 June), encoded 15 Nov 2026: here BOTH files are simple services of 3 stichera. The second file prints a Glory at Lord I have cried and a Glory at the aposticha, which the first (a prophet, with stichera of the Theotokos for Alleluia days) lacks. Neither file says whether the two are sung together. 10 Dec (12-10A, Joasaph of Belgorod), 11 Dec (12-11A, the Martyr Myrax) and 12 Dec (12-12C, Herman of Alaska), encoded 16 Nov 2026: Joasaph and Herman each print a Little Vespers, lessons, a Litiya, the blessing of the Loaves, a Polyeleos and a Great Doxology; Myrax is a simple service beside Daniel the Stylite.',
    consulted: {
      fekula: 'A "Double Service" (2B, 2G1) is ONE service shared by two saints, not this. ODS 3rd ed. vol. III has no entry for 14, 26 or 27 November. Where it does meet two services on a date it treats them as distinct services to choose between: 16 August has separate entries by rank, the vigil ones headed "using the second service in the Menaion", with the lesser saint "transferred to Little Compline" (a phrase it uses 26 times). It also notes that the Litia is generally omitted when a vigil is not served unless the rector directs it, so a printed Litiya does not settle Vigil against Polyeleos.',
      oca: 'oca.org lists St. Gregory Palamas third on 14 November, after the Apostle Philip and St. Philip of Irap, with his own troparion and kontakion (Tone 8). Not yet checked for 26 and 27 November. The OCA service texts for 2026 serve ONE service on each two-file date they cover and do not mention the other: 14 November is the Apostle Philip alone (no St. Gregory Palamas); 4 October is Hieromartyr Hierotheus alone (no Paul the Simple); 8 September is the Nativity of the Theotokos alone (no Kursk-Root Icon). No OCA text was available for 5 September, 26 or 27 November.',
      web: 'ponomar.net (Lambertsen Menaion, November): the 14 November service to the Apostle Philip is headed "(for this day we provide also the service in honor of St. Gregory Palamas)", i.e. supplied as an additional service, not combined with the Apostle\'s.',
    },
    provisional: 'Each second file is stored whole as its own commemoration (c1), uncombined. The service shown by default is the one marked oca_primary (the first file, except 5 September where ODS vol. III and V1 take the second); the other is offered as a choice (ruled 14 Nov 2026). Ranks by the 1.1 waterfall (Vigil only where a Little Vespers is printed) and provisional: Palamas, Innocent and the Kursk-Root Icon are all polyeleos (2E). 9 Dec (12-09A, the icon of the Mother of God "Unexpected Joy"), encoded 16 Nov 2026: the second file prints a Little Vespers, lessons, a Litiya, the blessing of the Loaves and a Polyeleos, and is stored vigil, Fekula 2F, by the waterfall; the first file is the Conception of the Theotokos, doxology rank, which ODS vol. III (ods3-1209) and the OCA text keep on this date with no mention of the icon. RULED BY BILL, 15 Nov 2026: 12-01A and 12-02A are separate services, as the other lettered files are; they are not combined with the first file. 10-12 Dec, encoded 16 Nov 2026: Joasaph (12-10A) and Herman (12-12C) are vigil (2F) by the Little Vespers each prints; Myrax (12-11A) is simple (2A). The first file stays oca_primary on all three days. Herman\'s DATE is a separate question, Q-0018. RULED 16 Nov 2026 (Q-0018): St. Herman is served on 13 December, first, where the OCA keeps him; a North American saint of the OCA is the first service of his day and the others are choices. 18 Dec, encoded 24 Dec 2026: St. Modestus of Jerusalem (12-18A) is doxology (2D) beside the simple service of the Martyr Sebastian (12-18), which stays first.',
    impact: 'Decides which troparion and kontakion the Hours and Liturgy read on these dates. Until answered the assembler reads the first file (c0) alone, and offers the second as a service a parish may choose.',
  },
  {
    id: 'Q-0003', source: 'menaion', subject: 'rubric',
    title: 'Palamas Matins: "On the Aposticha" before the Great Doxology',
    path: '11-14.c1.matins.aposticha_rubric', status: 'open', opened: '2026-11-14',
    question: '11-14A Matins prints "On the Aposticha, 4 Stichera of the holy hierarch" and then "Great Doxology". Are these the Praises stichera under a wrong heading?',
    printed: '"On the Aposticha, 4 Stichera of the holy hierarch, in Tone I:" with three stichera, the first "(Twice)" (so four sung), Glory in Tone IV, Both now Theotokion; the next line is "Great Doxology, Troparion, Litanies, and the Dismissal. First Hour". No "On the Praises" heading is printed. 11-14 (Philip), the same rank, prints "On the Praises, 4 Stichera".',
    consulted: {
      fekula: 'Ch. 2, the Polyeleos and Vigil outlines (2E, 2F, 2G2) as read this session: the exapostilarion is followed by "The Praises" and the Great Doxology; no Matins aposticha is listed for these ranks.',
      oca: 'Not addressed: oca.org gives the troparion and kontakion for the day only.',
      web: 'Not separately searched. The Q-0001 search returned nothing bearing on this heading.',
    },
    provisional: 'Stored under the name the page prints (matins.aposticha_rubric, aposticha, aposticha_glory, aposticha_closer), per the R-9 source-nearest ruling. Not renamed to praises.',
    impact: 'An assembler building this Matins must take these four stichera at the Praises. If the answer is yes, the adapter maps them there and a sic row records the heading; the stored text does not change.',
  },
  {
    id: 'Q-0004', source: 'menaion', subject: 'source_gap',
    title: '15 November, first day of the Nativity Fast: which Fekula outline governs',
    path: '11-15.c0.fekula_section', status: 'answered', opened: '2026-11-14',
    question: '15 November, first day of the Nativity Fast: which Fekula outline governs, and what does his own section for this date say?',
    printed: 'A "Be it known" rubric before Vespers: on Saturday, 6 stichera of the martyrs and God is the Lord; on Sunday, 7 from the Oktoechos and 3 of the martyrs with God is the Lord; Monday through Friday, Alleluia "because of the beginning of the holy fast", with three stichera of the Theotokos before the three of the martyrs.',
    consulted: {
      fekula: 'ODS 3rd ed. vol. III (which replaces chapter 5 of the 2nd edition) has NO entry for 15 November: it passes from 26 October to 25 November. The 2nd edition\'s own section (ch. 5, p. 214) was never delivered and is superseded. ODS 2nd ed. Appendix A-II, "The Lenten Service During the Lesser Fasts" (pp. 238-248), gives the Alleluia service for Monday through Friday of a lesser fast on a simple or double commemoration, and names "the eve of the first day of the Nativity Fast" in its own text.',
      oca: 'Not needed: the question was which of Fekula\'s outlines applies. (The OCA text for 15 November 2026, a Sunday, is on hand and is of the Sunday form.)',
      web: 'Not searched: the books in hand settle it.',
    },
    provisional: 'rank simple, Fekula 2A by the 1.1 waterfall (3 stichera, no Polyeleos, no Great Doxology). Every branch the page prints is captured.',
    impact: 'The stored texts do not change. The tool does not yet assemble the Alleluia service of the lesser fasts (Appendix A-II): on a 15 November that falls Monday through Friday, its Vespers does not put the three stichera of the Theotokos first. That is a missing feature, and it concerns every simple or double weekday of the lesser fasts, not this date alone.',
    resolution: 'Settled from the books, 15 Nov 2026. There is no date-specific order to wait for. The Menaion\'s own "Be it known" rubric gives the three cases, and each is one of Fekula\'s general outlines: on a Saturday, the simple weekday service with God is the Lord (ch. 2, 2A); on a Sunday, the Sunday service with a simple commemoration (ch. 1); Monday through Friday, the Lenten service of the lesser fasts (Appendix A-II), whose six stichera, three of the Theotokos and three of the commemoration, are exactly what the Menaion prints. One point where the two books differ is carried on as Q-0014.',
  },
  {
    id: 'Q-0005', source: 'menaion', subject: 'hymn_selection',
    title: 'Apostle Philip: which of two troparia',
    path: '11-14.c0.troparion', status: 'open', opened: '2026-11-14',
    question: 'Apostle Philip: which troparion do the Hours and Liturgy read, the first printed or the "Or this Troparion"?',
    printed: 'Two troparia in Tone III at Vespers and again at Liturgy: first "O holy apostle Philip, entreat the Merciful God" (the general troparion of an apostle), then "Or this Troparion, in the same tone: The whole world is splendidly adorned; Ethiopia doth dance". Matins at God is the Lord prints only the first.',
    consulted: {
      fekula: 'Ch. 2 says only "the troparion from the Menaion"; it does not choose between two printed troparia.',
      oca: 'oca.org gives ONE troparion for the Apostle Philip, Tone 3: "The universe is well adorned and Ethiopia exults", which is the St. Sergius "Or this Troparion". BUT the OCA service text for 14 November 2026 prints the OTHER one, at Great Vespers and at Liturgy: "Holy Apostle Philip, entreat the merciful God", the first-printed (general) troparion, and does not print the "Ethiopia" text at all. The two OCA sources disagree with each other.',
      web: 'saintandrewgoc.org (Greek Orthodox parish page for 14 November) gives "O Holy Apostle Philip, intercede to our Merciful God", the first-printed text.',
    },
    provisional: 'The canonical `troparion` field holds the first-printed text (three print sites); the second is stored at both of its print sites as troparion_alternate.',
    impact: 'An OCA parish following oca.org sings the "Ethiopia" troparion. If OCA governs here, the adapter should hand the Hours the alternate; both texts are already stored, so only the selection changes.',
  },
  {
    id: 'Q-0006', source: 'menaion', subject: 'rank',
    title: 'Great Martyr Catherine: Praises stichera and Aposticha both printed',
    path: '11-24.c0.matins.praises_rubric', status: 'open', opened: '2026-11-14',
    question: '24 November Matins prints 4 stichera on the Praises (with Glory and Both now) and then stichera on the Aposticha. What rank is the service of the Great Martyr Catherine, and which set is sung?',
    printed: 'At Vespers, 3 stichera of Catherine and 3 of Mercurius; no entrance, no lessons. At Matins no Polyeleos and no "Great Doxology" rubric. After the exapostilaria: "On the Praises, 4 Stichera, in Tone IV" (three printed, the first "(Twice)"), Glory by Babylas the Monk, Both now by Sergius of the Holy City; then "On the Aposticha, these Stichera of the feast, in Tone II" with verses and Glory, Both now.',
    consulted: {
      fekula: 'Ch. 2, 2G1 covers simple through doxology services in an afterfeast and does not rank individual dates. Ch. 4 (2A1/4A2, the Pentecostarion weekday outlines) describes the same printed shape: stichera at the Praises, the Doxology READ, then the Aposticha. ODS vol. III has no 11-24 entry.',
      oca: 'Not addressed: oca.org gives lives, troparia and kontakia for the day, no rank.',
      web: 'saintjonah.org rubrics for 24 November falling on a Sunday (ROCOR) appoint a Polyeleos and take 4 stichera of the martyr at the Praises before the Great Doxology, with Mercurius moved to Compline. The Metropolitan Cantor Institute menaion page for 11-24 (Byzantine Catholic) heads the day "Six stichera".',
    },
    provisional: 'Stored Simple, Fekula 2G1, and stored exactly as printed: Praises stichera, then Aposticha. Nothing depends on the rank yet.',
    impact: 'The 9th Hour reads the troparion of the feast and of the saint either way. Rank decides the kontakion at the Hours (2G1: feast only unless Doxology; then the saint at 3rd and 9th) and whether Matins ends with the Great Doxology.',
  },
  {
    id: 'Q-0007', source: 'oca_hymns', subject: 'pointing',
    title: 'OCA service texts: the "^" mark, and passages underlined whole',
    locus: 'OCA service texts, 23 August to 9 December 2026 (src/data/oca_hymns/docs); first seen 4 October, troparion of St. Hierotheus', status: 'open', opened: '2026-11-14',
    question: 'In the OCA service texts, what does the "^" printed before a stressed syllable tell the singer, and what does it mean when a whole passage is underlined instead of single syllables?',
    printed: 'The "^": 23 times in 45 documents (23 Aug to 9 Dec 2026), always inside a troparion, a kontakion or a dismissal theotokion. 21 are in Tone 1; 2 are the Tone 3 troparion of the Apostles of 22 Nov, printed twice ("entreat the ^[mer]ciful God//"). In 19 it stands directly before an underlined syllable, and that syllable is the only underline in its line ("Hierarch of ^[Ath]ens,"; "and poured forth streams of godly ^[doc]trine.//"; "having imitated the Forefathers, O ^[Ven]erable One:"). In the other 4, the Tone 1 troparia of Hieromartyr John of Chicago (31 Oct), the hymn is underlined end to end and the mark stands before a whole word ("the Martyr\'s ^crown!//"; "for Christ and ^neighbor,"). Other Tone 1 and Tone 3 troparia carry no such mark (the Tone 1 resurrectional troparion; the Tone 3 troparia of 27 Sep and 16 Nov). Whole-passage underline: most hymns of 1 Oct, 31 Oct and 14 Nov and several of 16 Nov, including the Litya; on 14 Nov every hymn of the Apostle Philip is underlined whole and none carries syllable pointing. A single line underlined inside an otherwise pointed hymn occurs in ten documents.',
    consulted: {
      fekula: 'Not addressed: the Order of Divine Services does not treat musical pointing.',
      oca: 'The documents carry no legend for either mark. Not yet searched on oca.org (Department of Liturgical Music and Translations).',
      web: 'Not yet searched.',
    },
    provisional: 'Both are captured exactly: "^" is stored in the text as printed and stripped wherever the text is shown or sung; a passage underlined end to end is flagged `underlined` and given no syllable brackets, so it is treated as unpointed (ruled 14 Nov 2026).',
    impact: 'If "^" marks a different melodic treatment of that accent, the Tone Trainer should read it instead of ignoring it. If whole-passage underline means "optional" or "not yet pointed", the tool should say so beside those hymns.',
  },
  {
    id: 'Q-0008', source: 'menaion', subject: 'other',
    title: 'Dismissal on 6 September: how is the miracle of the Archangel Michael named?',
    path: '09-06.c0.name', status: 'open', opened: '2026-11-14',
    question: 'On 6 September the day keeps the miracle of the Archangel Michael at Colossae (Chonae), with the Martyr Eudoxius and those with him. How does the priest name the day at the dismissal: the Archangel himself, the miracle, or both, and are the martyrs named with him?',
    printed: 'The Menaion title: "Commemoration of the miracle performed by the Archangel Michael at Colossae, which is also known as Chonae. Commemoration of the Martyr Eudoxius and those with him." The OCA text for 6 September 2026 is titled "Commemoration of the Miracle of the Archangel Michael at Colossae" and does not name the martyrs. Neither prints a dismissal.',
    consulted: {
      fekula: 'Not addressed. The Order of Divine Services says the priest "gives the dismissal" and, for the Presanctified, that he commemorates the saint of the day; it gives no wording for a day that keeps an event.',
      oca: 'The OCA service text for the day prints no dismissal. Not yet searched on oca.org.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool says "and of the holy Archangel Michael and the holy Martyr Eudoxius and those with him, whose memory we celebrate". The name is hand-entered, so it is changed in one place.',
    impact: 'The wording of the dismissal at the Hours, Vespers, Typica and Liturgy on 6 September, and the name shown on the bulletin. The same question will come up for other days that keep an event (a translation of relics, a dedication, an icon).',
  },
  {
    id: 'Q-0009', source: 'menaion', subject: 'combination',
    title: 'Dismissal on 29 November: which saints are named?',
    path: '11-29.c0.name', status: 'open', opened: '2026-11-14',
    question: 'On 29 November the Menaion commemorates the Martyr Paramon and the Venerable Acacius; the OCA titles the day "Martyr Paramon and 370 Martyrs in Bithynia" and does not name Acacius. Whom does the priest name at the dismissal in an OCA parish?',
    printed: 'The Menaion title: "Commemoration of the holy Martyr Paramon, commemoration of the venerable Acacius, who is mentioned in The Ladder." The OCA text for 29 November 2026 (a Sunday): "Martyr Paramon and 370 Martyrs in Bithynia"; its troparion and kontakion are of the martyrs, in the plural. The Menaion page prints no troparion or kontakion of its own.',
    consulted: {
      fekula: 'Not addressed: no wording is given for the saint of the day at the dismissal. ODS vol. III has no entry for 29 November.',
      oca: 'The OCA service text names Paramon and the 370 martyrs and prints hymns for them; it prints no dismissal. Not yet searched on oca.org for the day\'s full list of saints.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool follows the Menaion\'s two: "and of the holy Martyr Paramon and our venerable father Acacius, whose memory we celebrate". The Menaion page prints no troparion or kontakion, so the General Menaion\'s for a martyr are read (since 15 Nov 2026 the tool takes nothing from the OCA text by its date; the OCA\'s hymns of the martyrs in the plural are not shown).',
    impact: 'The dismissal and the bulletin name on 29 November. More widely: when the OCA\'s title for a day differs from the Menaion\'s, which one the dismissal follows. The names are hand-entered per service, so the answer is applied date by date.',
  },
  {
    id: 'Q-0010', source: 'menaion', subject: 'readings',
    title: 'Apostles Philip and Matthew: Vespers lessons from 1 John or 1 Peter?',
    path: '11-14.c0.vespers.readings', status: 'open', opened: '2026-11-15',
    question: 'At Great Vespers for the Apostle Philip (14 November) and the Apostle Matthew (16 November), are the three lessons taken from 1 John, as the Menaion prints, or from 1 Peter, as the OCA service texts appoint?',
    printed: 'The Menaion, on both days: "Entrance. Prokeimenon of the Day. Three Lessons:" and three headed "A reading from the General Epistle of John": 1 John 3:21-4:6, 4:11-16, 4:20-5:5. The OCA service texts for 14 and 16 November 2026 appoint, on both days: 1 Peter 1:1-2:6, 2:21-3:9, 4:1-11.',
    consulted: {
      fekula: 'Ch. 1 (1F2) and ch. 4 (4A3) say only that after the entrance there are three readings "from the Menaion" / "appointed in the Menaion"; neither names the lessons for an apostle. ODS vol. III: its order for this date is not among the four captured so far, so it was not consulted.',
      oca: 'The OCA service texts for both days appoint the three lessons from 1 Peter. Not yet searched on oca.org for a statement of the rule.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool reads the Menaion\'s three lessons from 1 John on both days. (Until 15 November 2026 it showed the OCA\'s 1 Peter lessons when "Prefer OCA texts" was on; that was a by-date override and was removed.)',
    impact: 'Which three lessons Vespers shows on 14 and 16 November, and very likely on every apostle\'s day with lessons: if the OCA\'s practice governs, it wants a rule for apostles, not a correction to two days.',
  },
  {
    id: 'Q-0011', source: 'menaion', subject: 'hymn_selection',
    title: 'Two kontakia printed for one saint: which does the Liturgy take?',
    path: '10-04.c0.liturgy.kontakia', status: 'open', opened: '2026-11-15',
    question: 'When the Menaion prints two kontakia for one saint, one after Ode III and one after Ode VI, which is sung at the Liturgy? The case in hand is the Hieromartyr Hierotheus, 4 October.',
    printed: 'The Menaion for 4 October prints, at Matins and again under "At Liturgy", the kontakion after Ode III in Tone VIII ("Taught by thee things strange and ineffable") and the kontakion after Ode VI in Tone IV ("In that thou wast an unshakable pillar"). The OCA service text for 4 October 2026 prints one kontakion at the Liturgy, in Tone 8: "Hierarch of Athens, we praise thee for thou hast instructed us in awesome and ineffable things", which is the hymn after Ode III. The Menaion for 27 September (the Martyr Callistratus) prints two in the same way.',
    consulted: {
      fekula: 'ODS Appendix A-V has a note, "we use the kontakion sung after Ode VI of the canon in Matins", given there for an icon of the Theotokos. Nothing was found that states the rule for a saint with two kontakia. ODS vol. III: its order for this date is not among the four captured so far, so it was not consulted.',
      oca: 'The OCA service text for 4 October 2026 prints only the kontakion after Ode III at the Liturgy. Not yet searched on oca.org.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool takes the kontakion after Ode VI at the Liturgy, applying the Appendix A-V note by the same reasoning. At the Hours it reads the one after Ode III at the 1st and 6th and the one after Ode VI at the 3rd and 9th.',
    impact: 'The kontakion of the saint at the Liturgy on every day whose page prints two (4 October and 27 September so far). The stored texts do not change, only the choice.',
  },
  {
    id: 'Q-0012', source: 'menaion', subject: 'hymn_selection',
    title: 'Martyr Callistratus: the Menaion\'s general troparion or the OCA\'s own?',
    path: '09-27.c0.troparion', status: 'open', opened: '2026-11-15',
    question: 'On 27 September the Menaion gives the general troparion of martyrs for the Martyr Callistratus and his companions; the OCA gives a troparion and a kontakion of St. Callistratus that are not in the Menaion at all. Which does an OCA parish sing?',
    printed: 'The Menaion: "Troparion of the holy martyrs", Tone IV: "In their sufferings, Thy martyrs O Lord, received imperishable crowns from Thee, our God" (the general troparion), and two kontakia, after Ode III ("The Church, making every effort today") and after Ode VI ("Having endured multifarious wounds"). The OCA service text for 27 September 2026: "Tone 3 Troparion (St. Callistratus)", "In contest thou wast strengthened by the Holy Spirit, O Martyr Callistratus", and "Tone 4 Kontakion (St. Callistratus)", "Like stars you have shone upon the world".',
    consulted: {
      fekula: 'Ch. 2 says "the troparion from the Menaion"; it does not address a proper troparion found in another book. ODS vol. III: its order for this date is not among the four captured so far, so it was not consulted.',
      oca: 'The OCA service text for the day prints its own troparion and kontakion of the saint, different hymns from the Menaion\'s. Not yet searched on oca.org.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool reads the Menaion\'s hymns. The OCA\'s two are different hymns, not other translations of ours, so they have no match in our books and are not shown under "Prefer OCA texts". (Until 15 November 2026 they were shown by date.)',
    impact: 'The troparion and kontakion at the Hours, Vespers and Liturgy on 27 September. More widely: the project\'s rule that the OCA overrides with a saint-specific proper needs a way to say so that holds in any year, as a rule and not as a by-date substitution.',
  },
  {
    id: 'Q-0013', source: 'menaion', subject: 'hymn_selection',
    title: 'Hieromartyr Hierotheus: the Menaion\'s troparion or the OCA\'s?',
    path: '10-04.c0.troparion', status: 'open', opened: '2026-11-15',
    question: 'On 4 October the Menaion and the OCA give different troparia for the Hieromartyr Hierotheus. Which does an OCA parish sing?',
    printed: 'The Menaion, Tone IV: "Having learned goodness and been watchful in all things, arrayed, as befitteth a priest, in a good conscience ... O hieromartyr Hierotheus, entreat Christ God, that our souls be saved." The OCA service text for 4 October 2026, "Tone 1 Troparion (St. Hierotheus)": "We the faithful all praise Hierotheus, the disciple of Paul, Hierarch of Athens".',
    consulted: {
      fekula: 'Ch. 2 says "the troparion from the Menaion"; it does not address a different troparion in another book. ODS vol. III: its order for this date is not among the four captured so far, so it was not consulted.',
      oca: 'The OCA service text for the day prints the Tone 1 troparion, a different hymn from the Menaion\'s. Not yet searched on oca.org.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool reads the Menaion\'s Tone IV troparion. The OCA\'s is a different hymn and has no match in our books, so it is not shown under "Prefer OCA texts". (Until 15 November 2026 it was shown by date.)',
    impact: 'The troparion at the Hours, Vespers and Liturgy on 4 October; the same wider question as Q-0012.',
  },
  {
    id: 'Q-0014', source: 'menaion', subject: 'rubric',
    title: 'Vespers on the eve of the Nativity Fast: prokeimenon of the day, or Alleluia?',
    path: '11-15.c0.preface_rubric', status: 'open', opened: '2026-11-15',
    question: 'At Vespers on the evening of 14 November, which opens the first day of the Nativity Fast, when 15 November falls Monday through Friday: is the prokeimenon of the day sung, or Alleluia in its place?',
    printed: 'The Menaion\'s rubric for 15 November, for Monday through Friday: "Instead of the Prokeimenon, we chant Alleluia, in Tone VI."',
    consulted: {
      fekula: 'ODS 2nd ed. Appendix A-II (p. 239) separates two cases at this point of Vespers: on Sunday evening and "on the eve of the first day of the Nativity Fast", the prokeimenon of the day from the Horologion; on Monday through Thursday evenings, Alleluia. Its footnotes also omit the bows at the start of that Vespers and appoint Little Compline that evening. So Fekula treats the eve as not yet a fast-day service at this point; the Menaion\'s rubric does not make that exception. ODS vol. III has no entry for the date.',
      oca: 'Not yet searched. The OCA text for 15 November 2026 is of a Sunday and does not show the weekday form.',
      web: 'Not yet searched.',
    },
    provisional: 'Nothing depends on it yet: the tool does not assemble the Alleluia service of the lesser fasts. The Menaion\'s rubric is stored as printed.',
    impact: 'One element of Vespers on the evening of 14 November in years when the 15th is a weekday (2027 is the next: a Monday), once the Alleluia service is built.',
  },
  {
    id: 'Q-0015', source: 'menaion', subject: 'source_gap',
    title: 'Hieromartyr Alexander Hotovitzky (4 December): in the OCA text, not in the Menaion',
    path: '12-04.c0', status: 'open', opened: '2026-11-15',
    question: 'On 4 December the OCA service text adds a troparion and a kontakion of the Hieromartyr Alexander Hotovitzky after those of the Great-martyr Barbara and St. John of Damascus. The St. Sergius Menaion has no service or hymn of his on this date. Should the tool commemorate him, and from what text?',
    printed: 'The Menaion (12-04.pdf): one service for the Great-martyr Barbara and St. John of Damascus; at Liturgy two troparia and two kontakia. The OCA service text for 4 December 2026 prints, after its troparia and kontakia of St. Barbara and St. John, "Tone 6 Troparion (St. Alexander)" ("In a time of fiery temptations for the Church of Russia") and "Tone 2 Kontakion (St. Alexander)".',
    consulted: {
      fekula: 'ODS 3rd ed. vol. III has no entry for 4 December. ODS 2nd ed. ch. 2 orders the hymns of the saints the Menaion gives; it does not address a commemoration the Menaion lacks.',
      oca: 'The OCA service text for the day prints his troparion and kontakion as a third commemoration. The oca.org calendar and Lives pages were not searched.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool reads the Menaion: two troparia and two kontakia. The OCA\'s hymns of St. Alexander have no counterpart in our books, so they are not shown under "Prefer OCA texts" and the day\'s order differs from the OCA text by them (a known difference in the Liturgy comparison).',
    impact: 'One troparion and one kontakion at the Liturgy on 4 December. The same kind of gap will recur wherever the OCA calendar keeps a saint the St. Sergius Menaion does not have.',
  },
  {
    id: 'Q-0016', source: 'menaion', subject: 'source_gap',
    title: 'Sunday 9 December: how many Beatitude troparia of the resurrection',
    path: '12-09.c0.liturgy.beatitudes_rubric', status: 'open', opened: '2026-11-16',
    question: 'When the Conception of the Theotokos (9 December) falls on a Sunday, ODS vol. III heads the Beatitudes with a total of ten and then names four of the resurrection and four of the feast, which make eight. Are there six of the resurrection (ten in all) or four (eight in all)?',
    printed: 'ODS 3rd ed. vol. III, p. 61 (ods3-1209-sun): a total of ten is stated; the parts named are 4 of the resurrection from the Octoechos and 4 from Ode III of Canon I of the Conception. The Menaion (12-09.pdf, at Liturgy) appoints for the feast alone "8 Troparia: 4 from ODE III of the first canon, and 4 from ODE VI of the second canon".',
    consulted: {
      fekula: 'ODS 2nd ed. ch. 1 §1C (a doxology-rank service on Sunday) gives ten: six of the resurrection and four from the Menaion. That meets vol. III\'s stated total and not its named parts.',
      oca: '9 December 2026 is a Wednesday: the OCA text for that day cannot settle a Sunday.',
      web: 'Not yet searched.',
    },
    provisional: 'Six of the resurrection and four of the feast (ten), as the stated total and the general rule both give. Entered so in src/data/ods_v3/orders.js with this question named beside it.',
    impact: 'Two troparia at the Beatitudes on a Sunday 9 December (next in 2029).',
  },
  {
    id: 'Q-0017', source: 'menaion', subject: 'combination',
    title: 'Stichera of the Theotokos at "Lord, I have cried" in the Nativity Fast (7 December)',
    path: '12-07.c0.vespers.theotokos_stichera_rubric', status: 'open', opened: '2026-11-16',
    question: 'For Monday 7 December 2026 the OCA service text sings, at "Lord, I have cried", three stichera of St. Ambrose and then the three stichera "of the Theotokos" which the Menaion appoints "if Alleluia be chanted at Matins", with none from the Octoechos. Does the OCA keep such a weekday of the fast as an Alleluia day, and in which order are the two sets sung?',
    printed: 'The Menaion (12-07.pdf, and likewise 12-01, 12-02, 12-03, 12-08): "But if Alleluia be chanted at Matins instead of \'God is the Lord ...,\' we chant the following Stichera of the Theotokos before the foregoing, in the same melody", then three stichera. The OCA text for 7 December 2026: "Tone 1 (from the Menaion, for St. Ambrose)", then "Tone 1 (for the Theotokos)", six verses in all; its aposticha are the penitential stichera in the tone of the week; a troparion of St. Ambrose with a theotokion follows.',
    consulted: {
      fekula: 'ODS 2nd ed. ch. 2 §2A (a simple service): three stichera of the Octoechos and three of the Menaion. Appendix A-II gives the Alleluia service of the lesser fasts; it was not re-read for this point in this session. ODS vol. III has no entry for 7 December.',
      oca: 'The OCA text for 7 December 2026 is as described: the saint\'s three first, then the three of the Theotokos, where the Menaion says the Theotokos\' are sung before the saint\'s.',
      web: 'Not yet searched.',
    },
    provisional: 'The tool gives three of the Octoechos and three of the saint, by ch. 2. The stichera of the Theotokos are captured and shown in the Menaion viewer; Vespers does not place them. A known difference in the Vespers comparison.',
    impact: 'Three stichera at Vespers on each weekday of the Nativity Fast (and the other lesser fasts) that has a simple service: which three stand beside the saint\'s, and in what order. It bears on the Alleluia service still to be built.',
  },
  {
    id: 'Q-0018', source: 'menaion', subject: 'calendar',
    title: 'St. Herman of Alaska: the Menaion prints him on 12 December, the OCA keeps him on 13 December',
    path: '12-13.c0.title', status: 'answered', opened: '2026-11-16',
    question: 'The St. Sergius Menaion prints the service of the Venerable Herman of Alaska under 12 December (file 12-12C, headed "THE 12th DAY OF THE MONTH OF DECEMBER"), beside St. Spyridon. The OCA calendar keeps the Repose of St. Herman on 13 December. Should the tool serve this service on 13 December for OCA parishes, as a rule of the tool, and what then becomes of the Menaion\'s own saints of the 13th (Eustratius and those with him)?',
    printed: '12-12C.pdf, 17 pages: Little Vespers, Great Vespers with three lessons, a Litiya and the blessing of the Loaves, a Polyeleos with a Magnification, one canon, Great Doxology, Beatitudes and readings at Liturgy. Vigil rank by the Little Vespers. The page is headed 12 December.',
    consulted: {
      fekula: 'ODS vol. III index: no entry for St. Herman on 12 or 13 December. ODS 2nd ed.: not searched for this point.',
      oca: 'oca.org, Lives of all saints commemorated on December 13: "Repose of Venerable Herman of Alaska, Wonderworker of All America" (search result read 16 Nov 2026; the page itself could not be opened from this session). The OCA page for 12 December was not read.',
      web: 'Not searched beyond oca.org.',
    },
    provisional: 'None: ruled.',
    impact: 'On which day an OCA parish gets the vigil of St. Herman, one of the chief feasts of the OCA year; and the service of 13 December when it is encoded. It bears on the project rule that OCA practice becomes a rule of the tool, never a by-date substitution.',
    resolution: 'RULED BY BILL, 16 Nov 2026: "if OCA places Herman there that\'s our preference, favor the OCA North American saint making all other services secondary selections." St. Herman\'s service (file 12-12C, printed under 12 December) is built into 13 December as its first service and carries printed_under: 12-12; the Menaion\'s martyrs of the 13th (Eustratius and those with him, 12-13.pdf) are the secondary selection; 12 December holds St. Spyridon alone. The source for the day is the OCA calendar (oca.org, Lives of all saints commemorated on December 13). The same rule stands for any North American saint the OCA keeps: his service is the first of the OCA\'s day and the others are choices.',
  },
  {
    id: 'Q-0019', source: 'menaion', subject: 'calendar',
    title: 'A movable Sunday printed in the Menaion: the Sunday of the Holy Forefathers (file 12-11B)',
    path: '12-11', status: 'open', opened: '2026-11-16',
    question: 'File 12-11B is the service of "the Sunday of the Holy Forefathers which falleth between the 11th and 17th days of December": a MOVABLE Sunday, printed in the Menaion among the files of 11 December. Under what key is it captured (it belongs to no fixed date), and how does the tool find it: by the rule "the Sunday that falls from 11 to 17 December", as ODS vol. III keys its orders?',
    printed: '12-11B.pdf (546 extracted lines): the service of the Sunday of the Forefathers. NOT ENCODED. The Menaion V2 shape holds commemorations under a fixed MM-DD; a second movable Sunday (the Holy Fathers before the Nativity, 18 to 24 December) follows later in the month, and the Sundays before and after the Nativity and Theophany have the same form. File 12-18B is the next of the kind: "Sunday on or after the 18th of December, the Sunday before the Nativity of Christ, commemoration of the Old Testament Holy Fathers" (23 pages, with a Little Vespers); also held.',
    consulted: {
      fekula: 'ODS vol. III has orders for this Sunday, keyed by the span and not by a date: entries ods3-1211x1217-sun and ods3-1211x1217-sun-combined, pp. 64-69. Their content was not read in this session.',
      oca: 'Not consulted for this point.',
      web: 'Not searched.',
    },
    provisional: 'Nothing is written. The file is held out of the 10-12 December pass until the shape is ruled. Recommended: a movable entry keyed by its span, as vol. III keys it (for instance "12-11x12-17.sun"), kept in the December file, and resolved by a rule in the resolvers (the Sunday falling in the span), with the fixed saints of that day combined by the vol. III orders. IN 2026 THIS SUNDAY IS 13 DECEMBER: until the file is encoded the tool gives that Sunday as an ordinary Sunday with the vigil of St. Herman (first) or the service of the Martyr Eustratius, and nothing of the Forefathers. RULED BY BILL, 16 Nov 2026: YES to the span key and the rule in the resolvers. The capture and the rule are still to be built; the question stays open until they are. RULED BY BILL, 24 Dec 2026, all three as recommended: (1) a movable Sunday is stored under the date the book prints it (12-11B as a third service of 11 December, 12-18B of 18 December, 12-26A of 26 December) with a field giving its window and weekday, hidden on other days and first on its Sunday; (2) it carries NO rank and is driven by its ODS vol. III order, entered as structure only (encoding_rule_v2.md 1.1: do not infer a rank where vol. III leaves it blank); (3) on a Sunday shared with a saint the Sunday comes first and the saint is a choice, a stopgap until the combined order of vol. III is built. Order of work: the fixed dates of 19 to 31 December first, then the movable Sundays, then the combined order. BUILT FOR 12-26A in v0.62.0 (25 Dec 2026): `movable` on the entry, servicesOn in the adapter, the order ods3-1226x1230-sun with its dates (encoding_rule_v2.md 1.7). 12-11B built in v0.62.1 and 12-18B in v0.63.0 (one service the page divides by date: `when` and the dated view). STILL OWED, so the question stays open: the orders ods3-1224-sun, ods3-1231-sun and ods3-1226-mon; the combined orders (a movable Sunday joined to a polyeleos-rank saint).',
    impact: 'The Sunday of the Forefathers every year, and the same decision for the Sunday of the Holy Fathers and the Sundays about the Nativity and Theophany. It changes the SHAPE of a capture, so it goes to Bill before any data is written.',
  },
  {
    id: 'Q-0020', source: 'menaion', subject: 'rank',
    title: 'St. Spyridon (12 December): six-stichera rank, or Doxology rank as in Greek usage?',
    path: '12-12.c0.matins.usage_rubric', status: 'open', opened: '2026-11-16',
    question: 'The Menaion gives St. Spyridon a six-stichera service and notes that in Greek usage his service is of Doxology rank, printing stichera on the Praises for that usage. Which does an OCA parish keep?',
    printed: '12-12.pdf p8: "N.B. In Greek usage, the service to St. Spyridon is of Doxology rank, rather than of six-Stichera rank, as in the Slavonic Menaion", then four stichera on the Praises (three printed, the first Twice), a Glory and a Stavrotheotokion.',
    consulted: {
      fekula: 'ODS vol. III has no entry for 12 December. ODS 2nd ed. ch. 2 §2C (six-stichera) and §2D (Doxology) give the two orders; neither names St. Spyridon.',
      oca: 'No OCA service text for 12 December is in the project folder. The OCA calendar page was not read.',
      web: 'Not searched.',
    },
    provisional: 'Ranked six-stichera (2C), as the Slavonic Menaion has it. The Praises stichera of the Greek usage are captured and shown in the Menaion viewer; no service places them.',
    impact: 'Matins of 12 December (Great Doxology sung or read, stichera on the Praises or at the aposticha). Vespers, the Hours and the Liturgy are the same either way.',
  },
  {
    id: 'Q-0021', source: 'oca_hymns', subject: 'hymn_selection',
    title: 'St. Herman of Alaska: the OCA sings another service than the St. Sergius Menaion prints',
    path: '12-13.c0.troparion', status: 'open', opened: '2026-12-24',
    question: 'The OCA service text for 13 December 2026 gives St. Herman hymns that are not those of the St. Sergius Menaion (file 12-12C): the troparion is in Tone 7 and the kontakion in Tone 3 (the Menaion: Tone 4 and Tone 8), the stichera at Lord I have cried are in Tone 2 (the Menaion: Tones 3 and 6), and the Glory there is in Tone 5 (the Menaion: Tone 6). Since St. Herman is the OCA\'s own saint, should the tool give the OCA\'s service to him, and if so from what source, the OCA texts being held hymn by hymn and as the record of one year\'s combination?',
    printed: '12-12C.pdf: troparion Tone 4, kontakion Tone 8, eight stichera in Tones 3 and 6, Glory Tone 6. OCA 2026-1213-texts-tt: troparion Tone 7, kontakion Tone 3, three stichera in Tone 2, Glory Tone 5, Litiya stichera in Tones 1 and 5, aposticha Glory Tone 1. The three lessons agree (Wisdom 3:1-9, 5:15-6:3, 4:7-15).',
    consulted: {
      fekula: 'ODS vol. III has no entry for St. Herman. This is a question of which text, not of order.',
      oca: 'The OCA service text for Sunday 13 December 2026 (captured 24 Dec 2026). It is the record of that Sunday, combined with the Sunday of the Forefathers; it is not a complete service of St. Herman.',
      web: 'Not searched. A complete OCA service to St. Herman was not looked for.',
    },
    provisional: 'The tool gives the St. Sergius Menaion\'s service, the only complete one it holds. With Prefer OCA on, an OCA hymn is shown only where the match register pairs it with one of ours; none of St. Herman\'s pairs, the hymns being different. Each place is a known difference in the Vespers comparison.',
    impact: 'Every hymn of St. Herman on 13 December (and 9 August when it is encoded): troparion, kontakion, stichera. A parish following the OCA sings none of what the tool prints for him.',
  },
  {
    id: 'Q-0022', source: 'oca_hymns', subject: 'hymn_selection',
    title: 'Forefeast of the Nativity, 21 December: which kontakion of the forefeast is sung at the Liturgy',
    path: '12-21.c0.liturgy.kontakia[1]', status: 'open', opened: '2026-12-24',
    question: 'On 21 December the St. Sergius Menaion (the service of the Martyr Juliana) prints two kontakia of the forefeast: one in Tone 2 after Ode VI of the canon and at Compline, and at the Liturgy the Tone 3 kontakion "Today the Virgin cometh to the cave". The OCA service text for 21 December 2026 sings the Tone 2 kontakion at the Liturgy. Which does an OCA parish sing at the Liturgy and read at the Hours?',
    printed: '12-21A.pdf: p3 (Compline) and p10 (after Ode VI) "Kontakion of the forefeast, in Tone II"; p14 (At Liturgy) "Kontakion of the forefeast, in Tone III". OCA 2026-1221-texts-tt: "Tone 2 Kontakion (Forefeast)" after the kontakion of St. Juliana.',
    consulted: {
      fekula: 'ODS 2nd ed. ch. 2, section 2G1 (pp. 58-59): at the Liturgy "kontakion of the forefeast or feast" after that of the saint. It does not say which is meant when the Menaion prints one at Matins and another at the Liturgy. ODS vol. III has no fixed entry for 21 December.',
      oca: 'The OCA service text for Monday 21 December 2026 (captured 24 Dec 2026): the Tone 2 kontakion of the forefeast at the Liturgy. It is the record of that day in that year.',
      web: 'Not searched.',
    },
    provisional: 'The tool gives the Liturgy as 12-21A.pdf prints it: the Tone 3 kontakion. The difference from the OCA text is listed as known in tools/test_menaion_v2_liturgy.mjs.',
    impact: 'The kontakion of the forefeast at the Liturgy and at the Hours on 21 December; on 22 and 23 December the Menaion prints the one Tone 3 kontakion throughout and the OCA sings it, so the question is of 21 December alone.',
  },
  {
    id: 'Q-0023', source: 'menaion', subject: 'combination',
    title: 'The Eve of the Nativity (24 December): what the tool shows for the Hours and the Liturgy',
    path: '12-24.c0', status: 'answered', opened: '2026-12-25',
    question: 'ODS vol. III gives 24 December three different orders: Monday to Friday (the Royal Hours, then Great Vespers joined to the Liturgy of St. Basil), Saturday, and Sunday (the ordinary Hours and a morning Liturgy of St. John Chrysostom, with Great Vespers served separately). The tool has no Royal Hours, and its vol. III orders know only "Sunday" and "weekday". What should the tool show on a weekday Eve for the Hours, the Typica and the Liturgy, and may the orders be extended to carry a Saturday order of their own and an order with no Hours?',
    printed: '12-24.pdf prints Vespers, Compline and Matins and no Liturgy. 12-24A.pdf is the Royal Hours (left out by ruling, 24 Dec 2026). 12-25.pdf opens with the Vespers of the feast, its eight lessons, Epistle and Gospel.',
    consulted: {
      fekula: 'ODS vol. III ods3-1224-mon-fri (pp. 83-85), ods3-1224-sat (pp. 85-87), ods3-1224-sun (pp. 81-83, not read in full), ods3-1225-any (pp. 95-98). No rank is stated in any of them.',
      oca: 'The OCA texts for Thursday 24 December 2026 are the Royal Hours and the Vesperal Liturgy; not compared.',
      web: 'Not searched.',
    },
    provisional: 'None: ruled.',
    impact: 'The Hours, the Typica and the Liturgy of 24 December in every year; the three vol. III orders of the day; and how the Vespers of 12-25 is wired in, since on a weekday it is the Liturgy of the Eve.',
    resolution: 'RULED BY BILL, 25 Dec 2026 (he approved the three recommendations put to him): (1) on a weekday Eve the Hours and the Typica are not assembled; a notice says the Royal Hours are served and the tool does not hold them. (2) The Liturgy is not assembled either; a notice says the Liturgy of St. Basil is joined to the Great Vespers of the feast. (3) The vol. III orders may carry a Saturday order of their own and an order with no Hours. Built in v0.60.10: orders.js `notServed` and `day: saturday`; ods3-1224-mon-fri and ods3-1224-sat entered. STILL OWED, not open: the Liturgy of a Saturday Eve (its Beatitudes are drawn from the canon odes), ods3-1224-sun (waits on 12-18B, Q-0019), and the Vesperal Liturgy itself.',
  },
  {
    id: 'Q-0028', source: 'menaion', subject: 'printed_text',
    title: '7 January, the Vespers Aposticha of the feast: Tone VI in the Menaion, Tone 4 in the OCA text',
    path: '01-07.c0.vespers.aposticha', status: 'open', opened: '2026-12-27',
    question: '01-07.pdf heads the three stichera of the Vespers Aposticha "in Tone VI", to the special melody "Thou hast given a sign". The OCA text of 7 January 2027 prints the same three stichera, to the same special melody, under "Tone 4". Which tone is right for the tool to show?',
    printed: '01-07.pdf p2: "On the Aposticha, these Stichera, in Tone VI:" / "Spec. Mel.: “Thou hast given a sign ...”:". The same melody is named with Tone VI at the Vespers Aposticha of 3 and 5 January (01-03.pdf, 01-05.pdf).',
    consulted: {
      fekula: 'ODS vol. III ods3-0107-wkd (p. 140): "3 stichera of the feast with their psalm verses"; it names no tone.',
      oca: 'The OCA text for 7 January 2027: "Tone 4 (for the Feast) (Thou hast given a sign)", the same three stichera in its own translation. It is the record of that day in that year.',
      web: 'Not searched.',
    },
    provisional: 'The tool shows Tone 6, as the Menaion prints. One known difference in the Vespers comparison (01-07 aposticha stichera). Not settled by taking the OCA text.',
    impact: 'The tone shown, and the Tone Trainer pointing, for three stichera at Vespers on 7 January.',
  },
  {
    id: 'Q-0027', source: 'menaion', subject: 'combination',
    title: 'A double commemoration on a Sunday in a forefeast: the second saint, and where the stichera of the forefeast come from',
    path: '01-03.c0.vespers.lic', status: 'answered', opened: '2026-12-26',
    question: '3 January (01-03.pdf) is a double commemoration in the forefeast of Theophany: three stichera of the Prophet Malachi and three of the Martyr Gordius at Lord I have cried, and none of the forefeast there. When it falls on a Sunday (2027), should the tool (1) set the second saint aside, as the note at the head of ODS ch. 1 section 1F1 says, and (2) take the three stichera of the forefeast from the Vespers Aposticha, with the Litiya then taken from the Matins Aposticha, as the OCA text of 2027 does? ODS does not say where the three "of the feast" come from when the page prints none at Lord I have cried.',
    printed: '01-03.pdf p1: "6 Stichera: 3 of the holy prophet, in Tone VIII" and "3 Stichera of the holy martyr, in Tone VIII"; the forefeast has stichera at the Vespers Aposticha (Tone VI) and the Matins Aposticha (Tone II) only. The page prints a troparion of the martyr and none of the prophet, a kontakion of each.',
    consulted: {
      fekula: 'ODS 2nd ed. ch. 1, section 1F1 (p. 24): the hymns of the second saint of a double commemoration on a Sunday in a forefeast are "set aside" (its footnote: the Typicon is silent); a simple service sings four of the Octoechos, three of the feast and three of the first saint; the Litiya takes the stichera of the feast from the Vespers Aposticha, and at Glory, Both now a sticheron from the Matins Aposticha. ODS vol. III has no entry for 3 January.',
      oca: 'The OCA text for Sunday 3 January 2027: four of the Resurrection, three "for the Forefeast, from the Aposticha" (Tone 6) and three of the Prophet Malachi; at the Litiya four "for the Forefeast, from the Matins Aposticha" (Tone 2); troparia and kontakia of the Resurrection, the forefeast and the Prophet Malachi; no hymn of the Martyr Gordius anywhere. It is the record of that day in that year.',
      web: 'Not searched.',
    },
    provisional: 'None: ruled.',
    impact: 'Great Vespers and the Liturgy whenever a double commemoration falls on a Sunday in a forefeast or afterfeast: which stichera at Lord I have cried and at the Litiya, and whether the second saint is heard.',
    resolution: 'RULED BY BILL, 26 Dec 2026 ("Go" to the recommended rule): on a Sunday in a forefeast or afterfeast the second saint of a double commemoration is set aside (ODS 2nd ed. ch. 1 section 1F1, p. 24), in every year. Where the page prints no stichera of the feast at Lord I have cried, the three "of the feast" are those of the Vespers Aposticha, and the Litiya then takes the Matins Aposticha. Built in v0.64.3 as a rule, not a by-date substitution: adapter.js `sundayService` (the Sunday view of a service), read by the Vespers resolver and the entrance resolver. The first saint is the one whose stichera stand first at Lord I have cried. With the rule the tool agrees with the OCA text of Sunday 3 January 2027 at Vespers and at the Liturgy, and the four known differences are removed. On any other day the service is whole.',
  },
  {
    id: 'Q-0026', source: 'menaion', subject: 'hymn_selection',
    title: '2 January, St. Seraphim in the forefeast: the forefeast hymns at "Both now" differ between 01-02.pdf and the OCA text',
    path: '01-02.c0.great_vespers.lic_closer', status: 'open', opened: '2026-12-26',
    question: 'At Great Vespers of St. Seraphim of Sarov (01-02.pdf) the Menaion prints, at Both now: at Lord I have cried a doxasticon of the forefeast in Tone VIII; at the Litiya a Theotokion in Tone V; at the Aposticha a doxasticon of the forefeast in Tone I. The OCA text for Saturday 2 January 2027 gives a hymn of the forefeast at all three, in Tone 6, Tone 8 (by Anatolius) and Tone 3. Which does an OCA parish sing, and does the difference hold in every year or only when 2 January is the Saturday before Theophany?',
    printed: '01-02.pdf p4: "Both now ..., Doxasticon of the forefeast, in Tone VIII"; p6: "Both now ..., Theotokion, in Tone V"; p7: "Both now ..., Doxasticon of the forefeast, in Tone I". 01-02A.pdf prints the same two doxastica of the forefeast.',
    consulted: {
      fekula: 'ODS vol. III has no entry for 2 January. The general rule for a vigil in a forefeast (2G2) was not re-read for this point.',
      oca: 'The OCA text for 2 January 2027 heads its three hymns "for the Forefeast" in Tone 6, Tone 8 (by Anatolius) and Tone 3. It is the record of that day in that year, a Saturday before Theophany.',
      web: 'Not searched.',
    },
    provisional: 'Stored and rendered as the Menaion prints. Three known differences in the Vespers comparison (01-02 lic, litiya and aposticha Both now). Not settled by taking the OCA text.',
    impact: 'The hymn at Both now in three places of Great Vespers on the eve of 2 January.',
  },
  {
    id: 'Q-0025', source: 'menaion', subject: 'printed_text',
    title: 'The forefeast stichera at the Aposticha of 20 December: Tone III in 12-20.pdf, Tone II in 12-20A.pdf and the OCA',
    path: '12-20.c0.vespers.aposticha[0]', status: 'open', opened: '2026-12-25',
    question: 'File 12-20.pdf heads the three stichera of the forefeast at the Vespers Aposticha "the composition of Cyprian, in Tone III". File 12-20A.pdf prints the same three stichera, in another translation, "in Tone II" to the melody "O house of Ephratha", and 12-18B.pdf prints them for the 24th in Tone II to that melody. The OCA text of the Litiya for Sunday 20 December 2026 sings them in Tone 2. Is "Tone III" in 12-20.pdf a misprint for Tone II?',
    printed: '12-20.pdf p2: "On the Aposticha, these Stichera, the composition of Cyprian, in Tone III". 12-20A.pdf: the same stichera under Tone II. 12-18B.pdf p4: "these Stichera, in Tone II: Spec. Mel.: O House of Ephratha".',
    consulted: {
      fekula: 'ODS vol. III ods3-1220x1223-sun, p. 75: three stichera of the forefeast at the Litiya "from the Aposticha of Vespers of the day on which the Sunday falls"; it names no tone.',
      oca: 'The OCA text for 20 December 2026 heads them Tone 2. It is the record of that day in that year.',
      web: 'Not searched.',
    },
    provisional: 'Stored as printed: Tone III in 12-20.c0, Tone II in 12-20.c1. On the Sunday before the Nativity the tool takes the stichera from the first service of the day (12-20.c0), so it shows Tone 3 where the OCA shows Tone 2. Recorded as a known difference in the Vespers comparison; not settled by taking the OCA text.',
    impact: 'The tone shown for three stichera at the Litiya of the Sunday before the Nativity when it falls on 20 December, and at Vespers of 20 December on a weekday.',
  },
  {
    id: 'Q-0024', source: 'menaion', subject: 'hymn_selection',
    title: 'The Nativity (25 December): which irmos is sung in place of "It is truly meet"',
    path: '12-25.c0.liturgy.megalynarion', status: 'open', opened: '2026-12-25',
    question: 'In place of "It is truly meet" at the Liturgy of the Nativity, ODS vol. III appoints the first refrain of Ode IX of Canon I with the irmos of Ode IX of CANON II. The St. Sergius Menaion prints the refrain with the irmos of CANON I ("Katavasia I: A strange and most wondrous mystery"). The OCA text gives the irmos of Canon I, "or, the ninth heirmos of the second canon". Which does the tool give, on the feast and through the afterfeast?',
    printed: '12-25.pdf p27: "In place of Meet it is we chant the following", the refrain "Magnify, O my soul, the most pure Virgin Theotokos", then "Katavasia I: A strange and most wondrous mystery do I see".',
    consulted: {
      fekula: 'ODS vol. III ods3-1225-any, p. 98: "first refrain of Ode IX of Canon I of the Nativity and irmos of Ode IX of Canon II of the Nativity".',
      oca: 'The OCA Liturgy text for 25 December 2026 (captured 24 Dec 2026): the refrain, the irmos of the first canon, and a note "(or, the ninth heirmos of the second canon)" with that irmos after it. It is the record of that day in that year.',
      web: 'Not searched.',
    },
    provisional: 'The tool gives what the Menaion prints at the Liturgy: the refrain and the irmos of Canon I. Both irmoi are captured (12-25.c0.matins.canons[0].odes.9.irmos and canons[1].odes.9.irmos).',
    impact: 'The hymn to the Theotokos at the Liturgy on 25 December and on every day to the leave-taking (31 December), where the same hymn is sung.',
  },
];
