# 01-01.pdf — THE CIRCUMCISION IN THE FLESH OF OUR LORD JESUS CHRIST. COMMEMORATION OF OUR
# FATHER AMONG THE SAINTS BASIL THE GREAT, ARCHBISHOP OF CAESAREA IN CAPPADOCIA.
#
# ONE printed service of a FEAST OF THE LORD AND A SAINT TOGETHER. Ruled by Bill, 26 Dec 2026:
# a feast day CARRYING A SAINT: `kind: 'feast'` with `carries_saint`; every hymn is tagged
# `feast` or the saint, and the feast logic honors the tags. Each printed site of a troparion
# or kontakion is stored in the list of its own service. Rank by encoding_rule_v2.md 1.1,
# step 2: the page prints a LITTLE VESPERS, so Vigil. ODS vol. III ods3-0101-wkd (pp. 114-117)
# and ods3-0101-sun state no rank. Boundaries read off the extracted page, 26 Dec 2026.
from daily_lib import Src, same

FE, SB = 'feast', 'Basil the Great'

def build():
    s = Src('01-01')
    t, r = s.t, s.r
    s.mark(6, 64, 237, 761)
    s.mark(351, 389, 441, 472, 508, 551, 594, 633)
    fe_labels = [390, 442, 473, 509, 552, 595]
    sb_labels = [398, 449, 482, 516, 563, 604]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the feast', (n, s.raw(n))
    for n in sb_labels:
        assert s.raw(n) == 'Canon of the holy hierarch', (n, s.raw(n))
    s.mark(*fe_labels, *sb_labels)
    s.mark(352, 361, 362)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')

    little_vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_closer', 'troparia'],
        # "4 Stichera of the holy hierarch, in Tone III": three printed, the first "(Twice)".
        'lic_rubric': r(7, 7, 'Little Vespers LIC rubric'),
        'lic': [
            plain(8, 12, 'Little Vespers LIC 1', tone=3, saint=SB),
            plain(13, 17, 'Little Vespers LIC 2', saint=SB),
            t(18, 24, 'Little Vespers LIC 3', pre='The composition of Byzantius: ', label='plain', composer='Byzantius', saint=SB),
        ],
        'lic_glory': t(26, 30, 'Little Vespers LIC Glory', sl=25, saint=SB),
        'lic_closer': t(32, 35, 'Little Vespers LIC Both now, of the feast', sl=31, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(36, 36, 'Little Vespers Aposticha rubric'),
        'aposticha': [
            plain(38, 39, 'Little Vespers Aposticha 1', sm=37, tone=2, saint=SB),
            verse(41, 42, 'Little Vespers Aposticha verse 1'),
            plain(43, 44, 'Little Vespers Aposticha 2', sm=37, saint=SB),
            verse(45, 46, 'Little Vespers Aposticha verse 2'),
            plain(47, 48, 'Little Vespers Aposticha 3', sm=37, saint=SB),
        ],
        # "in the same melody": Tone II.
        'aposticha_closer': t(50, 51, 'Little Vespers Aposticha Theotokion', sl=49, type='theotokion', tone=2),
        'troparia': [
            t(53, 56, 'Troparion of the holy hierarch at Little Vespers', sl=52, label='plain', saint=SB),
            t(58, 62, 'Troparion of the feast at Little Vespers', sl=57, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
    }

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'readings',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer', 'troparia'],
        'rubric': r(65, 65, 'After the Introductory Psalm, Blessed is the man'),
        # "8 Stichera: 4 of the circumcision, in Tone VIII" (two printed, each "(Twice)") and
        # "4 Stichera of the holy hierarch, in Tone IV" (three printed).
        'lic_rubric': r(66, 66, 'LIC rubric'),
        'lic': [
            plain(67, 71, 'LIC 1 (feast)', tone=8, saint=FE),
            plain(72, 77, 'LIC 2 (feast)', saint=FE),
        ] + s.seq(80, [84, 90, 96], 'LIC (holy hierarch)', sl=78, sm=79, label='plain', first={'tone': 4}, saint=SB),
        'lic_glory': t(98, 104, 'LIC Glory', sl=97, composer='Anatolius', saint=SB),
        'lic_closer': t(107, 110, 'LIC Both now, of the feast', sl=106, type='of_the_feast', saint=FE),
        'entrance_rubric': r(111, 111, 'Entrance. Prokeimenon of the day. Three Lessons'),
        # The headings print no reference. Identified by hand from the lessons' own text.
        'readings': [
            s.reading_id(112, 130, 'Lesson 1', {'book': 'Genesis', 'chapter': 17, 'verses': '17:1-7, 9-12, 14'},
                         'Heading "A READING FROM GENESIS" with no reference; identified from its text (the covenant of circumcision with Abraham). Not checked against a lectionary.'),
            s.reading_id(131, 141, 'Lesson 2', {'book': 'Proverbs', 'chapter': 8, 'verses': '8:22-30'},
                         'Heading "A READING FROM PROVERBS" with no reference; identified from its text ("The Lord made me the beginning of His ways"). Not checked against a lectionary.'),
            s.reading_id(142, 161, 'Lesson 3', {'book': 'Proverbs', 'chapter': 10, 'verses': '10:31-32, 11:1-12'},
                         'Heading "A READING FROM THE WISDOM OF SOLOMON"; the text is the composite Proverbs 10:31-11:12, as in 11-14A.pdf Lesson 2. Identified by that correspondence.'),
        ],
        # "At Litiya, the Sticheron of the temple; And these Stichera of the holy hierarch, in Tone III".
        'litiya_rubric': r(162, 163, 'At Litiya, the Sticheron of the temple, and these of the holy hierarch'),
        'litiya': [
            t(164, 168, 'Litiya 1', pre='The composition of Germanus: ', label='plain', composer='Germanus', tone=3, saint=SB),
            plain(169, 173, 'Litiya 2', saint=SB),
            t(174, 180, 'Litiya 3', pre='The composition of Byzantius: ', label='plain', composer='Byzantius', saint=SB),
        ],
        'litiya_glory': t(182, 184, 'Litiya Glory', sl=181, saint=SB),
        'litiya_closer': t(187, 190, 'Litiya Both now, of the feast', sl=186, type='of_the_feast', saint=FE),
        # "these Stichera of the holy hierarch, in Tone I"; the third is printed "in Tone II".
        'aposticha_rubric': r(191, 191, 'Aposticha rubric'),
        'aposticha': [
            t(192, 197, 'Aposticha 1', pre='The composition of Byzantius: ', label='plain', composer='Byzantius', tone=1, saint=SB),
            verse(198, 199, 'Aposticha verse 1'),
            t(200, 204, 'Aposticha 2', pre='The composition of Basil the Monk: ', label='plain', composer='Basil the Monk', saint=SB),
            verse(205, 206, 'Aposticha verse 2'),
            t(207, 211, 'Aposticha 3', pre='The composition of John the Monk, in Tone II: ', label='plain',
              composer='John the Monk', tone=2, saint=SB),
        ],
        'aposticha_glory': t(213, 216, 'Aposticha Glory', sl=212, saint=SB),
        'aposticha_closer': t(218, 223, 'Aposticha Both now, of the feast', sl=217, type='of_the_feast', saint=FE),
        # "Troparion of the feast, in the same tone": Tone I.
        'troparia': [
            t(226, 229, 'Troparion of the holy hierarch at Vespers', sl=225, label='plain', saint=SB),
            t(231, 235, 'Troparion of the feast at Vespers', sl=230, label=['glory', 'both_now', 'of_the_feast'], saint=FE, tone=1),
        ],
    }
    assert same(little_vespers['lic_closer'], great_vespers['lic'][0]), 'the Both now of Little Vespers differs from LIC 1'
    assert same(great_vespers['lic_closer'], great_vespers['lic'][0]), 'the LIC Both now differs from LIC 1'

    mr, mt = s.split_inline(286, 287, 'Polyeleos, and this magnification', 'Magnification of the holy hierarch')
    mr2, mt2 = s.split_inline(294, 296, 'This magnification is chanted', 'Magnification of the feast')

    # The canon of the feast (Stephen, Tone II) has the Irmos and two troparia in each ode; the
    # canon of the holy hierarch (John of Damascus, Tone II) the same Irmos and its troparia. After
    # each ode TWO KATAVASIAS OF THEOPHANY are printed: stored in the hierarch's ode, the first in
    # `closing`, the second as `katavasia`.
    def hier(n, irmos, ends, k1, k2, k1pre='Katavasia I: ', k2pre='Katavasia II: '):
        d = s.ode(n, irmos, ends)
        d['closing'] = [t(k1[0], k1[1], 'Ode %d Katavasia I' % n, pre=k1pre, label='plain')]
        d['katavasia'] = t(k2[0], k2[1], 'Ode %d Katavasia II' % n, pre=k2pre)
        return d

    # ODE IX: no Magnificat; refrains of the feast and of the hierarch, for two choirs.
    ode9_fe = {
        'preface': s.mix([('rub', 630, 630), ('ref', 631, 632)], 'Ode 9 preface'),
        'irmos': t(634, 636, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 637, 637), ('rub', 638, 639), ('ref', 640, 641), ('ref', 642, 643), ('ref', 644, 645),
                        ('t', 646, 648), ('t', 650, 652)], 'Ode 9, canon of the feast'),
    }
    # The canon of the hierarch prints no Irmos of its own at Ode IX (the two canons share
    # one). The Irmos printed AGAIN at the close, for both choirs, is stored as its irmos.
    ode9_sb = {
        'irmos': t(679, 681, 'Ode 9 irmos, printed again at the close', pre='Irmos: '),
        'preface': s.mix([('rub', 653, 653), ('ref', 654, 654), ('ref', 655, 655), ('ref', 656, 656)], 'Ode 9, refrains of the hierarch'),
        'items': [
            t(657, 658, 'Instead of Glory', pre='Instead of Glory ..: ', label='refrain'),
            t(659, 660, 'Instead of Both now', pre='Instead of Both now ..., ', label='refrain'),
            plain(661, 663, 'Ode 9 troparion 1', saint=SB),
            plain(664, 667, 'Ode 9 troparion 2', saint=SB),
            plain(668, 671, 'Ode 9 troparion 3', saint=SB),
            plain(672, 674, 'Ode 9 troparion 4'),
        ],
        'closing': s.mix([('rub', 675, 676)], 'Ode 9 closing') + [
            t(677, 678, 'Ode 9 closing refrain', pre='Refrain I: ', label='refrain'),
            rub(682, 682, 'After which'),
            t(683, 687, 'Ode 9 Katavasia I', pre='Katavasia I: ', label='plain'),
        ],
        'katavasia': t(689, 692, 'Ode 9 Katavasia II', pre='Katavasia II: '),
    }
    assert same(ode9_sb['irmos'], ode9_fe['irmos']), 'the Irmos printed again differs from the Irmos of Ode IX'

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'megalynarion_alternate',
                  'sessional_polyeleos', 'anabathmoi_rubric', 'prokeimenon', 'prokeimenon_verse',
                  'gospel_rubric', 'gospel', 'psalm50_sticheron', 'canon_rubric', 'canons',
                  'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'great_doxology_rubric', 'dismissal_troparia', 'closing_rubric'],
        # "On God is the Lord, the Troparion of the feast, in Tone I" (Twice); Glory, of the holy
        # hierarch; "Both now ..., that of the feast (Once)".
        'god_is_lord_rubric': r(238, 238, 'God is the Lord rubric'),
        'troparia': [
            t(239, 243, 'Troparion of the feast at God is the Lord', label='of_the_feast', saint=FE, tone=1),
            t(245, 248, 'Troparion of the holy hierarch at God is the Lord', sl=244, label='glory', saint=SB),
            rub(249, 249, 'Both now, that of the feast (Once)'),
        ],
        'sessional_1': [
            t(252, 254, 'Sessional 1', sl=250, sm=251, label='plain', saint=SB),
            t(257, 260, 'Sessional 1, Glory', sl=255, sm=256, label='glory', saint=SB),
            t(262, 265, 'Sessional 1, Both now, of the feast', sl=261, label=['both_now', 'of_the_feast'], saint=FE, tone=1),
        ],
        'sessional_2': [
            t(268, 273, 'Sessional 2', sl=266, sm=267, label='plain', saint=SB),
            t(277, 280, 'Sessional 2, Glory', sl=275, sm=276, label='glory', saint=SB),
            t(282, 285, 'Sessional 2, Both now, of the feast', sl=281, label=['both_now', 'of_the_feast'], saint=FE),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(288, 288, 'Selected Psalm verses'),
        'megalynarion_verse': [
            t(289, 289, 'Selected Psalm verse A', pre='A: ', label='refrain'),
            t(290, 291, 'Selected Psalm verse B', pre='B: ', label='refrain'),
        ],
        'megalynarion_closing_rubric': r(292, 292, 'after the selected verses'),
        # "But if the church be dedicated to the Circumcision of the Lord": another magnification.
        'megalynarion_alternate': [
            rub(293, 293, 'But if the church be dedicated to the Circumcision of the Lord'),
            mr2, mt2,
            rub(297, 297, 'Selected Psalm verses'),
            t(298, 299, 'Selected Psalm verse A (the feast)', pre='A: ', label='refrain'),
            t(300, 300, 'Selected Psalm verse B (the feast)', pre='B: ', label='refrain'),
            rub(301, 301, 'after the selected verses'),
        ],
        # "another Sessional Hymn, in the same melody": Tone VIII.
        'sessional_polyeleos': [
            t(304, 309, 'Polyeleos sessional', sl=302, sm=303, label='plain', saint=SB),
            t(312, 317, 'Polyeleos sessional, Glory', sl=311, label='glory', tone=8, saint=SB),
            t(319, 325, 'Polyeleos sessional Theotokion', sl=318, type='theotokion', label=['both_now', 'theotokion'], tone=8),
        ],
        'anabathmoi_rubric': r(326, 326, 'Song of Ascents rubric'),
        'prokeimenon': t(327, 328, 'Prokeimenon', pre='Prokeimenon, in Tone IV: ', tone=4, saint=SB),
        'prokeimenon_verse': verse(329, 329, 'Prokeimenon verse'),
        'gospel_rubric': r(330, 330, 'Let every breath'),
        'gospel': s.reading(331, 343, 'Matins Gospel', 'THE GOSPEL ACCORDING TO ST. JOHN', '§36 (10:9-16).',
                            {'book': 'John', 'chapter': 10, 'verses': '9-16', 'pericope_number': 36}),
        'psalm50_sticheron': t(345, 347, 'After Psalm 50 sticheron', sl=344, saint=SB),
        'canon_rubric': r(348, 349, 'Canon rubric'),
        'canons': [
            {'title': s.raw(352), 'composer': 'Stephen', 'tone': 2,
             'odes': {
                 1: s.ode(1, (353, 355), [358, 360]),
                 3: s.ode(3, (391, 392), [394, 397]),
                 4: s.ode(4, (443, 444), [446, 448]),
                 5: s.ode(5, (474, 475), [478, 481]),
                 6: s.ode(6, (510, 511), [513, 515]),
                 7: s.ode(7, (553, 556), [559, 562]),
                 8: s.ode(8, (596, 598), [600, 603]),
                 9: ode9_fe,
             }},
            {'title': s.raw(361, 362), 'composer': 'John of Damascus', 'tone': 2,
             'odes': {
                 1: hier(1, (363, 365), [367, 370, 373, 375, 377, 380], (381, 383), (384, 387),
                         k1pre='Katavasia I in Tone II: ', k2pre='Katavasia II in Tone II: '),
                 3: hier(3, (399, 400), [403, 405, 407, 410, 413], (414, 417), (418, 421)),
                 4: hier(4, (450, 451), [453, 455, 457, 459, 462], (463, 467), (468, 471)),
                 5: hier(5, (483, 484), [487, 489, 491, 494, 497], (499, 503), (504, 507)),
                 6: hier(6, (517, 518), [520, 522, 524, 527, 529], (530, 533), (535, 539)),
                 7: hier(7, (564, 567), [570, 573, 578, 581, 585], (586, 590), (591, 593)),
                 8: hier(8, (605, 607), [609, 611, 614, 617, 620], (621, 625), (626, 629)),
                 9: ode9_sb,
             }},
        ],
        'kontakia_ode3': [
            t(425, 427, 'Kontakion of the feast (after Ode III)', sl=423, sm=424, label='plain', saint=FE),
        ],
        # Printed "(Twice)".
        'sessional_ode3': [
            t(430, 435, 'Ode III sessional of the holy hierarch', sl=428, sm=429, label='plain', saint=SB),
            t(438, 440, 'Ode III sessional of the feast', sl=436, sm=437, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
        'kontakia_ode6': [
            t(542, 544, 'Kontakion of the holy hierarch (after Ode VI)', sl=540, sm=541, label='plain', saint=SB),
            t(545, 550, 'Ikos', pre='Ikos: ', label='plain', saint=SB),
        ],
        # Printed "(Twice)".
        'exapostilarion': t(695, 698, 'Exapostilarion of the holy hierarch', sl=693, sm=694, saint=SB),
        'exapostilarion_closer': t(700, 703, 'Exapostilarion of the feast', sl=699, type='of_the_feast', saint=FE),
        # "6 Stichera of the holy hierarch, in Tone V": five are printed, the first of the feast.
        'praises_rubric': r(704, 704, 'Praises rubric'),
        'praises': [
            plain(706, 711, 'Praises 1', sm=705, tone=5, saint=FE),
            plain(712, 718, 'Praises 2', sm=705, saint=SB),
            plain(719, 724, 'Praises 3', sm=705, saint=SB),
            plain(726, 731, 'Praises 4', sm=705, saint=SB),
            plain(732, 737, 'Praises 5', sm=705, saint=SB),
        ],
        'praises_glory': t(739, 741, 'Praises Glory', sl=738, saint=SB),
        'praises_closer': t(743, 746, 'Praises Both now, of the feast', sl=742, type='of_the_feast', saint=FE),
        'great_doxology_rubric': r(747, 747, 'Great Doxology'),
        'dismissal_troparia': [
            t(749, 752, 'Troparion of the holy hierarch after the Doxology', sl=748, label='plain', saint=SB),
            t(754, 758, 'Troparion of the Circumcision after the Doxology', sl=753, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
        'closing_rubric': r(759, 759, 'Litanies. Dismissal. First Hour'),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'prokeimena', 'epistles', 'alleluias', 'gospels', 'megalynarion_rubric', 'communion_verses'],
        # "8 Troparia; 4 from ODE III of the canon of the feast, and 4 from ODE VI of the canon of
        # the holy hierarch": the two of the feast are printed "(Twice)".
        'beatitudes_rubric': r(762, 763, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 764, 766), ('t', 767, 769), ('t', 770, 771), ('t', 772, 773), ('t', 774, 775),
                             ('theot', 776, 777)], 'Beatitude'),
        'troparia': [
            t(779, 783, 'Troparion of the feast at Liturgy', sl=778, label='of_the_feast', saint=FE),
            t(785, 788, 'Troparion of the holy hierarch at Liturgy', sl=784, label='plain', saint=SB),
        ],
        'kontakia': [
            t(790, 792, 'Kontakion of the holy hierarch at Liturgy', sl=789, label='glory', saint=SB),
            t(794, 796, 'Kontakion of the feast at Liturgy', sl=793, label=['both_now', 'of_the_feast'], saint=FE),
        ],
        'prokeimena': [
            t(798, 799, 'Prokeimenon of the feast', pre='Prokeimenon of the feast, in Tone VI: ', tone=6,
              label='of_the_feast', saint=FE),
            t(800, 801, 'Prokeimenon verse', pre='The Verse: ', label='refrain', saint=FE),
            t(802, 803, 'Prokeimenon of the saint', pre='Prokeimenon of the saint, in Tone I: ', tone=1,
              label='plain', saint=SB),
        ],
        'epistles': [
            s.reading(804, 812, 'Epistle for the feast', 'THE EPISTLE OF ST. PAUL TO THE COLOSSIANS', '(COL. 2: 8-12)',
                      {'book': 'Colossians', 'chapter': 2, 'verses': '8-12'}),
            s.reading(813, 822, 'Epistle for the saint', 'THE EPISTLE OF ST. PAUL TO THE HEBREWS', '(Heb. 7:26- 8:2)',
                      {'book': 'Hebrews', 'chapter': 7, 'verses': '7:26-8:2'}),
        ],
        # One "Alleluia in Tone VIII" with its verse, then "The Verse" of the feast and of the saint.
        'alleluias': [
            t(823, 824, 'Alleluia', pre='Alleluia in Tone VIII: ', tone=8, label='of_the_feast', saint=FE),
            t(825, 825, 'Alleluia verse of the feast', pre='The Verse: ', label='refrain', saint=FE),
            # The Alleluia of the saint is printed as a second "The Verse" (ODS vol. III: "The Alleluia
            # of the Circumcision has only one verse"): stored as the saint's own, not as a verse of the feast's.
            t(826, 827, 'Alleluia of the saint', pre='The Verse: ', label='plain', saint=SB),
        ],
        'gospels': [
            s.reading(828, 850, 'Gospel for the feast', 'THE GOSPEL ACCORDING TO ST. LUKE', '(LK. 2:20-21, 40-52)',
                      {'book': 'Luke', 'chapter': 2, 'verses': '20-21, 40-52'}),
            s.reading(851, 862, 'Gospel for the saint', 'THE GOSPEL ACCORDING TO ST. LUKE', '(LK. 6:17-23)',
                      {'book': 'Luke', 'chapter': 6, 'verses': '17-23'}),
        ],
        'megalynarion_rubric': r(863, 864, 'The Liturgy of St. Basil; instead of It is truly meet, In thee all creation doth rejoice'),
        'communion_verses': [
            t(865, 866, 'Communion Verse of the feast', pre='Communion Verse of the feast: ', label='plain', saint=FE),
            t(867, 868, 'Communion Verse of the saint', pre='Communion Verse of the saint: ', label='plain', saint=SB),
        ],
    }
    o3 = matins['canons'][0]['odes'][3]['items']; o6 = matins['canons'][1]['odes'][6]['items']
    # The second differs from Ode III by a capital ("One in nowise" there, "one in nowise" here).
    assert same(liturgy['beatitudes'][0], o3[0]), 'Beatitude 1 differs from Ode III of the feast'
    assert liturgy['beatitudes'][1]['text'].replace('and one in', 'and One in') == o3[1]['text'], 'Beatitude 2 differs from Ode III by more than the capital'
    for i in range(3):
        assert same(liturgy['beatitudes'][2 + i], o6[i]), ('Beatitude differs from Ode VI of the hierarch', i)

    entry = {
        'kind': 'feast',
        'feast_ref': 'circumcision',
        # Hand-entered (ruled by Bill, 26 Dec 2026): a feast day CARRYING A SAINT. Every hymn is
        # tagged `feast` or the saint; the feast logic honors the tags.
        'carries_saint': SB,
        'name': 'our father among the saints Basil the Great, Archbishop of Caesarea in Cappadocia',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'vigil',
        'fekula_section': '2F',
        'source_file': s.file,
        'note': ('THE CIRCUMCISION OF THE LORD AND ST. BASIL THE GREAT: one printed service of a feast of the Lord '
                 'and a saint together. Stored as a FEAST DAY CARRYING A SAINT (`carries_saint`; ruled by Bill, 26 Dec '
                 '2026): every hymn is tagged `feast` or the saint, and each printed site of the troparia and kontakia '
                 'is kept in the list of its own service. Rank by the encoding_rule_v2.md 1.1 waterfall, step 2: the '
                 'Menaion prints a LITTLE VESPERS, so Vigil. ODS vol. III states no rank (ods3-0101-wkd pp. 114-117, '
                 'ods3-0101-sun) and its order drives the Hours and the Liturgy. Great Vespers with "Blessed is the '
                 'man": 8 stichera, 4 of the circumcision (two printed, each Twice) and 4 of the hierarch (three '
                 'printed); three lessons whose headings print NO reference (identified by hand; the third is headed '
                 '"Wisdom of Solomon" and is the Proverbs composite); a Litiya; the Aposticha of the hierarch. At Matins '
                 'the Polyeleos with a magnification of the hierarch, and another "if the church be dedicated to the '
                 'Circumcision"; the canon of the feast (Stephen) and of the hierarch (John of Damascus), with TWO '
                 'KATAVASIAS OF THEOPHANY after each ode; at Ode IX no Magnificat but refrains of the feast and of the '
                 'hierarch. "On the Praises, 6 Stichera of the holy hierarch": five are printed, the first of them of '
                 'the feast. At Liturgy two prokeimena, two Epistles, two Gospels and two Communion Verses; the '
                 'Liturgy of St. Basil, with "In thee all creation doth rejoice". The Akathist to St. Basil is file '
                 '01-01A.'),
        'little_vespers': little_vespers, 'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'little_vespers', 'great_vespers', 'matins', 'liturgy']
