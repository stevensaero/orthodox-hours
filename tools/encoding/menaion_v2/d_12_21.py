# 12-21.pdf — FOREFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF OUR FATHER AMONG
# THE SAINTS PETER, METROPOLITAN OF KIEV & ALL RUSSIA (25 pages). Items are tagged
# `saint` (the forefeast, or the hierarch). Little Vespers; Great Vespers with three
# lessons, a Litiya and the blessing of the loaves; Polyeleos with a Magnification;
# THREE canons (the forefeast's and two of the hierarch), interleaved in print, stored
# whole; Great Doxology. Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, PE = 'forefeast', 'Peter of Kiev'

def build():
    s = Src('12-21')
    t, r = s.t, s.r
    s.mark(6, 57, 257, 856)
    s.mark(336, 386, 457, 505, 551, 620, 665, 718)
    fe_labels = [387, 458, 506, 552, 621, 666, 719]
    c1_labels = [399, 470, 517, 564, 633, 679, 734]
    c2_labels = [416, 484, 533, 582, 651, 699, 754]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    for n in c1_labels:
        assert s.raw(n) == 'Canon I of the holy hierarch', (n, s.raw(n))
    for n in c2_labels:
        assert s.raw(n) == 'Canon II of the holy hierarch', (n, s.raw(n))
    s.mark(*fe_labels, *c1_labels, *c2_labels)
    s.mark(334, 350, 366)

    pe_sites = [t(46, 49, 'a'), t(242, 245, 'b'), t(265, 268, 'c'), t(845, 848, 'd'), t(887, 890, 'e')]
    fe_sites = [t(51, 55, 'a'), t(247, 251, 'b'), t(259, 263, 'c'), t(850, 854, 'd'), t(881, 885, 'e')]
    for x in pe_sites + fe_sites:
        x.pop('repeat', None)
    assert same(*pe_sites), 'troparion of the hierarch: sites diverge'
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(604, 607, 'a'), t(893, 896, 'b')), 'kontakion of the hierarch: sites diverge'
    assert same(t(437, 439, 'a'), t(898, 900, 'b')), 'kontakion of the forefeast: sites diverge'

    # p1: the label of the Little Vespers aposticha closer is printed "Noth now".
    assert s.raw(42) == 'Glory ..., Noth now ..., in the same melody:', s.raw(42)
    little_vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_closer', 'troparia'],
        'lic_rubric': r(7, 7, 'Little Vespers LIC rubric'),
        'lic': s.seq(9, [12, 16, 20], 'Little Vespers LIC', sm=8, first={'tone': 1}, saint=PE),
        'lic_glory': t(22, 24, 'Little Vespers LIC Glory', sl=21, saint=PE),
        # "in the same tone": the tone of the Glory before it (Tone VI).
        'lic_closer': t(26, 29, 'Little Vespers LIC Both now, of the forefeast', sl=25, type='of_the_feast',
                        saint=FE, tone=6),
        'aposticha_rubric': r(30, 30, 'Little Vespers Aposticha rubric'),
        'aposticha': [
            t(32, 33, 'Little Vespers Aposticha 1', sm=31, label='plain', tone=2, saint=PE),
            t(34, 35, 'Little Vespers Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(36, 37, 'Little Vespers Aposticha 2', sm=31, label='plain', saint=PE),
            t(38, 38, 'Little Vespers Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(40, 41, 'Little Vespers Aposticha 3', sm=31, label='plain', saint=PE),
        ],
        # "in the same melody": Tone II. The hymn is of the forefeast ("O house of Ephratha").
        'aposticha_closer': t(43, 44, 'Little Vespers Aposticha Glory/Both now', sl=42, type='of_the_feast',
                              saint=FE, tone=2),
        'troparia': [
            t(46, 49, 'Troparion of the holy hierarch', sl=45, label='plain', saint=PE),
            # "in the same tone": Tone IV.
            t(51, 55, 'Troparion of the forefeast', sl=50, label=['glory', 'both_now', 'of_the_feast'], saint=FE, tone=4),
        ],
    }

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'readings',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer',
                  'troparion_rubric', 'troparia', 'closing_rubric'],
        'rubric': r(58, 58, 'Blessed is the man'),
        # "8 Stichera: 3 of the forefeast, in Tone IV:" then "And 5 Stichera of the holy
        # hierarch, in Tone II" (three printed, the first two Twice).
        'lic_rubric': r(59, 59, 'LIC rubric'),
        'lic': s.seq(61, [64, 69, 73], 'LIC', sm=60, label='plain', first={'tone': 4}, saint=FE) + [
            t(76, 80, 'LIC 4', sl=74, sm=75, saint=PE),
            t(81, 85, 'LIC 5', sm=75, saint=PE),
            t(86, 90, 'LIC 6', sm=75, label='plain', saint=PE),
        ],
        'lic_glory': t(92, 97, 'LIC Glory', sl=91, saint=PE),
        'lic_closer': t(100, 103, 'LIC Both now, of the forefeast', sl=99, type='of_the_feast', saint=FE),
        'entrance_rubric': r(104, 104, 'Entrance. Prokeimenon of the day. Three lessons'),
        'readings': [
            s.reading_id(105, 123, 'Lesson 1', {'book': 'Proverbs', 'chapter': 10, 'verses': '10:7, 3:13-16, 8:6'},
                'Headed "A READING FROM PROVERBS", no reference printed. Opens "The memory of the just is praised" '
                '(Proverbs 10:7) and moves to "Blessed is the man who hath found wisdom" (3:13): the composite '
                'hierarch lesson, as 11-14A, 12-06 and 12-10A Lesson 1, in another translation. Identified by '
                'correspondence; the span is NOT settled. Confirm against the page.'),
            s.reading_id(124, 144, 'Lesson 2', {'book': 'Wisdom of Solomon', 'chapter': 4, 'verses': '4:7-5:7'},
                'Headed "A READING FROM THE WISDOM OF SOLOMON", no reference printed. Opens "Though the righteous be '
                'prevented with death" (Wisdom 4:7) and runs on into chapter 5, closing "the way of the Lord, we '
                'have not known it" (5:7). Identified by its opening and closing words; whether verses are omitted '
                'within is NOT settled. Confirm against the page.'),
            s.reading_id(145, 176, 'Lesson 3', {'book': 'Proverbs', 'chapter': 10, 'verses': '10:31-32'},
                'Headed "A READING FROM THE WISDOM OF SOLOMON", no reference printed. Opens "The mouth of the '
                'righteous droppeth wisdom" (Proverbs 10:31) and runs on into the Wisdom of Solomon: the long '
                'composite form of the hierarch lesson, as 12-10A Lesson 2. The citation names its opening verses '
                'only; the span is NOT settled. Confirm against the page.'),
        ],
        # "At Litiya, the Sticheron of the temple, and these of the holy hierarch:"
        'litiya_rubric': r(178, 178, 'Litiya rubric'),
        'litiya': [
            t(179, 185, 'Litiya 1', pre='In Tone IV: ', tone=4, label='plain', saint=PE),
            t(186, 191, 'Litiya 2', pre='In Tone VI: ', tone=6, label='plain', saint=PE),
            t(192, 196, 'Litiya 3', label='plain', saint=PE),
        ],
        'litiya_glory': t(198, 200, 'Litiya Glory', sl=197, saint=PE),
        'litiya_closer': t(202, 206, 'Litiya Both now, of the forefeast', sl=201, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(207, 207, 'Aposticha rubric'),
        'aposticha': [
            t(209, 212, 'Aposticha 1', sm=208, label='plain', tone=1, saint=FE),
            t(213, 214, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(216, 219, 'Aposticha 2', sm=208, label='plain', saint=FE),
            t(220, 221, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(222, 225, 'Aposticha 3', sm=208, label='plain', saint=FE),
        ],
        'aposticha_glory': t(227, 233, 'Aposticha Glory', sl=226, saint=PE),
        'aposticha_closer': t(235, 239, 'Aposticha Both now, of the forefeast', sl=234, type='of_the_feast', saint=FE),
        'troparion_rubric': r(240, 240, 'After the blessing of the loaves'),
        'troparia': [
            t(242, 245, 'Troparion of the holy hierarch', sl=241, saint=PE),
            # "in the same tone": Tone IV. Printed "(Once)".
            t(247, 251, 'Troparion of the forefeast', sl=246, label='of_the_feast', saint=FE, tone=4),
        ],
        # "Be it known that when the service of the martyr Juliana is celebrated ...": her
        # canon is chanted at Compline with the Triodion, her stichera appended.
        'closing_rubric': r(253, 255, 'Be it known: the Martyr Juliana'),
    }

    mr, mt = s.split_inline(290, 291, 'magnification rubric', 'Magnification')
    canon_fe = {'title': s.raw(334), 'composer': 'Joseph', 'tone': 4,
                'odes': {
                    1: s.ode(1, (337, 340), [343, 346, 349]),
                    3: s.ode(3, (388, 390), [393, 395, 398]),
                    4: s.ode(4, (459, 461), [463, 466, 469]),
                    5: s.ode(5, (507, 509), [511, 514, 516]),
                    6: s.ode(6, (553, 555), [558, 561, 563]),
                    7: s.ode(7, (622, 624), [627, 629, 632]),
                    8: s.ode(8, (667, 669), [672, 675, 678]),
                    9: s.ode(9, (720, 723), [727, 730, 733]),
                }}
    canon1 = {'title': s.raw(350), 'tone': 8,
              'odes': {
                  1: s.ode(1, (351, 353), [356, 359, 362, 365]),
                  3: s.ode(3, (400, 402), [405, 408, 411, 415]),
                  4: s.ode(4, (471, 472), [475, 477, 480, 483]),
                  5: s.ode(5, (518, 521), [523, 526, 528, 532]),
                  6: s.ode(6, (565, 567), [571, 574, 577, 581]),
                  7: s.ode(7, (634, 636), [639, 642, 646, 650]),
                  8: s.ode(8, (680, 682), [687, 690, 694, 698]),
                  9: s.ode(9, (735, 738), [742, 745, 749, 753]),
              }}
    canon2 = {'title': s.raw(366), 'tone': 1,
              'odes': {
                  1: s.ode(1, (367, 369), [372, 376, 380, 384]),
                  3: s.ode(3, (417, 420), [424, 427, 430, 434]),
                  4: s.ode(4, (485, 489), [494, 497, 501, 504]),
                  5: s.ode(5, (534, 537), [540, 543, 546, 550]),
                  6: s.ode(6, (583, 586), [590, 593, 597, 601]),
                  7: s.ode(7, (652, 656), [659, 661, 664]),
                  8: s.ode(8, (700, 704), [707, 710, 713, 717]),
                  9: s.ode(9, (755, 757), [760, 763, 767, 771]),
              }}
    canon2['odes'][1]['katavasia_rubric'] = r(385, 385, 'Katavasia according to the Typicon')

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel', 'psalm50_sticheron',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_glory', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer', 'great_doxology_rubric',
                  'dismissal_troparia'],
        # "On God is the Lord, the Troparion of the forefeast, in Tone IV:" is the rubric
        # and the label of the first troparion.
        'god_is_lord_rubric': r(258, 258, 'God is the Lord rubric'),
        'troparia': [
            t(259, 263, 'Troparion of the forefeast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(258).rstrip(':')),
            t(265, 268, 'Troparion of the holy hierarch at God is the Lord', sl=264, label='glory', saint=PE),
        ],
        'troparia_closing_rubric': r(269, 269, 'Both now, that of the forefeast'),
        'sessional_1': [
            t(272, 274, 'Sessional 1', sl=270, sm=271, label='plain', saint=PE),
            # "in the same melody": Tone I.
            t(276, 279, 'Sessional 1, of the forefeast', sl=275, type='of_the_feast', saint=FE, tone=1,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'sessional_2': [
            t(282, 285, 'Sessional 2', sl=280, sm=281, label='plain', saint=PE),
            t(287, 289, 'Sessional 2, of the forefeast', sl=286, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(292, 292, 'Selected Psalm verse'),
        'megalynarion_verse': t(293, 293, 'Selected Psalm verse', pre='A: ', label='refrain'),
        'megalynarion_closing_rubric': r(294, 294, 'after the selected verses'),
        'sessional_polyeleos': [
            t(298, 302, 'Polyeleos sessional', sl=296, sm=297, label='plain', saint=PE),
            # "in the same melody": Tone V.
            t(304, 307, 'Polyeleos sessional, of the forefeast', sl=303, type='of_the_feast', saint=FE, tone=5,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'anabathmoi_rubric': r(308, 308, 'Song of Ascents rubric'),
        'prokeimenon': t(309, 310, 'Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': t(311, 311, 'Prokeimenon verse', pre='Verse: ', label='refrain'),
        'gospel_rubric': r(312, 312, 'Let every breath'),
        'gospel': s.reading(313, 324, 'Matins Gospel', 'GOSPEL ACCORDING TO ST. JOHN,', '§ 35, (JN. 10: 1-8)',
                            {'book': 'John', 'chapter': 10, 'verses': '1-8', 'pericope_number': 35}),
        'psalm50_sticheron': t(326, 331, 'After Psalm 50 sticheron', sl=325, saint=PE),
        'canon_rubric': r(332, 333, 'Canon rubric'),
        'canons': [canon_fe, canon1, canon2],
        # After Ode III the kontakion and ikos of the forefeast, then the sessional hymns;
        # after Ode VI the kontakion and ikos of the hierarch.
        'kontakia_ode3': [
            t(437, 439, 'Kontakion of the forefeast (after Ode III)', sl=435, sm=436, label='plain', saint=FE),
            t(440, 445, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(448, 450, 'Ode III sessional', sl=446, sm=447, label='plain', saint=PE),
            # Printed "Both now ...," with no Glory; "in the same melody": Tone IV.
            t(453, 456, 'Ode III sessional, of the forefeast', sl=452, type='of_the_feast', saint=FE, tone=4,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(604, 607, 'Kontakion of the holy hierarch (after Ode VI)', sl=602, sm=603, label='plain', saint=PE),
            t(609, 619, 'Ikos of the holy hierarch', pre='Ikos: ', label='plain', saint=PE),
        ],
        'exapostilarion': t(774, 776, 'Exapostilarion of the forefeast', sl=772, sm=773, label='plain', saint=FE),
        'exapostilarion_glory': t(779, 782, 'Exapostilarion of the holy hierarch, at Glory', sl=777, sm=778, saint=PE),
        'exapostilarion_closer': t(784, 786, 'Another Exapostilarion of the forefeast, at Both now', sl=783,
                                   type='of_the_feast', saint=FE),
        # "8 Stichera: 4 of the forefeast in Tone VI:" then "And 4 Stichera of the holy
        # hierarch, in Tone VIII:" (three printed, the first Twice, with two verses).
        'praises_rubric': r(787, 787, 'Praises rubric'),
        'praises': s.seq(789, [792, 796, 800, 806], 'Praises (forefeast)', sm=788, label='plain',
                         first={'tone': 6}, saint=FE) + [
            t(809, 813, 'Praises 5', sl=807, sm=808, saint=PE),
            t(814, 815, 'Praises verse 1', pre='Verse: ', label='refrain'),
            t(816, 820, 'Praises 6', sm=808, label='plain', saint=PE),
            t(821, 822, 'Praises verse 2', pre='Verse: ', label='refrain'),
            t(823, 827, 'Praises 7', sm=808, label='plain', saint=PE),
        ],
        'praises_glory': t(829, 835, 'Praises Glory', sl=828, saint=PE),
        'praises_closer': t(839, 842, 'Praises Both now', sl=837, sm=838, type='of_the_feast', saint=FE),
        'great_doxology_rubric': r(843, 843, 'Great Doxology. Troparia. Litanies. Dismissal. First Hour.'),
        'dismissal_troparia': [
            t(845, 848, 'Troparion of the holy hierarch, after the Doxology', sl=844, label='plain', saint=PE),
            t(850, 854, 'Troparion of the forefeast, after the Doxology', sl=849,
              label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(857, 858, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 859, 861), ('t', 862, 863), ('t', 864, 866), ('t', 867, 869), ('t', 870, 872),
                             ('t', 873, 875), ('theot', 876, 879)], 'Beatitude'),
        'troparia': [
            t(881, 885, 'Troparion of the forefeast at Liturgy', sl=880, label='plain', saint=FE),
            t(887, 890, 'Troparion of the holy hierarch at Liturgy', sl=886, label='plain', saint=PE),
        ],
        'kontakia': [
            t(893, 896, 'Kontakion of the holy hierarch at Liturgy', sl=892, label='glory', saint=PE),
            t(898, 900, 'Kontakion of the forefeast at Liturgy', sl=897, label='both_now', saint=FE),
        ],
        'prokeimenon': t(901, 902, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone I: '),
        'prokeimenon_verse': t(903, 903, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(904, 913, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§ 318 (HEB. 7: 26-8: 2)',
                             {'book': 'Hebrews', 'chapter': 7, 'verses': '7:26-8:2', 'pericope_number': 318}),
        'alleluia': t(914, 915, 'Alleluia', pre='Alleluia, in Tone II: '),
        'alleluia_verse': t(916, 916, 'Alleluia verse', pre='Verse: ', label='refrain'),
        'gospel': s.reading(917, 929, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§ 24 (LK. 6: 17-23)',
                            {'book': 'Luke', 'chapter': 6, 'verses': '17-23', 'pericope_number': 24}),
        'communion_verse': t(930, 931, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        # Hand-entered: how the dismissal names the day's saint. From the title lines.
        'name': 'our father among the saints Peter, Metropolitan of Kiev and all Russia',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'vigil',
        'fekula_section': '2G2',
        # The OCA's 2026 text for 21 December is of St. Juliana alone: she is first (12-21A).
        'oca_primary': False,
        'source_file': s.file,
        'note': ('The first file of 21 December in the Menaion: the forefeast with St. Peter of Kiev. THE OCA KEEPS '
                 'ST. JULIANA on this day (its 2026 service text has nothing of St. Peter), so her service (12-21A) '
                 'is first in the tool and this one is the choice. 12-21A is the '
                 'forefeast with the Martyr Juliana; this page says (p8) that when her service is kept her canon is '
                 'chanted at Compline with the Triodion. Rank by the encoding_rule_v2.md 1.1 waterfall, step 2: a '
                 'LITTLE VESPERS is printed, so Vigil; in the forefeast, Fekula 2G2. ODS vol. III has no fixed 12-21 '
                 'entry (its 20 to 23 December entries are the movable Sunday before the Nativity; not read). Lord I '
                 'have cried: 8 stichera, 3 of the forefeast and 5 of the hierarch (three printed, two marked '
                 'Twice). Three lessons, NO reference printed (identifications; spans not settled). A Litiya with '
                 'three stichera of the hierarch in Tones IV and VI. Aposticha of the forefeast. Matins: God is the '
                 'Lord with the troparion of the forefeast Twice, Glory the hierarch\'s, Both now the forefeast\'s; '
                 'THREE canons: the forefeast\'s by Joseph "with 6 Troparia, including the Irmos" (Tone IV; three '
                 'troparia printed in each ode, none marked Theotokion), and two of the hierarch (Tones VIII and I) '
                 '"with a total of 8"; "Katavasia according to the Typicon"; the kontakion and ikos of the forefeast '
                 'after Ode III, of the hierarch after Ode VI; three exapostilaria; on the Praises 4 of the forefeast '
                 'and 3 of the hierarch (the first Twice) with two verses; Great Doxology, and the two troparia '
                 'printed again after it. The label of the Little Vespers aposticha closer is printed "Noth now". At '
                 'Liturgy the rubric appoints 8 Beatitude troparia, 4 from Ode III of the forefeast canon and 4 from '
                 'Ode VI of Canon I of the hierarch; three (the first Twice), three and a Theotokion are printed.'),
        'little_vespers': little_vespers, 'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'little_vespers', 'great_vespers', 'matins', 'liturgy']
