# 12-18B.pdf — SUNDAY ON OR AFTER THE 18th OF DECEMBER: THE SUNDAY BEFORE THE NATIVITY OF
# CHRIST. COMMEMORATION OF THE OLD TESTAMENT HOLY FATHERS.
#
# A MOVABLE SUNDAY (encoding_rule_v2.md 1.7; Q-0019). ONE captured service that the page itself
# divides by the date the Sunday falls on (approved by Bill, 25 Dec 2026): 18 or 19 December
# (outside the forefeast), 20 to 23 December (in the forefeast), 24 December (the Eve). Every
# line is captured; a hymn the page appoints for some of those dates only carries `when`
# ([from, to], 'MM-DD'), read off the page's own "Note: If this Sunday falls ..." rubrics, and
# the rubrics themselves are stored. NO rank: ODS vol. III states none (ods3-1218x1219-sun pp.
# 72-74, ods3-1220x1223-sun pp. 74-77, ods3-1224-sun). Boundaries read off the page, 25 Dec 2026.
from daily_lib import Src, same

FA, FF = 'Holy Fathers', 'forefeast'
A, B, C, BC = ['12-18', '12-19'], ['12-20', '12-23'], ['12-24', '12-24'], ['12-20', '12-24']

def W(node, span):
    node['when'] = list(span)
    return node

def build():
    s = Src('12-18B')
    t, r = s.t, s.r
    s.mark(5, 7, 192, 724)
    s.mark(270, 312, 357, 397, 443, 510, 548, 597)
    fa_labels = [313, 358, 398, 444, 511, 549, 598]
    ff_labels = [336, 379, 427, 464, 534, 579, 625]
    for n in fa_labels:
        assert s.raw(n) == 'Canon of the holy fathers', (n, s.raw(n))
    for n in ff_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    s.mark(*fa_labels, *ff_labels)
    s.mark(271, 296)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)

    # p1: the first sticheron of the holy fathers closes "(Twice, if the Sunday falleth before
    # December 20th)": a repeat that holds on 18 and 19 December only. Lifted like any (Twice).
    DEV = ' (Twice, if the Sunday falleth before December 20th)'
    first_fa = t(36, 41, 'LIC 1 (holy fathers)', sl=35, label='plain', saint=FA, tone=6, device=False)
    assert first_fa['text'].endswith(DEV), first_fa['text'][-70:]
    first_fa['text'] = first_fa['text'][:-len(DEV)]
    first_fa['repeat_when'] = {'times': 2, 'when': list(A), 'printed': DEV.strip()}

    little_vespers = {
        'order': ['lic_rubric'],
        'lic_rubric': r(6, 6, 'Little Vespers: Stichera to the Resurrection and the Theotokos, as usual'),
    }
    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'lic_closer_rubric',
                  'entrance_rubric', 'readings', 'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'litiya_closer_alternate_rubric', 'litiya_closer_alternate',
                  'aposticha_rubric', 'aposticha_dated_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer',
                  'aposticha_closer_alternate_rubric', 'aposticha_closer_alternate',
                  'troparion_rubric', 'troparia'],
        'rubric': r(8, 8, 'After the Introductory Psalm, Blessed is the man'),
        # "If 18th or 19th: 3 of the Resurrection, 3 by Anatolius, 4 of the holy fathers. If 20th to
        # 23rd: 4 of the Resurrection, 3 of the forefeast, 3 of the holy fathers."
        'lic_rubric': r(9, 13, 'LIC rubric, by the date the Sunday falls on'),
        # The page gives the forefeast stichera no day but by that note: 20 December and after.
        'lic': [W(x, BC) for x in s.seq(16, [21, 27, 34], 'LIC (forefeast)', sl=14, sm=15, label='plain',
                                        first={'tone': 6, 'composer': 'Anatolius'}, saint=FF)] + [
            first_fa,
            plain(43, 48, 'LIC 2 (holy fathers)', saint=FA),
            plain(49, 54, 'LIC 3 (holy fathers)', saint=FA),
        ],
        'lic_glory': t(56, 58, 'LIC Glory', sl=55, saint=FA),
        'lic_closer': W(t(60, 67, 'LIC Both now, of the forefeast', sl=59, type='of_the_feast', saint=FF,
                          composer='Byzantius'), BC),
        'lic_closer_rubric': r(68, 69, 'If 18th or 19th: Both now, the Dogmatic Theotokion of the Tone of the week'),
        'entrance_rubric': r(70, 70, 'Entrance. Prokeimenon of the Day. Three Lessons'),
        'readings': [
            s.reading(71, 83, 'Lesson 1', 'READING FROM THE BOOK OF GENESIS', '(14:14-20)',
                      {'book': 'Genesis', 'chapter': 14, 'verses': '14-20'}),
            s.reading(85, 99, 'Lesson 2', 'READING FROM THE BOOK OF DEUTERONOMY', '(1:8-11, 15-17)',
                      {'book': 'Deuteronomy', 'chapter': 1, 'verses': '8-11, 15-17'}),
            s.reading(100, 112, 'Lesson 3', 'READING FROM THE BOOK OF DEUTERONOMY', '(10:14-21)',
                      {'book': 'Deuteronomy', 'chapter': 10, 'verses': '14-21'}),
        ],
        'litiya_rubric': r(113, 113, 'At the Litiya, the Sticheron of the temple'),
        'litiya': [t(115, 118, 'Litiya sticheron of the holy fathers', sl=114, label='plain', saint=FA)],
        'litiya_glory': t(120, 125, 'Litiya Glory', sl=119, composer='Germanus', saint=FA),
        'litiya_closer': W(t(128, 134, 'Litiya Both now, of the forefeast', sl=127, type='of_the_feast', saint=FF), BC),
        'litiya_closer_alternate_rubric': r(135, 135, 'If before the 20th'),
        'litiya_closer_alternate': W(t(137, 141, 'Litiya Both now, Theotokion', sl=136, type='theotokion'), A),
        'aposticha_rubric': r(142, 142, 'On the Aposticha, the Stichera of the Resurrection'),
        'aposticha_dated_rubric': r(143, 143, 'If on the 24th, these Stichera, in Tone II'),
        # Tone II from that rubric; the second and third are printed with "Tone II: " before them.
        'aposticha': [W(x, C) for x in [
            plain(145, 146, 'Aposticha 1 (24 December)', sm=144, tone=2, saint=FF),
            verse(147, 148, 'Aposticha verse 1'),
            t(149, 151, 'Aposticha 2 (24 December)', pre='Tone II: ', label='plain', saint=FF),
            verse(152, 153, 'Aposticha verse 2'),
            t(154, 157, 'Aposticha 3 (24 December)', pre='Tone II: ', label='plain', saint=FF),
        ]],
        'aposticha_glory': t(159, 162, 'Aposticha Glory', sl=158, composer='Cyprian', saint=FA),
        'aposticha_closer': W(t(165, 169, 'Aposticha Both now, of the forefeast', sl=164, type='of_the_feast',
                                saint=FF, composer='Cyprian'), BC),
        'aposticha_closer_alternate_rubric': r(170, 170, 'If before the 20th'),
        'aposticha_closer_alternate': W(t(172, 177, 'Aposticha Both now, Theotokion', sl=171, type='theotokion'), A),
        'troparion_rubric': r(178, 178, 'After the blessing of the loaves, Virgin Theotokos, rejoice, Twice'),
        # Printed "(Once)". The note sends the troparion of the forefeast after it on the 24th.
        'troparia': [
            t(180, 183, 'Troparion of the holy fathers at Vespers', sl=179, label='plain', saint=FA),
            t(184, 185, 'If on the 24th: the Troparion of the fathers Twice, that of the forefeast Once',
              device=False, label='rubric'),
            W(t(186, 190, 'Troparion of the forefeast at Vespers (24 December)', label='of_the_feast', saint=FF, tone=4), C),
        ],
    }

    # The canon of the holy fathers opens each ode with the Irmos and troparia of the
    # RESURRECTION ("the initial 2 Troparia of that canon, which are to the Resurrection"), then
    # "Troparia of the holy fathers: ..." printed before the first of its own.
    def fathers(n, irmos, res_ends, fa_first, fa_ends, irmos_pre='Irmos: '):
        d = {'irmos': t(irmos[0], irmos[1], 'Ode %d irmos' % n, pre=irmos_pre)}
        items, a = [], irmos[1] + 1
        for i, b in enumerate(res_ends, 1):
            items.append(plain(a, b, 'Ode %d troparion of the Resurrection %d' % (n, i), saint='resurrection'))
            a = b + 1
        items.append(t(fa_first[0], fa_first[1], 'Ode %d troparion of the holy fathers 1' % n,
                       pre='Troparia of the holy fathers: ', label='plain', saint=FA))
        assert fa_first[0] == a, (n, a, fa_first)
        a = fa_first[1] + 1
        for i, b in enumerate(fa_ends, 2):
            while s.lines[a - 1].startswith('===== PAGE'):
                a += 1
            if s.raw(a).startswith('Theotokion: '):
                items.append(t(a, b, 'Ode %d Theotokion' % n, pre='Theotokion: ', label='theotokion'))
            else:
                items.append(plain(a, b, 'Ode %d troparion of the holy fathers %d' % (n, i), saint=FA))
            a = b + 1
        d['items'] = items
        return d

    # p15: the Irmos of Ode VIII is printed "Irmos Be thou astonished", without the colon.
    assert s.raw(550).startswith('Irmos Be thou astonished'), s.raw(550)
    ff1 = s.ode(1, (297, 299), [302, 305, 310])
    ff1['katavasia_rubric'] = r(311, 311, 'Katavasia: Christ is born')

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'psalter_rubric', 'sessional_dated_rubric',
                  'sessional_1', 'sessional_2', 'polyeleos_rubric', 'sessional_polyeleos',
                  'gospel_rubric', 'canon_rubric', 'canons', 'hypakoe', 'kontakia_ode6',
                  'exapostilarion_rubric', 'exapostilarion', 'exapostilarion_closer', 'exapostilarion_dated',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_dated', 'praises_closer_rubric',
                  'great_doxology_rubric'],
        'god_is_lord_rubric': r(193, 193, 'God is the Lord: the Troparion of the Resurrection, Twice'),
        'troparia': [
            t(195, 198, 'Troparion of the holy fathers at God is the Lord', sl=194, label='glory', saint=FA),
            # The page prints it with no date; its own note replaces it on the 24th. A troparion of
            # the forefeast: 20 to 23 December.
            W(t(200, 204, 'Troparion of the forefeast at God is the Lord', sl=199,
                label=['both_now', 'of_the_feast'], saint=FF), B),
            t(205, 205, 'If on the 24th, we chant the following', device=False, label='rubric'),
            W(t(206, 210, 'Troparion of the forefeast at God is the Lord (24 December)', pre='Both now ..., ',
                label=['both_now', 'of_the_feast'], saint=FF, tone=4), C),
        ],
        'psalter_rubric': r(211, 212, 'The usual Kathismata, Sessional Hymns and Theotokia of the Resurrection'),
        'sessional_dated_rubric': r(213, 213, 'If on the 24th, we chant the following'),
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [W(x, C) for x in [
            t(216, 220, 'Sessional 1 (24 December)', sl=214, sm=215, label='plain', saint=FA),
            t(221, 221, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ]],
        'sessional_2': [W(x, C) for x in [
            t(224, 229, 'Sessional 2 (24 December)', sl=222, sm=223, label='plain', saint=FA),
            t(230, 230, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ]],
        'polyeleos_rubric': r(231, 231, 'After the chanting of the usual Evlogitaria'),
        'sessional_polyeleos': [
            t(235, 239, 'Sessional hymn of the holy fathers', sl=233, sm=234, label='plain', saint=FA),
            W(t(241, 246, 'Another sessional hymn, Glory, Both now', sl=240, label=['glory', 'both_now'], saint=FF), BC),
            t(247, 248, 'If on the 18th or 19th, the following Theotokion, in Tone VIII', device=False, label='rubric'),
            W(t(249, 254, 'Sessional Theotokion (18 or 19 December)', label='theotokion', tone=8), A),
        ],
        'gospel_rubric': r(255, 255, 'The Song of Ascents and Prokeimenon in the Tone of the week'),
        'canon_rubric': r(256, 268, 'The Canons, by the date the Sunday falls on'),
        'canons': [
            {'title': s.raw(271), 'tone': 6,
             'odes': {
                 1: fathers(1, (272, 275), [278, 281], (282, 284), [287, 289, 292, 295]),
                 3: fathers(3, (314, 316), [319, 322], (323, 325), [328, 331, 335]),
                 4: fathers(4, (359, 361), [364, 367], (368, 370), [372, 375, 378]),
                 5: fathers(5, (399, 402), [406, 410], (411, 414), [417, 421, 426]),
                 6: fathers(6, (445, 447), [450], (451, 453), [456, 459, 463]),
                 7: fathers(7, (512, 514), [517, 520], (521, 524), [527, 530, 533]),
                 8: fathers(8, (550, 553), [557, 561], (562, 565), [569, 573, 577], irmos_pre='Irmos '),
                 9: fathers(9, (599, 602), [606, 610], (611, 614), [617, 621, 624]),
             }},
            # "that of the forefeast below" is sung on the 24th; from the 20th to the 23rd the
            # canon of the forefeast is "from the Menaion service for the day, not that given below".
            {'title': s.raw(296), 'tone': 1,
             'odes': {
                 1: ff1,
                 3: s.ode(3, (337, 340), [344, 348, 351]),
                 4: s.ode(4, (380, 384), [388, 392, 396]),
                 5: s.ode(5, (428, 431), [435, 439, 442]),
                 6: s.ode(6, (465, 468), [472, 476, 480]),
                 7: s.ode(7, (535, 537), [540, 544, 547]),
                 8: s.ode(8, (580, 584), [588, 592, 596]),
                 9: s.ode(9, (626, 628), [631, 635, 638]),
             }},
        ],
        'hypakoe': t(353, 356, 'Hypakoe (after Ode III)', sl=352),
        # Two kontakia, by date: Tone VI on the 18th or 19th; Tone I from the 20th to the 24th.
        'kontakia_ode6': [
            t(481, 482, 'If on the 18th or 19th, this Kontakion of the holy fathers, in Tone VI', device=False, label='rubric'),
            W(t(483, 487, 'Kontakion of the holy fathers (18 or 19 December)', label='plain', tone=6, saint=FA), A),
            W(t(488, 493, 'Ikos (18 or 19 December)', pre='Ikos: ', label='plain', saint=FA), A),
            t(494, 494, 'But if between the 20th and the 24th', device=False, label='rubric'),
            W(t(497, 500, 'Kontakion (20 to 24 December)', sl=495, sm=496, label='plain', saint=FA), BC),
            W(t(502, 509, 'Ikos (20 to 24 December)', pre='Ikos: ', label='plain', saint=FA), BC),
        ],
        'exapostilarion_rubric': r(639, 639, 'Exapostilarion of the Resurrection; Glory, that of the holy fathers'),
        'exapostilarion': t(641, 644, 'Exapostilarion of the holy fathers', sm=640,
                            sourceLabel='Exapostilarion of the holy fathers', saint=FA),
        'exapostilarion_closer': t(646, 649, 'Exapostilarion, Both now, Theotokion', sl=645, type='theotokion'),
        # On the 24th the Exapostilarion of the Resurrection is replaced, and another Theotokion sung.
        'exapostilarion_dated': [
            t(650, 651, 'If on the 24th: the Exapostilarion of the Resurrection is replaced by this one of the fathers',
              device=False, label='rubric'),
            W(t(652, 655, 'Exapostilarion of the fathers (24 December)', label='plain', saint=FA), C),
            t(657, 657, 'Glory: Abraham, Isaac and Jacob (see above)', device=False, label='rubric'),
            W(t(659, 662, 'Exapostilarion, Both now, Theotokion (24 December)', sl=658, label=['both_now', 'theotokion']), C),
        ],
        'praises_rubric': r(663, 663, 'On the Praises, 4 of the Resurrection and 4 of the holy fathers, in Tone V'),
        # Tone V from the rubric. The first is printed "(Twice)".
        'praises': [
            plain(665, 670, 'Praises 1', sm=664, tone=5, saint=FA),
            verse(671, 672, 'Praises verse 1'),
            plain(673, 678, 'Praises 2', sm=664, saint=FA),
            verse(679, 679, 'Praises verse 2'),
            plain(680, 685, 'Praises 3', sm=664, saint=FA),
        ],
        'praises_glory': t(687, 691, 'Praises Glory', sl=686, saint=FA),
        # On the 24th: three stichera in Tone IV and the same Glory, printed again.
        'praises_dated': [
            t(692, 693, 'If on the 24th, the following Stichera are chanted, in Tone IV', device=False, label='rubric'),
        ] + [W(x, C) for x in [
            plain(696, 700, 'Praises 1 (24 December)', sm=695, tone=4, saint=FF),
            plain(701, 706, 'Praises 2 (24 December)', sm=695, saint=FF),
            plain(707, 711, 'Praises 3 (24 December)', sm=695, saint=FF),
            t(713, 717, 'Praises Glory (24 December)', sl=712, label='glory', saint=FA),
        ]],
        'praises_closer_rubric': r(718, 718, 'Both now: Most blessed art thou'),
        'great_doxology_rubric': r(719, 722, 'Great Doxology; the Troparion of the Resurrection; the Gospel Sticheron; First Hour'),
    }
    assert same(matins['praises_dated'][4], matins['praises_glory']), 'the Glory of the 24th differs from the Glory'

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'entrance_rubric', 'troparia', 'kontakion_rubric', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verses'],
        # "10 or 12 Troparia: Consult the Typicon for details": the four of Ode III of the holy
        # fathers are printed.
        'beatitudes_rubric': r(725, 725, 'Beatitudes: 10 or 12 Troparia, consult the Typicon'),
        'beatitudes': [
            t(726, 728, 'Beatitude 1', pre='Troparia of the holy fathers: ', label='plain'),
            plain(729, 731, 'Beatitude 2'),
            plain(732, 734, 'Beatitude 3'),
            t(735, 738, 'Beatitude 4, Theotokion', pre='Theotokion: ', label='theotokion'),
        ],
        # "... and that of the holy fathers in Tone II": Tone II from the rubric.
        'entrance_rubric': r(739, 740, 'At the Entrance, the Troparia of the Resurrection, and that of the holy fathers'),
        'troparia': [
            t(741, 744, 'Troparion of the holy fathers at Liturgy', label='plain', saint=FA, tone=2),
            W(t(746, 750, 'Troparion of the forefeast at Liturgy', sl=745, label='of_the_feast', saint=FF), B),
            t(751, 752, 'If on the 24th: the Troparion of the fathers, then the following of the forefeast',
              device=False, label='rubric'),
            W(t(753, 757, 'Troparion of the forefeast at Liturgy (24 December)', label='of_the_feast', saint=FF, tone=4), C),
        ],
        # "Glory ..., Both now ..., the Kontakion to the Fathers:" names it and prints none; the
        # two kontakia printed after it are for the 24th.
        'kontakion_rubric': r(759, 759, 'Glory, Both now, the Kontakion to the Fathers'),
        'kontakia': [
            t(760, 760, 'If on the 24th, we chant', device=False, label='rubric'),
            W(t(762, 766, 'Kontakion of the holy fathers at Liturgy (24 December)', sl=761, label='glory', saint=FA), C),
            W(t(768, 771, 'Kontakion of the forefeast at Liturgy (24 December)', sl=767,
                label=['both_now', 'of_the_feast'], saint=FF), C),
        ],
        'prokeimenon': t(772, 773, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV, the hymn of the fathers: ',
                         tone=4, saint=FA),
        'prokeimenon_verse': verse(774, 774, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(775, 805, 'Epistle', 'READING FROM THE EPISTLE TO THE HEBREWS', '(11:9-11, 17-23,32-40)',
                             {'book': 'Hebrews', 'chapter': 11, 'verses': '9-11, 17-23, 32-40'}),
        'alleluia': t(806, 807, 'Alleluia', pre='Alleluia, in Tone IV: ', tone=4, saint=FA),
        'alleluia_verse': verse(808, 809, 'Alleluia verse'),
        'gospel': s.reading(810, 844, 'Gospel', 'THE GOSPEL ACCORDING TO ST. MATTHEW', '(1 :1-25)',
                            {'book': 'Matthew', 'chapter': 1, 'verses': '1-25'}),
        'communion_verses': [
            # Verse I is the SUNDAY'S (the Octoechos gives it): encoding_rule_v2.md 1.7.
            t(845, 846, 'Communion Verse I (of the Sunday)', pre='Communion Verse I: ', label='plain', saint='resurrection'),
            t(847, 848, 'Communion Verse II', pre='Communion Verse II: ', label='plain', saint=FA),
        ],
    }
    o3 = [x for x in matins['canons'][0]['odes'][3]['items'] if x.get('saint') != 'resurrection']
    for i in range(4):
        assert same(liturgy['beatitudes'][i], o3[i]), ('Beatitude differs from Ode III', i)

    entry = {
        'kind': 'saint',
        'kind_when': [{'when': list(BC), 'kind': 'forefeast', 'feast_ref': 'nativity_christ'}],
        'name': 'the holy Fathers',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': None,
        'movable': {'from': '12-18', 'to': '12-24', 'weekday': 0},
        'fekula_section': None,
        'source_file': s.file,
        'note': ('A MOVABLE SUNDAY: "Sunday on or after the 18th of December", the Sunday before the Nativity, '
                 'with the commemoration of the Old Testament Holy Fathers. Stored under 18 December, where the '
                 'book prints it, with `movable` (encoding_rule_v2.md 1.7; Q-0019). ONE SERVICE THE PAGE DIVIDES '
                 'BY DATE, in its own "Note: If this Sunday falls ..." rubrics: on the 18th or 19th (outside '
                 'the forefeast), from the 20th to the 23rd (in the forefeast), on the 24th (the Eve). Every '
                 'line is captured; a hymn appointed for some of those dates only carries `when`, and the '
                 'service is of kind `forefeast` from the 20th (`kind_when`). NO RANK: ODS vol. III states none '
                 '(ods3-1218x1219-sun pp. 72-74; ods3-1220x1223-sun pp. 74-77; ods3-1224-sun) and its orders '
                 'drive it. At Great Vespers: on the 18th or 19th four stichera of the holy fathers (the first '
                 'Twice) and the dogmatikon; from the 20th three of the forefeast and three of the fathers, and '
                 'a Both now of the forefeast; three lessons; at the Litiya and Aposticha a Both now of the '
                 'forefeast, or a Theotokion before the 20th; on the 24th the Aposticha has stichera of its own. '
                 'At Matins the canon of the holy fathers (Tone VI) opens each ode with the Irmos and troparia '
                 'of the Resurrection (one only in Ode VI), then "Troparia of the holy fathers"; the canon of '
                 'the forefeast printed after it is sung on the 24th (from the 20th to the 23rd it is taken '
                 '"from the Menaion service for the day, not that given below"). TWO KONTAKIA by date: Tone VI '
                 '("O thrice-blessed ones") on the 18th or 19th, Tone I ("Be glad, O Bethlehem") from the 20th '
                 'to the 24th. At Liturgy the page names "the Kontakion to the Fathers" and prints kontakia '
                 'only for the 24th. p15: "Irmos Be thou astonished", without the colon.'),
        'little_vespers': little_vespers, 'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'little_vespers', 'great_vespers', 'matins', 'liturgy']
