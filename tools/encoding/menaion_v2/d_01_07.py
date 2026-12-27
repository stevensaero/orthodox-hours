# 01-07.pdf — SYNAXIS OF THE HOLY, GLORIOUS PROPHET, FORERUNNER JOHN THE BAPTIST. The second
# day of Theophany. Vespers with the Entrance and the Great Prokeimenon; both canons of the
# feast with the canon of the forerunner; an Ode IX of refrains; a Great Doxology.
# ODS vol. III: ods3-0107-wkd (pp. 140-142) and ods3-0107-sun (pp. 137-140), "a doxology-rank
# service". Boundaries read off the extracted page, 27 Dec 2026.
from daily_lib import Src, same

FE, FR = 'feast', 'John the Forerunner'

def build():
    s = Src('01-07')
    t, r = s.t, s.r
    s.mark(4, 110, 118, 662, 667)
    s.mark(149, 201, 266, 322, 370, 425, 481, 537)
    marks = {'Canon I of the feast': [202, 267, 323, 371, 426, 482, 538],
             'Canon II of the feast': [213, 286, 335, 383, 444, 500, 566],
             'Canon of the holy forerunner': [226, 302, 348, 398, 459, 514, 585]}
    for text, ns in marks.items():
        for n in ns:
            assert s.raw(n).rstrip(':') == text, (n, s.raw(n))     # p6 prints "Canon I of the feast:" with a colon
        s.mark(*ns)
    s.mark(150, 151, 165, 166, 178, 179)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')
    def lead(a, b, d, pre, lab, **k):
        return t(a, b, d, pre=pre, label=lab, **k)

    gp = t(53, 54, 'Great Prokeimenon', pre='The Great Prokeimenon, in Tone VII: ', tone=7, label='plain')
    vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'great_prokeimenon',
                  'great_prokeimenon_closing_rubric',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer', 'troparia'],
        'rubric': r(5, 6, 'Except on Saturday, no chanting of the Psalter'),
        # "6 Stichera: 3 for the feast, in Tone II" and "3 Stichera of the holy forerunner, in Tone I".
        'lic_rubric': r(7, 7, 'LIC rubric'),
        'lic': s.seq(8, [11, 16, 21], 'LIC (feast)', label='plain', first={'tone': 2}, saint=FE)
               + s.seq(24, [28, 33, 38], 'LIC (forerunner)', sl=22, sm=23, label='plain', first={'tone': 1}, saint=FR),
        'lic_glory': t(41, 44, 'LIC Glory', sl=40, saint=FR),
        # "Both now ..., of the feast, in the same tone": Tone VI.
        'lic_closer': t(46, 51, 'LIC Both now', sl=45, type='of_the_feast', saint=FE, tone=6),
        # Printed "Entrance with the censor:".
        'entrance_rubric': r(52, 52, 'Entrance with the censer'),
        'great_prokeimenon': [
            gp,
            verse(55, 56, 'Great Prokeimenon verse 1'),
            verse(57, 57, 'Great Prokeimenon verse 2'),
            verse(58, 59, 'Great Prokeimenon verse 3'),
        ],
        'great_prokeimenon_closing_rubric': r(60, 61, 'And again: Our God is in heaven; then, the litanies'),
        # "these Stichera, in Tone VI".
        'aposticha_rubric': r(62, 62, 'Aposticha rubric'),
        'aposticha': [
            plain(64, 68, 'Aposticha 1', sm=63, tone=6, saint=FE),
            verse(69, 69, 'Aposticha verse 1'),
            plain(70, 74, 'Aposticha 2', sm=63, saint=FE),
            verse(75, 76, 'Aposticha verse 2'),
            plain(78, 81, 'Aposticha 3', sm=63, saint=FE),
        ],
        'aposticha_glory': t(83, 88, 'Aposticha Glory', sl=82, saint=FR, composer='Byzantius'),
        'aposticha_closer': t(90, 95, 'Aposticha Both now', sl=89, type='of_the_feast', saint=FE),
        'troparia': [
            t(97, 103, 'Troparion of the holy forerunner at Vespers', sl=96, label='plain', saint=FR),
            t(105, 109, 'Troparion of the feast at Vespers', sl=104, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
    }

    # AT COMPLINE and AT NOCTURNES: rubrics alone (the kontakion of the forerunner is named by
    # its first words). The heading "AT NOCTURNES" stands inside the run.
    compline = {
        'order': ['closing_rubric'],
        'closing_rubric': r(111, 116, 'At Compline: the Kontakion of the forerunner. At Nocturnes: the Kontakia'),
    }

    MAG = 'Refrain: Magnify, O my soul, the most pure Virgin Theotokos, who is more'
    for a in (539, 748):
        assert s.raw(a) == MAG, (a, s.raw(a))
    # ODE IX. Canon I: the troparion "O David, come thou in spirit" is printed TWICE, under two
    # refrains; stored as printed.
    ode9_c1 = {
        'preface': s.mix([('rub', 535, 536), ('ref', 539, 540)], 'Ode 9 preface'),
        'irmos': t(541, 545, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('ref', 546, 546), ('t', 547, 549), ('ref', 550, 550), ('t', 552, 554),
                        ('ref', 555, 555), ('t', 556, 559), ('ref', 560, 561), ('t', 562, 565)], 'Ode 9 Canon I'),
    }
    assert same(ode9_c1['items'][1], ode9_c1['items'][3]), 'Ode IX: the troparion printed twice differs'
    ode9_c2 = {
        'preface': s.mix([('rub', 567, 567), ('ref', 568, 569)], 'Ode 9 Canon II preface'),
        'irmos': t(570, 573, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 574, 574), ('ref', 575, 575), ('t', 576, 579), ('ref', 580, 580), ('t', 581, 584)],
                       'Ode 9 Canon II'),
    }
    ode9_fr = {
        'irmos': t(586, 588, 'Ode 9 irmos', pre='Irmos: '),
        # "Refrain for each of the Troparia of this canon: Magnify, O my soul, the forerunner
        # who is greatest among the prophets." The rubric holds the refrain; stored as printed.
        'items': s.mix([('rub', 589, 590), ('t', 592, 594), ('t', 595, 597), ('t', 598, 600)], 'Ode 9 Forerunner') + [
            lead(601, 602, 'Then the first refrain', 'Then the first refrain: ', 'refrain'),
        ] + s.mix([('theot', 603, 605)], 'Ode 9 Forerunner'),
        'katavasia_rubric': r(606, 607, 'Both choirs together: the refrain of the feast and the Irmoi of Canons I and II; a prostration'),
    }
    ode1_fr = s.ode(1, (180, 182), [185, 188, 191, 194, 198])
    ode1_fr['katavasia_rubric'] = r(199, 200, 'Katavasia: the Irmoi of both canons of the feast, by the two choirs')

    matins = {
        'order': ['troparia', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer', 'praises_rubric', 'praises', 'praises_glory',
                  'praises_closer', 'great_doxology_rubric', 'dismissal_troparia', 'closing_rubric', 'hours_rubric'],
        'troparia': [
            t(120, 124, 'Troparion of the feast at God is the Lord', sl=119, label='of_the_feast', saint=FE),
            t(126, 132, 'Troparion of the holy forerunner at God is the Lord', sl=125, label='glory', saint=FR),
            rub(133, 133, 'Both now, that of the feast (Once)'),
        ],
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(136, 139, 'Sessional 1', sl=134, sm=135, label='plain', saint=FE),
            t(140, 140, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(143, 145, 'Sessional 2', sl=141, sm=142, label='plain', saint=FE),
            t(146, 146, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(147, 148, 'Canon I with 6 Troparia, Canon II with 4, the forerunner\'s with 4'),
        'canons': [
            {'title': s.raw(150, 151), 'composer': 'Cosmas the Monk', 'tone': 2,
             'acrostic': 'Baptism is the cleansing of mortals’ sins',
             'odes': {
                 1: s.ode(1, (152, 154), [158, 161, 164]),
                 3: s.ode(3, (203, 206), [209, 212]),
                 4: s.ode(4, (268, 272), [277, 281, 285]),
                 5: s.ode(5, (324, 327), [331, 334]),
                 6: s.ode(6, (372, 375), [379, 382]),
                 7: s.ode(7, (427, 430), [435, 439, 443]),
                 8: s.ode(8, (483, 487), [491, 495, 499]),
                 9: ode9_c1,
             }},
            {'title': s.raw(165, 166), 'composer': 'John of Damascus', 'tone': 2,
             'odes': {
                 1: s.ode(1, (167, 169), [173, 177]),
                 3: s.ode(3, (214, 217), [221, 225]),
                 4: s.ode(4, (287, 290), [293, 297, 301]),
                 5: s.ode(5, (336, 339), [343, 347]),
                 6: s.ode(6, (384, 388), [392, 397]),
                 7: s.ode(7, (445, 447), [451, 454, 458]),
                 8: s.ode(8, (501, 504), [508, 512]),
                 9: ode9_c2,
             }},
            {'title': s.raw(178, 179), 'composer': 'Theophanes', 'tone': 2,
             'acrostic': 'O Baptist of Christ, accept my praise',
             'odes': {
                 1: ode1_fr,
                 3: s.ode(3, (227, 230), [233, 237, 240, 243]),
                 4: s.ode(4, (303, 305), [308, 311, 315, 318, 321]),
                 5: s.ode(5, (349, 351), [356, 360, 363, 366, 369]),
                 6: s.ode(6, (399, 400), [402, 405, 408, 411]),
                 7: s.ode(7, (460, 464), [468, 471, 476, 480]),
                 8: s.ode(8, (515, 517), [520, 524, 527, 530, 534]),
                 9: ode9_fr,
             }},
        ],
        # After Ode III the kontakion and ikos of the FEAST and a sessional hymn; after Ode VI
        # the kontakion and ikos of the forerunner.
        'kontakia_ode3': [
            t(245, 247, 'Kontakion of the feast (after Ode III)', sl=244, label='plain', saint=FE),
            t(248, 255, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(258, 264, 'Ode III sessional of the feast', sl=256, sm=257, label='plain', saint=FE),
            t(265, 265, 'Ode III sessional repeat device', device=False, label=['glory', 'both_now']),
        ],
        'kontakia_ode6': [
            t(413, 417, 'Kontakion of the holy forerunner (after Ode VI)', sl=412, label='plain', saint=FR),
            t(418, 424, 'Ikos of the holy forerunner', pre='Ikos: ', label='plain', saint=FR),
        ],
        'exapostilarion': t(610, 612, 'Exapostilarion of the holy forerunner', sl=608, sm=609, label='plain', saint=FR),
        'exapostilarion_closer': t(614, 616, 'Exapostilarion of the feast', sl=613, type='of_the_feast', saint=FE,
                                   label=['glory', 'both_now', 'of_the_feast']),
        # "4 Stichera of the feast, in Tone IV".
        'praises_rubric': r(617, 617, 'Praises rubric'),
        'praises': s.seq(618, [619, 621, 624, 630], 'Praises', label='plain', first={'tone': 4}, saint=FE),
        'praises_glory': t(633, 640, 'Praises Glory', sl=632, saint=FR),
        'praises_closer': t(642, 646, 'Praises Both now', sl=641, type='of_the_feast', saint=FE, composer='Anatolius'),
        # "Great Doxology. After the Trisagion, the Troparion of the forerunner, in Tone II:"
        'great_doxology_rubric': r(647, 647, 'Great Doxology; after the Trisagion, the Troparion of the forerunner'),
        'dismissal_troparia': [
            t(648, 654, 'Troparion of the holy forerunner after the Great Doxology', label='plain', saint=FR, tone=2),
            t(656, 660, 'Troparion of the feast after the Great Doxology', sl=655, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
        'closing_rubric': r(661, 661, 'Litanies; dismissal; First Hour'),
        # Printed under "AT THE FIRST HOUR".
        'hours_rubric': r(663, 665, 'At the First Hour: the Troparia; the Kontakion of the feast'),
    }

    lit_c1 = matins['canons'][0]['odes'][3]['items']
    fr6 = matins['canons'][2]['odes'][6]['items']
    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'entrance_clause_rubric',
                  'entrance_clause', 'entrance_clause_note',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion', 'communion_verses'],
        # "8 Troparia: 4 from ODE III of the canons of the feast; and 4 from ODE VI of the
        # canon of the forerunner": two of the feast, each Twice, then four of the forerunner.
        'beatitudes_rubric': r(668, 669, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 670, 672), ('t', 673, 675), ('t', 676, 677), ('t', 678, 680), ('t', 681, 683),
                             ('theot', 684, 686)], 'Beatitude'),
        'troparia': [
            t(688, 692, 'Troparion of the feast at Liturgy', sl=687, label='of_the_feast', saint=FE),
            t(694, 700, 'Troparion of the holy forerunner at Liturgy', sl=693, label='plain', saint=FR),
        ],
        # Each kontakion's label line stands above it, and "Glory ...," / "Both now ...," opens its text line.
        'kontakia': [
            lead(702, 706, 'Kontakion of the holy forerunner at Liturgy', 'Glory ..., ', 'glory', saint=FR, tone=6),
            lead(709, 711, 'Kontakion of the feast at Liturgy', 'Both now ..., ', ['both_now', 'of_the_feast'], saint=FE, tone=4),
        ],
        # Printed AFTER the kontakia: "At the Entrance: O Son of God, Who wast baptized in the
        # Jordan ... And thus do we chant until the leave-taking of the feast."
        'entrance_clause_rubric': r(712, 712, 'At the Entrance'),
        'entrance_clause': t(713, 714, 'The Entrance verse of the afterfeast'),
        'entrance_clause_note': r(715, 715, 'Thus until the leave-taking of the feast'),
        'prokeimenon': t(716, 717, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone VII: ', tone=7, saint=FR),
        'prokeimenon_verse': verse(718, 718, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(719, 731, 'Epistle', 'READING FROM THE ACTS OF THE APOSTLES,', '§ 42 (ACTS 19: 1-8)',
                             {'book': 'Acts', 'chapter': 19, 'verses': '1-8', 'pericope_number': 42}),
        'alleluia': t(732, 733, 'Alleluia', pre='Alleluia, in Tone V: ', tone=5, saint=FR),
        'alleluia_verse': verse(734, 735, 'Alleluia verse'),
        'gospel': s.reading(736, 745, 'Gospel', 'GOSPEL ACCORDING TO JOHN,', '§3 (1:29-34)',
                            {'book': 'John', 'chapter': 1, 'verses': '29-34', 'pericope_number': 3}),
        'megalynarion_rubric': r(747, 747, 'Instead of "It is truly meet": the Refrain and Irmos of Ode IX'),
        'megalynarion_refrain': t(748, 749, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        'megalynarion': t(750, 754, 'Irmos of Ode IX of Canon I, at Liturgy', pre='Irmos: '),
        'communion_verses': [
            t(755, 756, 'Communion Verse of the feast', pre='Communion Verse: ', label='of_the_feast', saint=FE),
            t(757, 758, 'Communion Verse of the forerunner', pre='Communion Verse II: ', label='plain', saint=FR),
        ],
    }
    s.mark(701, 708)
    assert s.raw(701) == 'Kontakion of the holy forerunner, in Tone VI:' and s.raw(708) == 'Kontakion of the feast, in Tone IV:'
    assert same(liturgy['megalynarion'], ode9_c1['irmos']), 'Liturgy irmos differs from Ode IX'
    assert same(liturgy['beatitudes'][0], lit_c1[0]) and same(liturgy['beatitudes'][1], lit_c1[1]), 'Beatitudes differ from Ode III of Canon I'
    for i in range(4):
        assert same(liturgy['beatitudes'][2 + i], fr6[i]), ('Beatitude differs from Ode VI of the forerunner', i)
    # The troparion of the forerunner is printed "wast deemed worthy" at Vespers and at "God is
    # the Lord", and "wast counted worthy" (with one asterisk fewer) after the Great Doxology and
    # at Liturgy; each site is stored as printed.
    assert same(vespers['troparia'][0], matins['troparia'][1]) and same(matins['dismissal_troparia'][0], liturgy['troparia'][1])
    assert not same(vespers['troparia'][0], liturgy['troparia'][1]) and 'counted worthy' in liturgy['troparia'][1]['text'] and 'deemed worthy' in vespers['troparia'][0]['text']
    assert same(vespers['troparia'][1], matins['troparia'][0], matins['dismissal_troparia'][1], liturgy['troparia'][0]), 'troparion of the feast: sites diverge'
    assert same(matins['kontakia_ode6'][0], liturgy['kontakia'][0]), 'kontakion of the forerunner: sites diverge'
    assert same(matins['kontakia_ode3'][0], liturgy['kontakia'][1]), 'kontakion of the feast: sites diverge'

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'theophany',
        'name': 'the holy, glorious Prophet, Forerunner John the Baptist',
        'title': s.node(s.raw(3), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'doxology',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE SECOND DAY OF THEOPHANY: the Synaxis of the Forerunner. RANK: ODS vol. III prints "a '
                 'doxology-rank service" for 7 January (ods3-0107-wkd pp. 140-142, ods3-0107-sun pp. 137-140): '
                 'decisive; in the afterfeast, section 2G1. Items are tagged `feast` or for the forerunner. Vespers: '
                 '3 stichera of the feast and 3 of the forerunner, the Entrance (printed "with the censor") and the '
                 'Great Prokeimenon "Our God is in heaven and on earth", the aposticha of the feast with the '
                 'forerunner\'s doxasticon by Byzantius, the troparion of the forerunner and of the feast. "AT '
                 'COMPLINE" and "AT NOCTURNES" are two rubrics, stored as `compline.closing_rubric`. Matins: both '
                 'canons of the feast and the canon of the forerunner (Theophanes, Tone II); the kontakion and ikos '
                 'of the feast after Ode III, of the forerunner after Ode VI; at Ode IX no Magnificat but the '
                 'refrains: in Canon I the troparion "O David, come thou in spirit" is printed twice, under two '
                 'refrains; the forerunner\'s canon has one refrain, given inside its rubric; the Great Doxology, '
                 'then the troparion of the forerunner and of the feast (the forerunner\'s troparion reads "deemed worthy" at Vespers and "God is the Lord" and "counted worthy" after the Doxology and at Liturgy; each site kept). "AT THE FIRST HOUR" is stored as '
                 '`matins.hours_rubric`. At Liturgy: 8 Beatitude troparia (two of Ode III of Canon I, each Twice, '
                 'and four of Ode VI of the forerunner; ODS vol. III takes two from each canon of the feast); the '
                 'troparia and kontakia; then, printed after them, "At the Entrance: O Son of God, Who wast '
                 'baptized in the Jordan ... thus do we chant until the leave-taking of the feast", stored as '
                 '`entrance_clause`; in place of "It is truly meet" the refrain and the irmos of Canon I (Q-0024); '
                 'two communion verses.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
