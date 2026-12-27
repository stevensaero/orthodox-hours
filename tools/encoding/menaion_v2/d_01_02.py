# 01-02.pdf — COMMEMORATION OF OUR VENERABLE AND GOD-BEARING FATHER SERAPHIM, WONDERWORKER OF
# SAROV, in the FOREFEAST OF THEOPHANY.
#
# A separate service from 01-02A (the forefeast with the Righteous Juliana of Lazarevo): the
# lettered files are separate services (ruled by Bill, 15 Nov 2026). The OCA keeps St. Seraphim
# on 2 January, so this service is first (`oca_primary`). Rank by encoding_rule_v2.md 1.1,
# step 2: a LITTLE VESPERS is printed, so Vigil (2G2, a vigil in a forefeast, as 12-20A).
# ODS vol. III has no entry for 2 January. Boundaries read off the extracted page, 26 Dec 2026.
from daily_lib import Src, same

FF, SS = 'forefeast', 'Seraphim of Sarov'

def build():
    s = Src('01-02')
    t, r = s.t, s.r
    s.mark(5, 66, 260, 888)
    s.mark(340, 395, 468, 520, 570, 639, 696, 756)
    labels = {'Canon of the forefeast': [396, 469, 521, 571, 640, 697, 757],
              'Canon I of the venerable one': [407, 483, 533, 582, 657, 714, 779],
              'Canon II of the venerable one': [425, 500, 548, 598, 673, 733, 797]}
    for text, ns in labels.items():
        for n in ns:
            assert s.raw(n) == text, (n, s.raw(n))
        s.mark(*ns)
    s.mark(341, 342, 359, 376)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)

    little_vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia'],
        # "4 Stichera of the venerable one, in Tone IV": three printed, the first "(Twice)".
        'lic_rubric': r(6, 6, 'Little Vespers LIC rubric'),
        'lic': [
            plain(7, 10, 'Little Vespers LIC 1', tone=4, saint=SS),
            plain(11, 14, 'Little Vespers LIC 2', saint=SS),
            plain(15, 18, 'Little Vespers LIC 3', saint=SS),
        ],
        'lic_glory': t(20, 26, 'Little Vespers LIC Glory', sl=19, saint=SS),
        'lic_closer': t(28, 30, 'Little Vespers LIC Theotokion', sl=27, type='theotokion'),
        # "these Stichera of the venerable one, in Tone II".
        'aposticha_rubric': r(31, 31, 'Little Vespers Aposticha rubric'),
        'aposticha': [
            plain(32, 35, 'Little Vespers Aposticha 1', tone=2, saint=SS),
            verse(36, 36, 'Little Vespers Aposticha verse 1'),
            plain(37, 39, 'Little Vespers Aposticha 2', saint=SS),
            verse(40, 41, 'Little Vespers Aposticha verse 2'),
            plain(43, 45, 'Little Vespers Aposticha 3', saint=SS),
        ],
        # The Glory prints the third sticheron again.
        'aposticha_glory': t(47, 49, 'Little Vespers Aposticha Glory', sl=46, saint=SS),
        'aposticha_closer': t(51, 52, 'Little Vespers Aposticha Theotokion', sl=50, type='theotokion'),
        'troparia': [
            t(54, 58, 'Troparion of the venerable one at Little Vespers', sl=53, label='plain', saint=SS),
            t(60, 64, 'Troparion of the forefeast at Little Vespers', sl=59, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
    }
    assert same(little_vespers['aposticha_glory'], little_vespers['aposticha'][4]), 'the Glory differs from Aposticha 3'

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'readings',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer', 'troparia'],
        'rubric': r(67, 67, 'We chant Blessed is the man, the first antiphon'),
        # "8 Stichera, 3 of the forefeast, in Tone IV" and "5 Stichera of the venerable one, in Tone I".
        'lic_rubric': r(68, 68, 'LIC rubric'),
        'lic': s.seq(70, [73, 77, 81], 'LIC (forefeast)', sm=69, label='plain', first={'tone': 4}, saint=FF)
               + s.seq(84, [90, 95, 100, 107, 113], 'LIC (venerable one)', sl=82, sm=83, label='plain',
                       first={'tone': 1}, saint=SS),
        'lic_glory': t(115, 121, 'LIC Glory', sl=114, saint=SS),
        'lic_closer': t(123, 126, 'LIC Both now, of the forefeast', sl=122, type='of_the_feast', saint=FF),
        'entrance_rubric': r(127, 127, 'Entrance. Prokeimenon of the Day. Three Lessons'),
        'readings': [
            s.reading(128, 140, 'Lesson 1', 'READING FROM THE WISDOM OF SOLOMON', '(3:1-9).',
                      {'book': 'Wisdom of Solomon', 'chapter': 3, 'verses': '1-9'}),
            s.reading(142, 159, 'Lesson 2', 'READING FROM THE WISDOM OF SOLOMON', '(5:15-6:3)',
                      {'book': 'Wisdom of Solomon', 'chapter': 5, 'verses': '5:15-6:3'}),
            s.reading(160, 171, 'Lesson 3', 'READING FROM THE WISDOM OF SOLOMON', '(4:7-15)',
                      {'book': 'Wisdom of Solomon', 'chapter': 4, 'verses': '7-15'}),
        ],
        # "the Sticheron of the temple, and these Stichera, in Tone I".
        'litiya_rubric': r(172, 172, 'At the Litiya, the Sticheron of the temple, and these Stichera'),
        'litiya': [
            plain(173, 177, 'Litiya 1', tone=1, saint=SS),
            plain(179, 183, 'Litiya 2', saint=SS),
            plain(184, 190, 'Litiya 3', saint=SS),
        ],
        'litiya_glory': t(192, 196, 'Litiya Glory', sl=191, saint=SS),
        'litiya_closer': t(198, 203, 'Litiya Theotokion', sl=197, type='theotokion'),
        # "these Stichera of the venerable one, in Tone V".
        'aposticha_rubric': r(204, 204, 'Aposticha rubric'),
        'aposticha': [
            plain(206, 211, 'Aposticha 1', sm=205, tone=5, saint=SS),
            verse(212, 212, 'Aposticha verse 1'),
            plain(213, 216, 'Aposticha 2', sm=205, saint=SS),
            verse(218, 219, 'Aposticha verse 2'),
            plain(220, 224, 'Aposticha 3', sm=205, saint=SS),
        ],
        'aposticha_glory': t(226, 232, 'Aposticha Glory', sl=225, saint=SS),
        'aposticha_closer': t(234, 245, 'Aposticha Both now, of the forefeast', sl=233, type='of_the_feast', saint=FF),
        'troparia': [
            t(247, 251, 'Troparion of the venerable one at Vespers', sl=246, label='plain', saint=SS),
            t(254, 258, 'Troparion of the forefeast at Vespers', sl=253, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
    }

    mr, mt = s.split_inline(298, 300, 'Polyeleos, and this Magnification', 'Magnification of the venerable one')

    def c2(n, irmos, ends, kat):
        d = s.ode(n, irmos, ends)
        d['katavasia'] = t(kat[0], kat[1], 'Ode %d Katavasia' % n, pre='Katavasia: ')
        return d

    matins = {
        'order': ['troparia', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel', 'psalm50_sticheron',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer', 'praises_rubric', 'praises', 'praises_glory',
                  'praises_closer', 'great_doxology_rubric', 'dismissal_troparia', 'closing_rubric'],
        # Printed "(Twice)".
        'troparia': [
            t(262, 266, 'Troparion of the venerable one at God is the Lord', sl=261, label='plain', saint=SS),
            t(268, 272, 'Troparion of the forefeast at God is the Lord', sl=267, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'sessional_1': [
            t(274, 278, 'Sessional 1', sl=273, label='plain', saint=SS),
            t(281, 284, 'Sessional 1, of the forefeast', sl=279, sm=280, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'sessional_2': [
            t(286, 290, 'Sessional 2', sl=285, label='plain', saint=SS),
            t(293, 296, 'Sessional 2, of the forefeast', sl=291, sm=292, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(301, 301, 'Selected Psalm verses'),
        'megalynarion_verse': [
            t(302, 303, 'Selected Psalm verse A', pre='A: ', label='refrain'),
            t(304, 304, 'Selected Psalm verse B', pre='B: ', label='refrain'),
        ],
        'megalynarion_closing_rubric': r(305, 305, 'after the selected verses'),
        'sessional_polyeleos': [
            t(307, 312, 'Polyeleos sessional', sl=306, label='plain', saint=SS),
            t(315, 318, 'Polyeleos sessional, of the forefeast', sl=313, sm=314, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'anabathmoi_rubric': r(319, 319, 'Hymns of Ascent rubric'),
        'prokeimenon': t(320, 321, 'Prokeimenon', pre='Prokeimenon, in Tone IV: ', tone=4, saint=SS),
        'prokeimenon_verse': verse(322, 322, 'Prokeimenon verse'),
        'gospel_rubric': r(323, 323, 'Let every breath'),
        'gospel': s.reading(324, 330, 'Matins Gospel', 'THE GOSPEL ACCORDING TO ST. MATTHEW', '(11:27-30)',
                            {'book': 'Matthew', 'chapter': 11, 'verses': '27-30'}),
        'psalm50_sticheron': t(332, 336, 'After Psalm 50 sticheron', sl=331, saint=SS),
        'canon_rubric': r(338, 339, 'Canon rubric'),
        'canons': [
            {'title': s.raw(341, 342), 'composer': 'Joseph the Hymnographer', 'tone': 2, 'acrostic': 'the alphabet',
             'odes': {
                 1: s.ode(1, (343, 345), [348, 351, 355, 358]),
                 3: s.ode(3, (397, 398), [401, 404, 406]),
                 4: s.ode(4, (470, 472), [474, 476, 479, 482]),
                 5: s.ode(5, (522, 523), [526, 530, 532]),
                 6: s.ode(6, (572, 574), [577, 579, 581]),
                 7: s.ode(7, (641, 644), [649, 652, 656]),
                 8: s.ode(8, (698, 700), [703, 706, 709, 713]),
                 9: s.ode(9, (758, 761), [765, 768, 771, 774, 778]),
             }},
            {'title': s.raw(359), 'tone': 6,
             'odes': {
                 1: s.ode(1, (360, 362), [365, 368, 371, 374]),
                 3: s.ode(3, (408, 410), [413, 418, 421, 424]),
                 4: s.ode(4, (484, 485), [488, 493, 496, 499]),
                 5: s.ode(5, (534, 536), [539, 542, 545, 547]),
                 6: s.ode(6, (583, 585), [588, 591, 594, 597]),
                 7: s.ode(7, (658, 660), [664, 667, 670, 672]),
                 8: s.ode(8, (715, 717), [721, 725, 729, 732]),
                 9: s.ode(9, (780, 783), [786, 789, 793, 796]),
             }},
            {'title': s.raw(376), 'tone': 8,
             'odes': {
                 1: c2(1, (377, 379), [382, 386, 389, 391], (392, 394)),
                 3: c2(3, (426, 428), [431, 435, 438, 440], (441, 443)),
                 4: c2(4, (501, 502), [505, 509, 512, 514], (515, 519)),
                 5: c2(5, (549, 550), [553, 556, 560, 563], (565, 569)),
                 6: c2(6, (599, 602), [606, 610, 614, 618], (619, 622)),
                 7: c2(7, (674, 676), [679, 683, 688, 690], (691, 695)),
                 8: c2(8, (734, 735), [739, 743, 747, 750], (751, 755)),
                 9: c2(9, (798, 799), [804, 808, 811, 814], (815, 819)),
             }},
        ],
        'kontakia_ode3': [
            t(446, 447, 'Kontakion of the forefeast (after Ode III)', sl=444, sm=445, label='plain', saint=FF),
            t(448, 456, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FF),
        ],
        'sessional_ode3': [
            t(458, 460, 'Ode III sessional of the venerable one', sl=457, label='plain', saint=SS),
            t(463, 467, 'Ode III sessional of the forefeast', sl=461, sm=462, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'kontakia_ode6': [
            t(624, 628, 'Kontakion of the venerable one (after Ode VI)', sl=623, label='plain', saint=SS),
            t(629, 638, 'Ikos of the venerable one', pre='Ikos: ', label='plain', saint=SS),
        ],
        'exapostilarion': t(822, 824, 'Exapostilarion of the venerable one', sl=820, sm=821, saint=SS),
        # "in the same melody".
        'exapostilarion_closer': t(826, 829, 'Exapostilarion of the forefeast', sl=825, type='of_the_feast', saint=FF),
        'praises_rubric': r(830, 830, 'On the Praises, 6 Stichera'),
        'praises': s.seq(833, [835, 838, 843], 'Praises (forefeast)', sl=831, sm=832, label='plain', first={'tone': 6}, saint=FF)
                   + s.seq(845, [849, 853, 858], 'Praises (venerable one)', sl=844, label='plain', first={'tone': 8}, saint=SS),
        'praises_glory': t(860, 866, 'Praises Glory', sl=859, saint=SS),
        'praises_closer': t(868, 872, 'Praises Both now, of the forefeast', sl=867, type='of_the_feast', saint=FF,
                            composer='Anatolius'),
        # "Great Doxology. Troparion of the venerable one, in Tone IV:" is one line: stored as the
        # rubric, and the troparion's tone entered by hand from it.
        'great_doxology_rubric': r(873, 873, 'Great Doxology. Troparion of the venerable one'),
        'dismissal_troparia': [
            t(874, 878, 'Troparion of the venerable one after the Doxology', label='plain', saint=SS, tone=4),
            t(881, 885, 'Troparion of the forefeast after the Doxology', sl=879, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'closing_rubric': r(886, 886, 'Litanies. Dismissal. First Hour'),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimenon', 'prokeimenon_verse',
                  'epistle', 'alleluia', 'alleluia_verse', 'gospel', 'communion_verses'],
        # "8 Troparia. 4 from ODE III of the canon of the forefeast, and 4 from ODE VI of the first
        # canon of the venerable one": the first is printed "(Twice)".
        'beatitudes_rubric': r(889, 890, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 891, 893), ('t', 894, 896), ('t', 897, 898), ('t', 899, 901), ('t', 902, 904),
                             ('t', 905, 907), ('theot', 908, 910)], 'Beatitude'),
        'troparia': [
            t(912, 916, 'Troparion of the forefeast at Liturgy', sl=911, label='of_the_feast', saint=FF),
            t(918, 922, 'Troparion of the venerable one at Liturgy', sl=917, label='plain', saint=SS),
        ],
        'kontakia': [
            t(925, 929, 'Kontakion of the venerable one at Liturgy', sl=924, label='glory', saint=SS),
            t(931, 932, 'Kontakion of the forefeast at Liturgy', sl=930, label=['both_now', 'of_the_feast'], saint=FF),
        ],
        'prokeimenon': t(933, 934, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone VII: ', tone=7, saint=SS),
        'prokeimenon_verse': verse(935, 936, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(937, 944, 'Epistle', 'THE EPISTLE TO THE GALATIANS', '(5:22-6:2)',
                             {'book': 'Galatians', 'chapter': 5, 'verses': '5:22-6:2'}),
        'alleluia': t(945, 946, 'Alleluia', pre='Alleluia, in Tone VI: ', tone=6, saint=SS),
        'alleluia_verse': verse(947, 947, 'Alleluia verse'),
        'gospel': s.reading(948, 959, 'Gospel', 'THE GOSPEL ACCORDING TO ST. LUKE', '(6:17-23)',
                            {'book': 'Luke', 'chapter': 6, 'verses': '17-23'}),
        'communion_verses': [
            t(960, 961, 'Communion Verse', pre='Communion Verse: ', label='plain', saint=SS),
        ],
    }
    ff3 = matins['canons'][0]['odes'][3]['items']; s6 = matins['canons'][1]['odes'][6]['items']
    for i in range(3):
        assert same(liturgy['beatitudes'][i], ff3[i]), ('Beatitude differs from Ode III of the forefeast', i)
    for i in range(4):
        assert same(liturgy['beatitudes'][3 + i], s6[i]), ('Beatitude differs from Ode VI of the venerable one', i)

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'theophany',
        'name': 'our venerable and God-bearing father Seraphim, Wonderworker of Sarov',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'vigil',
        'fekula_section': '2G2',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('ST. SERAPHIM OF SAROV in the forefeast of Theophany. A separate service from 01-02A (the forefeast '
                 'with the Righteous Juliana of Lazarevo); the lettered files are separate services (ruled by Bill, 15 '
                 'Nov 2026). The OCA keeps St. Seraphim on 2 January, so this service is first (`oca_primary`). One '
                 'entry, items tagged `forefeast` or the saint; each printed site of the troparia and kontakia is '
                 'kept in the list of its own service. Rank by the encoding_rule_v2.md 1.1 waterfall, step 2: the '
                 'Menaion prints a LITTLE VESPERS, so Vigil (2G2, a vigil in a forefeast). ODS vol. III has no entry '
                 'for 2 January. Great Vespers with "Blessed is the man": 8 stichera, 3 of the forefeast and 5 of the '
                 'venerable one; three lessons from the Wisdom of Solomon; a Litiya; at Matins the Polyeleos and a '
                 'magnification, the canon of the forefeast (Joseph, an alphabet acrostic) and TWO canons of the '
                 'venerable one, with the katavasia of Theophany after each ode of the second. At the Praises 3 of '
                 'the forefeast and 3 of the venerable one. At Little Vespers the Glory of the Aposticha prints the '
                 'third sticheron again. The name "seraphim" is printed without a capital throughout the hymns.'),
        'little_vespers': little_vespers, 'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'little_vespers', 'great_vespers', 'matins', 'liturgy']
