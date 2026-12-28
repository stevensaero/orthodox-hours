// tools/test_hours_mount.mjs — MOUNT the tool itself and read the Hours it shows.
// The Hours gate proves the selection code; this proves the page really uses it:
// the app is mounted in jsdom on fixed dates and the rendered Hour is searched
// for the hymns the Menaion V2 plan appoints. Needs jsdom (devDependency).
import { build } from 'vite';
import { JSDOM } from 'jsdom';
import { mkdirSync, writeFileSync, rmSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
const ROOT = process.cwd();
const TMP = join(ROOT, '.hours-mount'), OUT = join(ROOT, '.hours-mount-out');
mkdirSync(join(TMP, 'src'), { recursive: true });
writeFileSync(join(TMP, 'src/entry.jsx'), `
import React from 'react';
import { createRoot } from 'react-dom/client';
import { flushSync } from 'react-dom';
import { MemoryRouter } from 'react-router-dom';
import App from ${JSON.stringify(join(ROOT, 'src/components/hours-tool.jsx'))};
export function mount(el) { const r = createRoot(el); flushSync(() => r.render(React.createElement(MemoryRouter, null, React.createElement(App)))); return r; }
`);
await build({ root: TMP, configFile: false, logLevel: 'error',
  build: { ssr: join(TMP, 'src/entry.jsx'), outDir: OUT, emptyOutDir: true,
           rollupOptions: { external: ['react', 'react-dom', 'react-dom/client', 'react-router-dom'] } } });
const bundle = readdirSync(OUT).find((f) => /^entry\.m?js$/.test(f));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
// [date, service, text that must appear, text that must not]. The date and service
// are set the way the tool itself remembers them (sessionStorage). Vespers on a
// date is the Vespers that opens the NEXT day.
const CASES = [
  ['2026-11-14', '1st_hour', ['entreat the merciful God'], ['not yet encoded']],                      // Saturday, polyeleos, OCA troparion
  ['2026-11-23', '3rd_hour', ['Today is the prelude', 'O God of our fathers'], ['not yet encoded']],  // Monday afterfeast: feast, Glory, saint
  ['2026-11-10', '1st_hour', ['not yet encoded'], []],                                                // a weekday V2 does not hold
  ['2026-11-15', 'vespers', ['When He who trieth our hearts', '(1 of 2)', 'When Christ called thee', 'Prophet David, the ancestor of God', 'Like a high-flying eagle', 'Christ the Lord, my Creator and Redeemer', 'O holy Apostle and Evangelist Matthew', 'Old Testament Lessons', '1 John 3:21-4:6', 'Wisdom, Aright'], ['not yet entered', 'Kontakion (Both now', 'not yet encoded for this date', '1 Peter 1:1-2:6', 'appointed by the OCA']],   // Sunday evening for 11-16: 8 stichera with repeats, Glory, the printed dogmaticon
  ['2026-11-16', 'typica', ['Their sound hath gone forth into all the earth', 'Matthew 9:9-13', 'Kontakion — ', '· Tone 4'], ['OCA: sung', 'OCA: not in the OCA text', 'The OCA service text for this day']],                               // Monday, Apostle Matthew: the Menaion's prokeimenon and Gospel
  ['2026-11-24', 'vespers', ['Today is the prelude'], ['Wisdom, Aright', 'Kontakion (Both now']],                                   // Tuesday evening for 11-25, doxology: no entrance, no kontakion
  ['2026-11-29', 'vespers', ['Litiya', 'The apostle Andrew, O Lord', 'Let us praise Andrew, the preacher of the Faith'], ['not yet entered', 'The apostle Andrew, the first-called disciple and imitator'], { prefer_oca: '0' }],
  // Prefer OCA at Vespers, hymn by hymn (15 Nov 2026): the same Litiya, each sticheron in the OCA's words where it is matched, labelled OCA.
  ['2026-11-29', 'vespers', ['Litiya', 'The apostle Andrew, the first-called disciple and imitator', 'OCA — COMMEMORATION OF THE HOLY AND ALL-PRAISED APOSTLE ANDREW'], ['not yet entered', 'The apostle Andrew, O Lord'], { prefer_oca: '1' }],   // Sunday evening for 11-30: the Litiya the page prints
  ['2026-11-21', 'vespers', ['O most glorious wonder', 'As a branch of the Vine of life', 'Let heaven rejoice today', 'Troparion of the Resurrection', 'O holy apostles', 'Litiya', 'Today the Theotokos, the temple'], ['not yet entered', 'Kontakion (Both now', 'Today is the prelude of the good will'], { prefer_oca: '0' }],                                        // Saturday evening for 11-22: feast and saint stichera, Glory of the feast
  ['2026-11-22', 'liturgy', ['Troparion 7 of 10', 'Ode I'], ['Festal Antiphons']],                    // Sunday afterfeast: six of the resurrection, four of the feast as the page prints
  ['2026-11-21', 'liturgy', ['Troparion 1 of 8', 'Troparion of the Feast', 'Today is the prelude of the good will'], ['Festal Antiphons']], // feast of the Theotokos: the Typika with its printed troparia; the OCA troparion
  ['2026-11-25', 'liturgy', ['Philippians 3:20-4:3', 'Hebrews 9:1-7', 'Matthew 5:14-19'], []],        // Wednesday apodosis: ODS vol. III appoints the day's, the feast's and the hieromartyrs' readings
  ['2026-11-25', '6th_hour', ['Today is the prelude of the good will', 'O God of our fathers'], ['not yet encoded', 'thou didst gloriously amaze']],     // feast (its matched OCA text), Glory, of the hieromartyrs (the Menaion's: no matched OCA text; nothing is taken from the OCA text by its date) (the vol. III order; its citation is behind the Fekula badge)
  ['2026-11-30', 'typica', ['the holy and all-praised Apostle Andrew the First-called, whose memory we celebrate'], ['COMMEMORATION OF']], // the dismissal names the saint by the hand-entered name
  ['2026-11-21', 'typica', ['have mercy upon us and save us'], ['whose memory we celebrate']],                                         // a feast of the Theotokos: no saint is added
  ['2026-11-14', '1st_hour', ['Multiple services available', 'Gregory Palamas', 'The holy and all-praised Apostle Philip', 'Prefer OCA texts', 'Polyeleos', 'Assembled per Fekula §2E'], ['COMMEMORATION OF', 'Assembled per Fekula §2A']], // the chooser lists the V2 services by name, the OCA's first
  ['2026-11-14', '1st_hour', ['Prefer OCA texts'], ['entreat the merciful God', 'not yet encoded'], { prefer_oca: '0' }],                                         // Prefer OCA off: the Menaion's troparion, not the OCA's
  ['2026-11-14', '1st_hour', ['O wonderworker Gregory, instructor in Orthodoxy'], ['not yet encoded'], null, 1],   // choosing the second service re-assembles the Hour for it
  // The Octoechos half of Prefer OCA (15 Nov 2026): the Sunday troparion of the tone in the OCA's words where it is matched,
  // labelled OCA, and its "source" link still opening OUR Octoechos at the hymn. The Tone 7 Sunday kontakion and the martyrs' troparion: confirmed by Bill, 15 Nov 2026.
  ['2026-11-15', '3rd_hour', ['By Thy Cross Thou didst destroy death', 'OCA — Tone 7 (Sunday resurrectional)', 'The dominion of death can no longer hold men captive', 'OCA — Tone 7 (Sunday kontakion)', 'Thou hast granted us the miracles of Thy holy'], ['Thou didst destroy death by Thy Cross', 'No longer does the might of death'], { prefer_oca: '1' }, null, [/\/octoechos-v2\?.*#tone7\.troparion$/, /\/octoechos-v2\?.*#\d\d-\d\d\./]],
  ['2026-11-15', '3rd_hour', ['Thou didst destroy death by Thy Cross', 'Octoechos — Tone 7 (Sunday resurrectional)'], ['By Thy Cross Thou didst destroy death', 'OCA — Tone 7'], { prefer_oca: '0' }],
  // "Waiting for review on this day": the header counts the open items that touch the day's own hymns and links to them, filtered.
  ['2026-11-15', '3rd_hour', ['Help us improve this tool. Review items for this day:', 'OCA matches'], [], null, null, [/\/oca-matches\?day=2026-11-15&ids=o[0-9a-f]{10}(,o[0-9a-f]{10})*&on=m[0-9a-f,m]+&from=tool$/, /\/oca-matches\?day=(?!2026-11-15)/]],
  ['2026-11-28', 'vespers', ['Help us improve this tool. Review items for this day:', 'open question'], [], null, null, [/\/questions\?day=11-29&date=2026-11-29&from=tool$/, /\/questions\?day=11-28/]],   // Vespers belongs to the next day: Q-0009 is about 29 Nov
  // The way from a hymn in the OCA's words to the OCA text it is from is: "source" (our book, at the hymn, in the OCA's words) and
  // then the OCA badge there. There is NO second link in the service (Bill, 15 Nov 2026: it duplicated that path).
  ['2026-11-15', '3rd_hour', ['OCA — Tone 7 (Sunday resurrectional)'], ['OCA text of'], { prefer_oca: '1' }, null, [/\/octoechos-v2\?.*#tone7\.troparion$/, /why=service/]],
  ['2026-11-14', 'vespers', ['By Thy Cross Thou didst destroy death'], ['not yet entered'], { prefer_oca: '1' }],   // Saturday evening: the same troparion at Vespers
  ['2027-11-15', '6th_hour', ['You received grace from on high'], ['not yet encoded'], { prefer_oca: '1' }, null, [/\/menaion-v2\?date=2027-11-15&from=tool#11-15\.c0\.kontakion$/, /\/octoechos-v2\?.*#\d\d-\d\d\./]],   // a hymn shown in the OCA's words links to the place in OUR book it stands in (the viewer shows the OCA text there too)
  ['2026-11-16', '1st_hour', ['O come, let us worship'], ['not yet encoded'], { prefer_oca: '0' }, null, [/\/menaion-v2\?.*#11-16\.c0/, /\/octoechos-v2\?.*#\d\d-\d\d\./]],   // a Menaion hymn links to its own place in the Menaion (Prefer OCA off, so the Menaion's texts show)
  // ── Dates the retired summarized Menaion used to serve (v0.53.0). Each service must still
  // assemble: the Pentecostarion's own material where it governs, "not yet encoded" where the
  // Menaion would supply a hymn, and no error.
  ['2026-05-17', '3rd_hour', ['O come, let us worship'], []],   // Sunday of the Blind Man (P+35)
  ['2026-05-17', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Sunday of the Blind Man (P+35)
  ['2026-05-17', 'liturgy', ['Blessed is the Kingdom'], []],   // Sunday of the Blind Man (P+35)
  ['2026-05-17', 'typica', ['Bless the Lord, O my soul'], []],   // Sunday of the Blind Man (P+35)
  ['2026-05-20', '3rd_hour', ['O come, let us worship'], []],   // Pentecostarion weekday (P+38)
  ['2026-05-20', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Pentecostarion weekday (P+38)
  ['2026-05-20', 'liturgy', ['Blessed is the Kingdom'], []],   // Pentecostarion weekday (P+38)
  ['2026-05-20', 'typica', ['Bless the Lord, O my soul'], []],   // Pentecostarion weekday (P+38)
  ['2026-05-21', '3rd_hour', ['O come, let us worship'], []],   // Ascension (P+39)
  ['2026-05-21', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Ascension (P+39)
  ['2026-05-21', 'liturgy', ['Blessed is the Kingdom'], []],   // Ascension (P+39)
  ['2026-05-21', 'typica', ['Bless the Lord, O my soul'], []],   // Ascension (P+39)
  ['2026-05-31', '3rd_hour', ['O come, let us worship'], []],   // Pentecost (P+49)
  ['2026-05-31', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Pentecost (P+49)
  ['2026-05-31', 'liturgy', ['Blessed is the Kingdom'], []],   // Pentecost (P+49)
  ['2026-05-31', 'typica', ['Bless the Lord, O my soul'], []],   // Pentecost (P+49)
  ['2026-06-13', '3rd_hour', ['O come, let us worship'], []],   // Saturday evening before All Saints of North America
  ['2026-06-13', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Saturday evening before All Saints of North America
  ['2026-06-13', 'liturgy', ['Blessed is the Kingdom'], []],   // Saturday evening before All Saints of North America
  ['2026-06-13', 'typica', ['Bless the Lord, O my soul'], []],   // Saturday evening before All Saints of North America
  ['2026-06-14', '3rd_hour', ['O come, let us worship'], []],   // All Saints of North America (P+63)
  ['2026-06-14', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // All Saints of North America (P+63)
  ['2026-06-14', 'liturgy', ['Blessed is the Kingdom'], []],   // All Saints of North America (P+63)
  ['2026-06-14', 'typica', ['Bless the Lord, O my soul'], []],   // All Saints of North America (P+63)
  ['2026-06-30', '3rd_hour', ['O come, let us worship'], []],   // ordinary weekday in June
  ['2026-06-30', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // ordinary weekday in June
  ['2026-06-30', 'liturgy', ['Blessed is the Kingdom'], []],   // ordinary weekday in June
  ['2026-06-30', 'typica', ['Bless the Lord, O my soul'], []],   // ordinary weekday in June
  ['2026-07-19', '3rd_hour', ['O come, let us worship'], []],   // ordinary Sunday in July
  ['2026-07-19', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // ordinary Sunday in July
  ['2026-07-19', 'liturgy', ['Blessed is the Kingdom'], []],   // ordinary Sunday in July
  ['2026-07-19', 'typica', ['Bless the Lord, O my soul'], []],   // ordinary Sunday in July
  ['2026-09-20', '3rd_hour', ['O come, let us worship'], []],   // Sunday in the afterfeast of the Cross
  ['2026-09-20', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Sunday in the afterfeast of the Cross
  ['2026-09-20', 'liturgy', ['Blessed is the Kingdom'], []],   // Sunday in the afterfeast of the Cross
  ['2026-09-20', 'typica', ['Bless the Lord, O my soul'], []],   // Sunday in the afterfeast of the Cross
  ['2026-10-01', '3rd_hour', ['O come, let us worship'], []],   // Protection, not yet captured
  ['2026-10-01', 'vespers', ['Now lettest Thou Thy servant depart in peace'], []],   // Protection, not yet captured
  ['2026-10-01', 'liturgy', ['Blessed is the Kingdom'], []],   // Protection, not yet captured
  ['2026-10-01', 'typica', ['Bless the Lord, O my soul'], []],   // Protection, not yet captured  // ── December 1-3 (encoded 15 Nov 2026): weekdays of the Nativity Fast, simple services.
  ['2026-12-01', '3rd_hour', ['O come, let us worship', 'Celebrating the memory of Thy prophet Nahum'], ['not yet encoded']],   // Tuesday, two services printed (Nahum, Philaret)
  ['2026-12-01', 'vespers', ['Now lettest Thou Thy servant depart in peace'], ['not yet encoded']],   // Tuesday, two services printed (Nahum, Philaret)
  ['2026-12-01', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Tuesday, two services printed (Nahum, Philaret)
  ['2026-12-01', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Tuesday, two services printed (Nahum, Philaret)
  ['2026-12-02', '3rd_hour', ['O come, let us worship', 'Celebrating the memory of Thy prophet Habbakuk'], ['not yet encoded']],   // Wednesday, two services printed (Habbakuk, the four fathers of Egypt)
  ['2026-12-02', 'vespers', ['Now lettest Thou Thy servant depart in peace'], ['not yet encoded']],   // Wednesday, two services printed (Habbakuk, the four fathers of Egypt)
  ['2026-12-02', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Wednesday, two services printed (Habbakuk, the four fathers of Egypt)
  ['2026-12-02', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Wednesday, two services printed (Habbakuk, the four fathers of Egypt)
  ['2026-12-03', '3rd_hour', ['O come, let us worship', 'Celebrating the memory of Thy prophet Zephaniah'], ['not yet encoded']],   // Thursday
  ['2026-12-03', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'When at the dreadful tribunal', 'O all-wise father John'], ['not yet encoded']],   // Thursday evening opens 4 December: 3 of St. Barbara, 3 of St. John
  // ── December 19 and 31 (encoded 24 Dec 2026). 20 to 30 December are not encoded yet.
  // THE AFTERFEAST OF THE NATIVITY, 26 to 30 December 2026 (12-26 to 12-30). The Sunday after the Nativity
  // (27 Dec 2026; file 12-26A) is not built yet (Q-0019): that Sunday shows the resurrection and St. Stephen.
  ['2026-12-26', '1st_hour', ['O come, let us worship', 'Thy Nativity, O Christ our God', 'He Who was born of the Father without mother'], ['not yet encoded'], { prefer_oca: '0' }],   // Saturday, the Synaxis: its kontakion at every Hour (ods3-1226-tue-sat)
  ['2026-12-26', '3rd_hour', ['Thy Nativity, O Christ our God', 'He Who was born of the Father without mother'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-26', 'liturgy', ['Blessed is the Kingdom', 'Troparion 8 of 8', 'O Son of God, Who wast born of the Virgin, save us'], ['Entrance verse clause', 'not yet encoded'], { prefer_oca: '0' }],
  // The Great Prokeimenon of a fixed feast of the Lord is sung on the evening OF the feast, not on its eve (v0.61.2).
  ['2026-08-05', 'vespers', ['Prokeimenon'], ['But our God is in the heavens'], {}],
  ['2026-08-06', 'vespers', ['The Great Prokeimenon in Tone 7', 'But our God is in the heavens'], [], {}],
  ['2027-01-05', 'vespers', ['The Vespers of Theophany has an order of its own', 'thirteen Old Testament readings', 'Great Blessing of Waters', 'under 6 January'], ['But our God is in the heavens', 'Vespers of the Nativity', 'eight Old Testament', 'Now lettest Thou Thy servant'], {}],   // the evening of the Eve: ods3-0106-any
  ['2027-01-06', 'vespers', ['The Great Prokeimenon in Tone 7', 'Our God is in heaven and on earth'], ['But our God is in the heavens'], {}],   // 01-07 is encoded: the page's own Great Prokeimenon, not the table's wording
  ['2026-12-25', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Come, let us rejoice in the Lord', 'A most glorious mystery is wrought today', 'What God is as great as our God'], ['O God, my helper art Thou', 'not yet encoded'], { prefer_oca: '0' }],   // Friday evening opens the Synaxis: 6 stichera of the feast and the Great Prokeimenon the page prints
  // Sunday 27 December 2026 is the SUNDAY AFTER THE NATIVITY (12-26A, a movable Sunday stored as 12-26.c1; Q-0019): first on its Sunday, St. Stephen the second choice; its order is ods3-1226x1230-sun.
  ['2026-12-27', '1st_hour', ['Multiple services available', 'Joseph the Betrothed', 'Thy Nativity, O Christ our God', 'Today the Virgin giveth birth'], ['not yet encoded', 'O Joseph, proclaim the glad tidings'], { prefer_oca: '0' }],
  ['2026-12-27', '3rd_hour', ['O come, let us worship', 'O Joseph, proclaim the glad tidings', 'Today the divine David is filled with gladness'], ['not yet encoded', 'Thou didst fight the good fight'], { prefer_oca: '0' }],
  ['2026-12-27', '3rd_hour', ['Thou didst fight the good fight'], ['not yet encoded', 'O Joseph, proclaim the glad tidings'], { prefer_oca: '0' }, 1],   // the second choice: the afterfeast and St. Stephen
  ['2026-12-27', 'typica', ['Bless the Lord, O my soul', 'Hypakoë — Tone 5'], ['not yet encoded'], { prefer_oca: '0' }],   // the Typica keeps its Sunday rule: the Hypakoe in the place of the kontakia
  ['2026-12-26', '3rd_hour', ['He Who was born of the Father without mother'], ['Multiple services available', 'O Joseph, proclaim the glad tidings'], { prefer_oca: '0' }],   // the movable Sunday is hidden on its printed date when that is not a Sunday
  ['2026-12-27', 'liturgy', ['Blessed is the Kingdom', 'Troparion 12 of 12', 'Feast · Canon I, Ode 1', 'Feast · Canon II, Ode 1', 'O Joseph, proclaim the glad tidings', 'Today the divine David is filled with gladness', 'Wondrous is God in His saints', 'Rejoice in the Lord, O ye righteous', 'ods3-1226x1230-sun'], ['not yet encoded', 'Thou didst fight the good fight'], { prefer_oca: '0' }],
  ['2026-12-26', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Come, let us rejoice in the Lord', 'Let us all praise King David', 'Let us celebrate the memory of the pious David', 'Thy birth giving hath become the memorial of priests', 'O Joseph, proclaim the glad tidings'], ['not yet encoded', 'What God is as great as our God'], { prefer_oca: '0' }],   // Saturday evening opens the Sunday after the Nativity: 3 of the resurrection, 4 of the feast, 3 of the righteous ones
  ['2026-12-28', '3rd_hour', ['O come, let us worship', 'Thy Nativity, O Christ our God', 'O spiritual athletes of the Lord'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday, the afterfeast and the Martyrs of Nicomedia
  ['2026-12-28', 'liturgy', ['Blessed is the Kingdom', 'O Son of God, Who wast born of the Virgin, save us'], ['Entrance verse clause', 'not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-27', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Enlivened by strength'], ['not yet encoded'], { prefer_oca: '0' }],   // Sunday evening opens 28 December
  ['2026-12-29', '1st_hour', ['O come, let us worship', 'Thy Nativity, O Christ our God', 'Through the pangs of Thy saints'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday, the afterfeast, the Holy Innocents and St. Marcellus
  ['2026-12-29', 'liturgy', ['Blessed is the Kingdom', 'O Son of God, Who wast born of the Virgin, save us'], ['Entrance verse clause', 'not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-28', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The iniquitous one'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday evening opens 29 December
  ['2026-12-30', '3rd_hour', ['O come, let us worship', 'Thy Nativity, O Christ our God', 'Today the Virgin giveth birth'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday, the afterfeast, St. Anysia and St. Melania: the feast's hymns alone are printed
  ['2026-12-30', 'liturgy', ['Blessed is the Kingdom', 'O Son of God, Who wast born of the Virgin, save us'], ['Entrance verse clause', 'not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-29', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Made radiant by the splendor of virginity'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday evening opens 30 December
  // THE NATIVITY OF CHRIST, Friday 25 Dec 2026 (12-25). The Hours and the Liturgy read the feast's own
  // hymns, entry verse, "As many as have been baptized" and the hymn in place of "It is truly meet".
  // The festal antiphons are captured but NOT assembled yet: the page says so openly ('Festal Antiphons').
  ['2026-12-25', '3rd_hour', ['O come, let us worship', 'Thy Nativity, O Christ our God', 'Today the Virgin giveth birth'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-25', 'liturgy', ['Blessed is the Kingdom', 'From the womb before the morning star have I begotten Thee', 'As many as have been baptized into Christ', 'Magnify, O my soul, the most pure Virgin Theotokos', 'Festal Antiphons'], ['Entrance verse clause'], { prefer_oca: '0' }],
  ['2026-12-25', 'typica', ['Kontakion of the Feast', 'Today the Virgin'], ['Kontakion of the Transfiguration', 'Kontakion for the Departed', 'not yet encoded']],   // a feast of the Lord: its kontakion alone
  // Vespers on the evening of the 24th is the Vespers of the feast: not assembled; a notice (orders.js ods3-1225-any).
  ['2026-12-24', 'vespers', ['The Vespers of the Nativity of Christ has an order of its own'], ['Now lettest Thou Thy servant', 'not yet encoded'], { prefer_oca: '0' }],
  // THE EVE OF THE NATIVITY, Thursday 24 Dec 2026 (Q-0023, ruled by Bill 25 Dec 2026): on a weekday
  // the Hours, the Typica and the Liturgy are NOT assembled; a notice names the Royal Hours and
  // the Vesperal Liturgy of St. Basil (orders.js `notServed`, ods3-1224-mon-fri).
  ['2026-12-24', '3rd_hour', ['Royal Hours are served', 'does not hold the Royal Hours'], ['O come, let us worship', 'not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-24', '1st_hour', ['Royal Hours are served'], ['O come, let us worship'], { prefer_oca: '0' }],
  ['2026-12-24', 'liturgy', ['Liturgy of St. Basil the Great is joined to the Great Vespers'], ['Blessed is the Kingdom', 'not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-24', 'typica', ['Royal Hours are served'], ['Bless the Lord, O my soul']],
  ['2026-12-23', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Forsaking the beauty of the world', 'Once Mary, pregnant'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday evening opens the Eve: as ODS vol. III ods3-1224-mon-fri (3 + 3, the troparion of the forefeast alone)
  ['2026-12-22', '3rd_hour', ['O come, let us worship', 'Thy ewe-lamb Anastasia', 'Make ready, O Bethlehem'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday, forefeast and the Great-martyr Anastasia
  ['2026-12-22', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-22', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],
  ['2026-12-21', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Thy ewe-lamb Anastasia', 'Beholding the condescension of God'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday evening opens 22 December
  ['2026-12-23', '3rd_hour', ['O come, let us worship', 'In their sufferings, Thy martyrs', 'Make ready, O Bethlehem'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday, forefeast and the ten Martyrs of Crete (first; St. Nahum the choice)
  ['2026-12-23', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-23', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],
  ['2026-12-22', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'With sacred laudations'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday evening opens 23 December
  // Sunday 20 December 2026 is the SUNDAY BEFORE THE NATIVITY (12-18B, a movable Sunday stored as 12-18.c2, which its page divides by date; in the forefeast: order ods3-1220x1223-sun). First on its Sunday; St. Ignatius and St. John of Kronstadt are the other choices.
  ['2026-12-20', '1st_hour', ['Multiple services available', 'The holy Fathers', 'Movable Sunday', 'Make ready, O Bethlehem'], ['not yet encoded', 'ye who did not honor an image'], { prefer_oca: '0' }],   // the troparion of the forefeast; its kontakion from the service of the day
  ['2026-12-20', '3rd_hour', ['O come, let us worship', 'Great are the accomplishments of faith', 'Be glad, O Bethlehem! Make ready, O Ephratha'], ['not yet encoded', 'ye who did not honor an image'], { prefer_oca: '0' }],   // the Fathers: the kontakion of 20 to 24 December, not the Tone VI one of the 18th and 19th
  ['2026-12-20', '3rd_hour', ['Having learned the joyful', 'As thou didst share in the ways'], ['not yet encoded'], { prefer_oca: '0' }, 1],   // the second choice: the forefeast and St. Ignatius
  ['2026-12-20', 'liturgy', ['Blessed is the Kingdom', 'Troparion 11 of 11', 'Forefeast · Ode 6', 'Faithfully preserving the glory of the image', 'Great are the accomplishments of faith', 'Make ready, O Bethlehem', 'Be glad, O Bethlehem! Make ready, O Ephratha', 'Hebrews 11:9-11, 17-23, 32-40', 'Matthew 1:1-25', 'ods3-1220x1223-sun'], ['not yet encoded', 'ye who did not honor an image'], { prefer_oca: '0' }],   // 4 of the resurrection, 4 of the Fathers, and the 3 the forefeast canon of the day prints in Ode VI (for the 4 appointed)
  ['2026-12-20', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],
  ['2026-12-19', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The never-setting Sun doth come to shine forth', 'Unto the ends of the earth hath the memory of the forefathers', 'Daniel, the man of divine desires', 'Adorn thyself well, O cave', 'Genesis 14:14-20', 'The prophets of great renown', 'Radiantly adorn thyself O Bethlehem', 'Behold, the hour of our salvation draweth nigh', 'Make ready, O Bethlehem'], ['not yet encoded', 'O house of Ephratha', 'Without seed, through the divine Spirit', 'Once Mary, pregnant'], { prefer_oca: '0' }],   // Saturday evening opens the Sunday before the Nativity, in the forefeast: none of the hymns of the 18th and 19th or of the 24th
  ['2026-12-21', '3rd_hour', ['O come, let us worship', 'Thy ewe-lamb Juliana', 'Make ready, O Bethlehem'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday, forefeast and the Martyr Juliana (first; St. Peter of Kiev the choice)
  ['2026-12-21', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday, forefeast and St. Juliana (Q-0022 is on the kontakion of the forefeast)
  ['2026-12-21', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],
  ['2026-12-20', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Thy ewe-lamb Juliana', 'He is our God'], ['not yet encoded'], { prefer_oca: '0' }],   // Sunday evening opens 21 December
  ['2026-12-19', '3rd_hour', ['O come, let us worship', 'In his sufferings, Thy martyr'], ['not yet encoded'], { prefer_oca: '0' }],   // Saturday, the Martyr Boniface: no troparion printed, General Menaion
  ['2026-12-19', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Saturday, simple
  ['2026-12-19', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Saturday, simple
  ['2026-12-18', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Thou didst desire the goodly name'], ['not yet encoded'], { prefer_oca: '0' }],   // Friday evening opens 19 December
  ['2026-12-31', '3rd_hour', ['O come, let us worship', 'Thy Nativity, O Christ our God'], ['not yet encoded'], { prefer_oca: '0' }],   // Thursday, the Apodosis of the Nativity
  ['2026-12-31', 'liturgy', ['Blessed is the Kingdom', 'Thy Nativity, O Christ our God', 'O Son of God, Who wast born of the Virgin, save us'], ['Entrance verse clause']],   // Thursday, the Apodosis: the entrance verse's clause is the refrain of the feast's second antiphon, read from 12-25
  ['2026-12-31', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Thursday, the Apodosis
  ['2026-12-30', 'vespers', ['Now lettest Thou Thy servant depart in peace'], [], { prefer_oca: '0' }],   // Wednesday evening opens the Apodosis: the file prints no Vespers; the page must still stand
  // ── December 16-18 (encoded 24 Dec 2026).
  ['2026-12-16', '3rd_hour', ['O come, let us worship', 'Celebrating the memory of Thy Prophet Haggai'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday, the Prophet Haggai: no troparion printed, General Menaion
  ['2026-12-16', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Wednesday, simple
  ['2026-12-16', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Wednesday, simple
  ['2026-12-17', '3rd_hour', ['O come, let us worship', 'Great are the accomplishments of faith'], ['not yet encoded'], { prefer_oca: '0' }],   // Thursday, Daniel and the Three Youths, double
  ['2026-12-17', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Thursday, double
  ['2026-12-17', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Thursday, double
  ['2026-12-18', '3rd_hour', ['O come, let us worship', 'In their sufferings, Thy martyrs'], ['not yet encoded'], { prefer_oca: '0' }],   // Friday, Sebastian and those with him, simple
  ['2026-12-18', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Friday, simple
  ['2026-12-18', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Friday, simple
  ['2026-12-15', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Having become a dwelling-place'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday evening opens 16 December
  ['2026-12-16', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The wondrous Daniel'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday evening opens 17 December
  ['2026-12-17', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'With the dye of thy precious blood'], ['not yet encoded'], { prefer_oca: '0' }],   // Thursday evening opens 18 December
  // ── December 13-15 (encoded 16 Nov 2026). St. Herman (printed under 12 December) is the
  // first service of the 13th, where the OCA keeps him (Q-0018, ruled). 13 December 2026 is
  // a Sunday: the Sunday of the Forefathers is NOT encoded yet (12-11B, Q-0019).
  // 1 January 2027 (Friday): the Circumcision of the Lord and St. Basil the Great, a feast day carrying a saint (01-01; order ods3-0101-wkd).
  ['2027-01-01', '1st_hour', ['O Jesus, Thou Who art seated', 'Thy sound hath gone forth', 'In suffering circumcision'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-01', '3rd_hour', ['O come, let us worship', 'O Jesus, Thou Who art seated', 'Thy sound hath gone forth', 'Thou hast been shown to be'], ['not yet encoded', 'In suffering circumcision'], { prefer_oca: '0' }],
  ['2027-01-01', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-01', 'liturgy', ['Blessed is the Kingdom', 'Troparion 8 of 8', 'O Jesus, Thou Who art seated', 'Thy sound hath gone forth', 'Thou hast been shown to be', 'In suffering circumcision', 'Save, O Lord, Thy people', 'Colossians 2:8-12', 'Luke 6:17-23', 'ods3-0101-wkd'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2026-12-31', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The Savior, having descended unto the race of mankind', 'O father, thou royal priesthood', 'Genesis 17', 'O all-blessed Basil', 'Thy sound hath gone forth', 'O Jesus, Thou Who art seated'], ['not yet encoded'], { prefer_oca: '0' }],   // Thursday evening opens the feast
  // 2 January 2027 (Saturday): St. Seraphim of Sarov in the forefeast of Theophany (01-02, the OCA's commemoration, first); the forefeast with St. Juliana of Lazarevo (01-02A) is the choice.
  ['2027-01-02', '3rd_hour', ['Multiple services available', 'From thy youth didst thou love Christ', 'Make ready, O Zebulon'], ['not yet encoded', 'Shining forth with divine grace'], { prefer_oca: '0' }],
  ['2027-01-02', '3rd_hour', ['Shining forth with divine grace'], ['not yet encoded', 'From thy youth didst thou love Christ'], { prefer_oca: '0' }, 1],
  ['2027-01-02', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-02', 'liturgy', ['Blessed is the Kingdom', 'Troparion 8 of 8', 'temple dedication not set', 'Galatians 5:22-6:2', 'Luke 6:17-23'], ['not yet encoded'], { prefer_oca: '0' }],   // a vigil in a forefeast: Fekula 2G2 orders the entrance hymns by the temple, which this run does not set
  // 7 January, the Synaxis of the Forerunner (v0.64.6): ods3-0107-wkd on a Thursday.
  ['2027-01-06', 'vespers', ['Our God is in heaven and on earth', 'The forerunner, beholding our Enlightener', 'Beholding Thee coming to him', 'O beacon in the flesh', 'The memory of the righteous is celebrated', 'Now lettest Thou Thy servant'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-07', '1st_hour', ['wast baptized in the Jordan', 'The memory of the righteous is celebrated', 'Thou hast appeared today to the whole world'], ['not yet encoded', 'Stricken with awe by Thy coming'], { prefer_oca: '0' }],
  ['2027-01-07', '3rd_hour', ['wast baptized in the Jordan', 'The memory of the righteous is celebrated', 'Stricken with awe by Thy coming'], ['not yet encoded', 'Thou hast appeared today to the whole world'], { prefer_oca: '0' }],
  ['2027-01-07', 'liturgy', ['Blessed is the Kingdom', 'Troparion 8 of 8', 'counted worthy', 'Stricken with awe by Thy coming', 'Thou hast appeared today to the whole world', 'Acts 19:1-8', 'John 1:29-34', 'Every tongue is at a loss'], ['not yet encoded', 'temple dedication not set'], { prefer_oca: '0' }],
  // 6 January, Theophany (v0.64.5).
  ['2027-01-06', '3rd_hour', ['O come, let us worship', 'wast baptized in the Jordan', 'Thou hast appeared today to the whole world'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-06', 'liturgy', ['Blessed is the Kingdom', 'Blessed is he that cometh in the name of the Lord', 'As many as have been baptized into Christ', 'Magnify, O my soul, the most pure Virgin Theotokos', 'Every tongue is at a loss', 'Festal Antiphons', 'Matthew 3:13-17'], ['Entrance verse clause'], { prefer_oca: '0' }],   // the festal antiphons are not assembled yet, as at the Nativity
  ['2027-01-06', 'typica', ['Kontakion of the Feast', 'Thou hast appeared today'], ['Kontakion for the Departed', 'not yet encoded']],
  ['2026-12-24', 'vespers', ['The Vespers of the Nativity of Christ has an order of its own', 'eight Old Testament readings', 'under 25 December'], ['Theophany', 'Blessing of Waters']],   // the notice names its own feast
  // 5 January, the Eve of Theophany (v0.64.4). Tuesday 2027: ods3-0105-mon-fri. Saturday 2030 and Sunday 2031: the Hours by their orders.
  ['2027-01-04', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Let us hymn', 'Having truly desired the glory of the fathers', 'Make ready, O River Jordan', 'At one time the River Jordan'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-05', '3rd_hour', ['Royal Hours are served', 'On the Eve of Theophany'], ['O come, let us worship', 'not yet encoded', 'Nativity'], { prefer_oca: '0' }],
  ['2027-01-05', 'liturgy', ['is joined to the Great Vespers', 'On the Eve of Theophany'], ['Blessed is the Kingdom', 'not yet encoded', 'Nativity'], { prefer_oca: '0' }],
  ['2030-01-05', '1st_hour', ['At one time the River Jordan', 'O Christ, Who in Thy compassion'], ['not yet encoded', 'In the streams of the Jordan'], { prefer_oca: '0' }],
  ['2030-01-05', '3rd_hour', ['At one time the River Jordan', 'In the streams of the Jordan'], ['not yet encoded', 'O Christ, Who in Thy compassion'], { prefer_oca: '0' }],
  ['2031-01-05', '6th_hour', ['At one time the River Jordan', 'In the streams of the Jordan'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2031-01-04', 'vespers', ['Let us hymn', 'O earth, and ye that are above the earth', 'Behold! the King', 'Make ready, O River Jordan'], ['not yet encoded', 'Having truly desired the glory of the fathers'], { prefer_oca: '0' }],   // Saturday evening before a Sunday Eve: the Venerable Syncletica set aside (rule 1.10; ods3-0105-sun)
  // 01-01A, the Akathist to St. Basil, is for the reading view only (v0.65.0): the Hours tool never offers or shows it.
  ['2027-01-01', '3rd_hour', ['O come, let us worship'], ['AKATHIST', 'namesake of regal authority'], { prefer_oca: '0' }],
  // 3 and 4 January 2027 (v0.64.2). Sunday 3 January: the Prophet Malachi and the Martyr Gordius in the forefeast.
  // Q-0027 (ruled 26 Dec 2026): on a Sunday in a forefeast the second saint of a double commemoration is set aside.
  ['2027-01-03', '3rd_hour', ['O come, let us worship', 'Make ready, O Zebulon'], ['not yet encoded', 'In his suffering, O Lord'], { prefer_oca: '0' }],
  ['2028-01-03', '3rd_hour', ['Make ready, O Zebulon', 'In his suffering, O Lord'], ['not yet encoded'], { prefer_oca: '0' }],   // a Monday: the service is whole
  ['2027-01-03', 'liturgy', ['Blessed is the Kingdom', 'Troparion 10 of 10', 'temple dedication not set'], ['not yet encoded', 'Troparion of the Temple: (Theotokos'], { prefer_oca: '0' }],   // a Sunday in a forefeast: Fekula 1F1 orders the entrance hymns by the temple
  ['2027-01-02', 'vespers', ['Behold the enlightenment of the faithful', 'Beholding the sayings', 'Leaving Bethlehem', 'Make ready, O Zebulon'], ['not yet encoded', 'Seeing the vaunted darkness of deception', 'In his suffering, O Lord'], { prefer_oca: '0' }],   // Saturday evening opens Sunday 3 January
  ['2027-01-04', '3rd_hour', ['O holy apostles', 'Make ready, O Zebulon', 'Today the Lord crieth out to John'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-04', 'liturgy', ['Blessed is the Kingdom', 'Troparion 8 of 8', 'O ye apostles, manifest as animate clouds', 'temple dedication not set', 'Luke 10:1-15'], ['not yet encoded'], { prefer_oca: '0' }],
  ['2027-01-04', 'liturgy', ['beseech the merciful God', 'Today the Lord crieth out to John', 'In hymns, O ye faithful'], ['temple dedication not set', 'not yet encoded'], { prefer_oca: '0', parish_dedication: 'holy_trinity' }],
  ['2027-01-03', 'liturgy', ['Make ready, O Zebulon', 'Enriched by the gift of prophecy'], ['temple dedication not set', 'Troparion of the Temple: (Theotokos', 'The drops of thy sweat', 'In his suffering, O Lord', 'Unresolved'], { prefer_oca: '0', parish_dedication: 'holy_trinity' }],
  ['2027-01-03', 'vespers', ['O ye faithful, with sacred hymns', 'When thou didst wound thy soul', 'Why dost Thou incline Thy holy head', 'Make ready, O Zebulon'], ['not yet encoded'], { prefer_oca: '0' }],   // Sunday evening opens 4 January
  ['2027-01-01', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Let us piously sound forth beforehand', 'O most glorious wonder! A struggler for piety', 'The Christ of truth cometh to the Jordan', 'Wisdom of Solomon 3:1-9'], ['not yet encoded'], { prefer_oca: '0' }],   // Friday evening opens St. Seraphim
  // Sunday 13 December 2026 is the SUNDAY OF THE HOLY FOREFATHERS (12-11B, a movable Sunday stored as 12-11.c2; order ods3-1211x1217-sun): first on its Sunday; St. Herman (vigil) and the Martyr Eustratius are the other choices.
  ['2026-12-13', '3rd_hour', ['Multiple services available', 'The holy Forefathers', 'Movable Sunday', 'By faith didst Thou justify the forefathers', 'O thrice-blessed ones, who did not honor an image'], ['not yet encoded', 'O venerable Herman'], { prefer_oca: '0' }],
  ['2026-12-13', '3rd_hour', ['O come, let us worship', 'O venerable Herman'], ['not yet encoded', 'By faith didst Thou justify the forefathers'], { prefer_oca: '0' }, 1],   // the second choice: St. Herman of Alaska, vigil
  ['2026-12-11', '3rd_hour', ['O come, let us worship'], ['By faith didst Thou justify the forefathers', 'The holy Forefathers'], { prefer_oca: '0' }],   // hidden on its printed date, a Friday
  ['2026-12-13', 'liturgy', ['Blessed is the Kingdom', 'Troparion 10 of 10', 'By faith didst Thou justify the forefathers', 'O thrice-blessed ones, who did not honor an image', 'Blessed art Thou, O Lord', 'Colossians 3:4-11', 'Luke 14:16-24', 'Rejoice in the Lord, O ye righteous', 'ods3-1211x1217-sun'], ['not yet encoded'], { prefer_oca: '0' }],   // the Sunday of the Forefathers
  ['2026-12-13', 'liturgy', ['Blessed is the Kingdom', 'As fruitful branches of the vine of Christ'], ['not yet encoded', 'O thrice-blessed ones'], { prefer_oca: '0' }, 1],   // St. Herman, the second choice: the Liturgy re-assembles for him (his entrance hymns wait on the temple being set)
  ['2026-12-13', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Sunday of the Forefathers
  ['2026-12-14', '3rd_hour', ['O come, let us worship', 'We beseech Thee'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday, Thyrsus and those with him: no troparion printed, General Menaion
  ['2026-12-14', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Monday, simple
  ['2026-12-14', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Monday, simple
  ['2026-12-15', '3rd_hour', ['O come, let us worship', 'As thou didst share in the ways of the apostles'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday, Eleutherius and Paul of Latros, double
  ['2026-12-15', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Tuesday, double
  ['2026-12-15', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Tuesday, double
  ['2026-12-12', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Celebrating the memory of the forefathers today', 'O ye faithful, let us praise today all the fathers', 'The prophets of great renown', 'Come, ye lovers of the feasts of the Church', 'By faith didst Thou justify the forefathers'], ['not yet encoded', 'Leap up, ye waters of Valaam'], { prefer_oca: '0' }],   // Saturday evening opens the Sunday of the Forefathers: 6 of the resurrection, 4 of the forefathers
  ['2026-12-12', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Leap up, ye waters of Valaam'], ['not yet encoded'], { prefer_oca: '0' }, 1],   // St. Herman, the second choice
  ['2026-12-13', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The wondrous Thyrsus'], ['not yet encoded'], { prefer_oca: '0' }],   // Sunday evening opens 14 December
  ['2026-12-14', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Thou didst become a most sacred vessel'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday evening opens 15 December
  // ── December 10-12 (encoded 16 Nov 2026).
  ['2026-12-10', '3rd_hour', ['O come, let us worship', 'Having mortified the fiery movements'], ['not yet encoded'], { prefer_oca: '0' }],   // Thursday, Menas, Hermogenes and Eugraphus, simple
  ['2026-12-10', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Thursday, the holy martyrs, simple
  ['2026-12-10', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Thursday, the holy martyrs, simple
  ['2026-12-11', '3rd_hour', ['O come, let us worship', 'Thou wast a pillar of patience'], ['not yet encoded'], { prefer_oca: '0' }],   // Friday, Daniel the Stylite, simple
  ['2026-12-11', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Friday, Daniel the Stylite, simple
  ['2026-12-11', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Friday, Daniel the Stylite, simple
  ['2026-12-12', '3rd_hour', ['O come, let us worship', 'The truth of things revealed thee'], ['not yet encoded'], { prefer_oca: '0' }],   // Saturday, St. Spyridon, six stichera
  ['2026-12-12', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Saturday, St. Spyridon, six stichera
  ['2026-12-12', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Saturday, St. Spyridon, six stichera
  ['2026-12-09', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'O most glorious martyr Menas'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday evening opens 10 December
  ['2026-12-10', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'What shall we proclaim thee to be, O Dan'], ['not yet encoded'], { prefer_oca: '0' }],   // Thursday evening opens 11 December
  ['2026-12-11', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Rejoice, thou rule of hierarchs'], ['not yet encoded'], { prefer_oca: '0' }],   // Friday evening opens 12 December: six of St. Spyridon
  // ── December 7-9 (encoded 16 Nov 2026).
  ['2026-12-07', '3rd_hour', ['O come, let us worship', 'O hierarch Ambrose our father'], ['not yet encoded'], { prefer_oca: '0' }],   // Monday, St. Ambrose, simple
  ['2026-12-07', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Monday, St. Ambrose, simple
  ['2026-12-07', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Monday, St. Ambrose, simple
  ['2026-12-08', '3rd_hour', ['O come, let us worship', 'O venerable Patapius'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday, St. Patapius, simple
  ['2026-12-08', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Tuesday, St. Patapius, simple
  ['2026-12-08', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Tuesday, St. Patapius, simple
  ['2026-12-09', '3rd_hour', ['O come, let us worship', 'Today, the bonds of barrenness are loosed'], ['not yet encoded'], { prefer_oca: '0' }],   // Wednesday, the Conception of the Theotokos, doxology; vol. III order ods3-1209-wkd
  ['2026-12-09', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Wednesday, the Conception of the Theotokos, doxology; vol. III order ods3-1209-wkd
  ['2026-12-09', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Wednesday, the Conception of the Theotokos, doxology; vol. III order ods3-1209-wkd
  ['2026-12-06', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Adorning the seat of government'], ['not yet encoded'], { prefer_oca: '0' }],   // Sunday evening opens 7 December: St. Ambrose
  ['2026-12-08', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The barren woman who', 'Today, the bonds of barrenness are loosed'], ['not yet encoded'], { prefer_oca: '0' }],   // Tuesday evening opens 9 December: six of the feast; the troparion alone, by the vol. III order
  // ── December 4-6 (encoded 15 Nov 2026).
  ['2026-12-04', '3rd_hour', ['O come, let us worship', 'Let us honor the holy Barbara'], ['not yet encoded'], { prefer_oca: '0' }],   // Friday, one service for two saints (Barbara, John of Damascus)
  ['2026-12-04', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Friday, one service for two saints (Barbara, John of Damascus)
  ['2026-12-04', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Friday, one service for two saints (Barbara, John of Damascus)
  ['2026-12-05', '3rd_hour', ['O come, let us worship', 'With the streams of thy tears'], ['not yet encoded']],   // Saturday, Sabbas the Sanctified, vigil rank
  ['2026-12-05', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Saturday, Sabbas the Sanctified, vigil rank
  ['2026-12-05', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Saturday, Sabbas the Sanctified, vigil rank
  ['2026-12-06', '3rd_hour', ['O come, let us worship', 'The truth of things revealed thee'], ['not yet encoded'], { prefer_oca: '0' }],   // Sunday, Nicholas of Myra, vigil rank
  ['2026-12-06', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Sunday, Nicholas of Myra, vigil rank
  ['2026-12-06', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Sunday, Nicholas of Myra, vigil rank
  ['2026-12-04', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'O divinely wise Sabbas'], ['not yet encoded']],   // Friday evening opens 5 December: Great Vespers of St. Sabbas
  ['2026-12-05', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'Dwelling bodily in Myra'], ['not yet encoded']],   // Saturday evening opens Sunday 6 December: St. Nicholas
  ['2026-11-30', 'vespers', ['Now lettest Thou Thy servant depart in peace', 'The grace of the Holy Spirit dwelt within thee'], ['not yet encoded']],   // Monday evening opens 1 December: the prophet Nahum's stichera
  ['2026-12-03', 'liturgy', ['Blessed is the Kingdom'], ['not yet encoded']],   // Thursday
  ['2026-12-03', 'typica', ['Bless the Lord, O my soul'], ['not yet encoded']],   // Thursday
];
let bad = 0;
// Debugging aids: ONLY="2026-11-22 liturgy" runs the cases for one date and service; DUMP=<regex> prints where it occurs on the page.
for (const [iso, service, must, mustNot, local, pick, links] of CASES) {
  if (process.env.ONLY && process.env.ONLY !== `${iso} ${service}`) continue;
  const dom = new JSDOM('<!doctype html><html><body><div id="root"></div></body></html>', { url: 'http://localhost/orthodox-hours/', pretendToBeVisual: true });
  const { window } = dom;
  window.sessionStorage.setItem('hours.date', iso); window.sessionStorage.setItem('hours.serviceKey', service);
  for (const [k, v] of Object.entries(local ?? {})) window.localStorage.setItem(k, v);   // a reader's saved setting
  window.sessionStorage.setItem('hours.contextOpen', '1');   // the context card open, as a reader leaves it
  for (const k of Object.getOwnPropertyNames(window)) { if (k in globalThis) continue; try { Object.defineProperty(globalThis, k, { value: window[k], configurable: true, writable: true }); } catch { /* skip */ } }
  for (const k of ['window', 'document', 'navigator', 'localStorage', 'sessionStorage']) Object.defineProperty(globalThis, k, { value: k === 'window' ? window : window[k], configurable: true, writable: true });
  class Obs { observe() {} unobserve() {} disconnect() {} takeRecords() { return []; } }
  for (const k of ['IntersectionObserver', 'ResizeObserver']) { window[k] = window[k] || Obs; globalThis[k] = window[k]; }
  window.scrollTo = () => {}; window.matchMedia = window.matchMedia || (() => ({ matches: false, addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {} }));
  const errs = []; const ce = console.error; console.error = (...a) => errs.push(a.map(String).join(' ').slice(0, 200));
  let text = ''; let hrefs = [];
  try {
    const mod = await import(join(OUT, bundle) + '?d=' + iso + service + (local ? JSON.stringify(local) : ''));
    mod.mount(window.document.getElementById('root'));
    // `pick`: choose the n-th service in the chooser, as a reader would, once it is drawn.
    if (pick != null) { for (let i = 0; i < 40; i++) { await sleep(100); const r = window.document.querySelectorAll('input[name="serviceSelector"]'); if (r.length > pick) { r[pick].click(); break; } } }
    for (let i = 0; i < 40; i++) { await sleep(100); text = window.document.body.textContent; if (must.every((m) => text.includes(m))) break; }
    hrefs = [...window.document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href'));
  } catch (e) { errs.push('THREW ' + (e.stack || e).toString().slice(0, 400)); }
  console.error = ce;
  const miss = must.filter((m) => !text.includes(m)); const extra = mustNot.filter((m) => text.includes(m));
  // `links`: [a pattern some link must match, a pattern no link may match].
  if (links) { if (!hrefs.some((h) => links[0].test(h))) miss.push('link ' + links[0]); if (hrefs.some((h) => links[1].test(h))) extra.push('link ' + links[1]); }
  if (process.env.DUMP) { const re = new RegExp(process.env.DUMP, 'g'); let m, n = 0; while ((m = re.exec(text)) && n++ < 12) console.log('    …' + text.slice(Math.max(0, m.index - 90), m.index + 130) + '…'); console.log('    links:', hrefs.filter((h) => /oca=|#/.test(h)).slice(0, 12).join('  ')); }
  if (process.env.SHOW) for (const m of extra) { const i = text.indexOf(m); console.log('    …' + text.slice(Math.max(0, i - 160), i + 120) + '…'); }
  const fatal = errs.filter((e) => /THREW|Error boundary|Something went wrong|is not defined|Cannot read/.test(e));
  if (miss.length || extra.length || fatal.length) { bad++; console.log(`FAIL ${iso} ${service}: missing ${JSON.stringify(miss)} unexpected ${JSON.stringify(extra)}`); fatal.slice(0, 3).forEach((e) => console.log('   ', e)); console.log('    page text length', text.length, '|', text.replace(/\s+/g, ' ').slice(0, 300)); }
  else console.log(`ok   ${iso} ${service}: ${must.join(' | ')}`);
  window.close();
}
rmSync(TMP, { recursive: true, force: true }); rmSync(OUT, { recursive: true, force: true });
console.log(bad ? `${bad} case(s) failed` : 'Hours mount: OK');
process.exit(bad ? 1 : 0);
