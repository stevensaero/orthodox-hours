# 12-26.pdf — SYNAXIS OF THE MOST HOLY THEOTOKOS; COMMEMORATION OF THE HOLY HIEROMARTYR
# EUTHYMIUS, BISHOP OF SARDIS. The second day of the Nativity. The whole service is of the
# feast (its stichera, both its canons, its Ode IX), with a kontakion of the Synaxis; the
# hieromartyr's canon and stichera are printed AT COMPLINE, "on some other day".
# ODS vol. III: ods3-1226-mon (pp. 98-101) and ods3-1226-tue-sat (pp. 101-104), "a
# doxology-rank service". Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, SY, EU = 'feast', 'Synaxis of the Theotokos', 'Euthymius of Sardis'

def build():
    s = Src('12-26')
    t, r = s.t, s.r
    s.mark(6, 80, 253, 621, 624)
    s.mark(277, 307, 353, 387, 410, 449, 479)
    # p16: the heading of Ode IX is printed doubled, "OODDEE IIXX".
    assert s.raw(515) == 'OODDEE IIXX', s.raw(515)
    c1_labels = [308, 354, 388, 411, 450, 480, 516]
    c2_labels = [373, 399, 423, 463, 499]
    for n in c1_labels:
        assert s.raw(n) == 'Canon I', (n, s.raw(n))
    for n in c2_labels:
        assert s.raw(n) == 'Canon II', (n, s.raw(n))
    assert s.raw(322) == 'Canon II.', s.raw(322)
    s.mark(515, 322, *c1_labels, *c2_labels)
    s.mark(278, 279, 294, 583)
    assert s.raw(583) == 'Exapostilarion of the feast:', s.raw(583)

    # Each site of the troparion of the feast and of the kontakion of the Synaxis is stored
    # where it is printed (the sites differ by an asterisk here and there).
    p3_trop = t(75, 78, 'Troparion of the feast at Vespers', sl=74, label='of_the_feast', saint=FE)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')
    def lead(a, b, d, pre, lab):
        return t(a, b, d, pre=pre, label=lab)

    # p2: "Entrance, and Great Prokeimenon, in Tone VII: What God is as great ...": the rubric
    # and the prokeimenon share a line; cut at the colon.
    er, gp = s.split_inline(39, 40, 'Entrance, and Great Prokeimenon', 'Great Prokeimenon')
    gp['label'] = 'plain'; gp['tone'] = 7
    vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_closer', 'entrance_rubric', 'great_prokeimenon', 'great_prokeimenon_rubric',
                  'saturday_prokeimenon', 'great_prokeimenon_closing_rubric',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        'rubric': r(7, 7, 'No kathisma, unless the feast fall on Sunday'),
        # "6 Stichera of the feast, in Tone II": four printed, the first two Twice.
        'lic_rubric': r(8, 8, 'LIC rubric'),
        'lic': [
            t(9, 17, 'LIC 1', tone=2, saint=FE),
            t(18, 21, 'LIC 2', pre='The composition of Anatolius: ', composer='Anatolius', saint=FE),
            plain(22, 28, 'LIC 3', saint=FE),
            plain(29, 33, 'LIC 4', saint=FE),
        ],
        'lic_closer': t(35, 37, 'LIC Glory, Both now', sl=34, type='of_the_feast', saint=FE),
        'entrance_rubric': er,
        'great_prokeimenon': [
            gp,
            verse(41, 42, 'Great Prokeimenon verse 1', pre='Verse 1: '),
            verse(43, 44, 'Great Prokeimenon verse 2', pre='Verse 2: '),
            verse(45, 46, 'Great Prokeimenon verse 3', pre='Verse 3: '),
        ],
        'great_prokeimenon_rubric': r(47, 47, 'If it be Saturday evening: the usual Prokeimenon'),
        'saturday_prokeimenon': [
            t(48, 48, 'Saturday evening Prokeimenon', pre='Prokeimenon, in Tone VI: ', tone=6, label='plain'),
            verse(49, 49, 'Saturday Prokeimenon verse 1', pre='Verse 1: '),
            verse(50, 50, 'Saturday Prokeimenon verse 2', pre='Verse 2: '),
            verse(51, 51, 'Saturday Prokeimenon verse 3', pre='Verse 3: '),
        ],
        'great_prokeimenon_closing_rubric': r(52, 53, 'The Great Prokeimenon is then chanted on the eve of the feast'),
        'aposticha_rubric': r(54, 54, 'Aposticha rubric'),
        'aposticha': [
            plain(55, 57, 'Aposticha 1', tone=8, composer='John', saint=FE),
            verse(58, 59, 'Aposticha verse 1'),
            plain(60, 63, 'Aposticha 2', saint=FE),
            verse(64, 64, 'Aposticha verse 2'),
            plain(65, 68, 'Aposticha 3', saint=FE),
        ],
        'aposticha_closer': t(70, 72, 'Aposticha Glory, Both now', sl=69, type='of_the_feast', saint=FE),
        'troparia': [p3_trop],
    }

    compline = {
        'order': ['canon', 'sessional_ode6', 'stichera', 'stichera_closer', 'closing_rubric'],
        # "On some other day, the canon of the hieromartyr Euthymius is chanted, the acrostic
        # whereof is ...": the rubric and the canon's title are one run; stored as the title.
        'canon': {'title': s.raw(81, 83), 'composer': 'Theophanes', 'tone': 4,
                  'acrostic': 'Christ Who hath been born crowneth thee with swaddling bands, O father',
                  'odes': {
                      1: s.ode(1, (85, 87), [89, 92, 95, 98, 101]),
                      3: s.ode(3, (103, 104), [106, 108, 110, 112, 114]),
                      4: s.ode(4, (116, 118), [122, 125, 128, 131]),
                      5: s.ode(5, (133, 134), [136, 138, 140, 142]),
                      6: s.ode(6, (144, 146), [148, 151, 154, 157]),
                      7: s.ode(7, (166, 168), [171, 174, 177, 180]),
                      8: s.ode(8, (182, 184), [187, 191, 195, 200]),
                      9: s.ode(9, (202, 204), [207, 210, 213, 216, 219]),
                  }},
        'sessional_ode6': t(161, 164, 'Sessional of the holy hieromartyr', sl=159, sm=160, saint=EU),
        'stichera': s.seq(222, [225, 230, 234], 'Stichera of the holy hieromartyr', sl=220, sm=221, label='plain',
                          first={'tone': 8}, saint=EU),
        'stichera_closer': t(237, 241, 'Stichera Glory, Both now, Theotokion', sl=236, type='theotokion', saint=EU),
        # Compline and Nocturnes through the afterfeast.
        'closing_rubric': r(242, 251, 'Little Compline and Nocturnes on the afterfeast'),
    }
    s.mark(84, 102, 115, 132, 143, 165, 181, 201)
    assert 'Christ Who hath been born crowneth thee with swaddling bands, O' in s.raw(81, 83)

    MAG = 'Refrain: Magnify, O my soul, the most pure Virgin Theotokos, who is more'
    for a in (513, 572, 705):
        assert s.raw(a) == MAG, (a, s.raw(a))
    ode9_c1 = {
        'preface': s.mix([('rub', 511, 512), ('ref', 513, 514)], 'Ode 9 preface'),
        'irmos': t(517, 519, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 520, 521), ('ref', 522, 522), ('ref', 523, 523), ('t', 524, 526),
                        ('ref', 528, 528), ('ref', 529, 529), ('t', 530, 532),
                        ('ref', 533, 534), ('ref', 535, 536), ('t', 537, 539)], 'Ode 9 Canon I'),
    }
    ode9_c2 = {
        'preface': s.mix([('rub', 540, 540), ('ref', 541, 541)], 'Ode 9 Canon II preface'),
        'irmos': t(542, 545, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 546, 546), ('ref', 547, 547), ('rub', 548, 548)], 'Ode 9 Canon II') + [
            rub(549, 549, 'The Irmos again, by its first words'),
        ] + s.mix([('rub', 550, 550), ('ref', 551, 552), ('ref', 553, 553), ('ref', 554, 555), ('t', 556, 558),
                   ('ref', 559, 560)], 'Ode 9 Canon II') + [
            lead(561, 562, 'Instead of Glory', 'Instead of Glory ..., ', 'refrain'),
            lead(563, 564, 'Instead of Both now', 'Instead of Both now ..., ', 'refrain'),
            plain(566, 568, 'Ode 9 Canon II troparion 2'),
        ],
        'closing': s.mix([('rub', 569, 571), ('ref', 572, 573)], 'Ode 9 closing')
                   + [t(574, 577, 'Katavasia I', pre='Katavasia I: ', label='plain')]
                   + s.mix([('ref', 578, 578)], 'Ode 9 closing, Canon II'),
        'katavasia': t(579, 582, 'Katavasia II', pre='Katavasia II: '),
    }
    assert same(ode9_c2['closing'][2], ode9_c1['irmos']), 'Katavasia I differs from the irmos of Canon I'
    assert same(ode9_c2['katavasia'], ode9_c2['irmos']), 'Katavasia II differs from the irmos of Canon II'
    ode1_c2 = s.ode(1, (295, 298), [302, 305])
    ode1_c2['katavasia_rubric'] = r(306, 306, 'Katavasia: the festal Irmoi of both canons')

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'great_doxology_rubric', 'hours_rubric'],
        'god_is_lord_rubric': r(254, 254, 'God is the Lord rubric'),
        # Printed "(Thrice)".
        'troparia': [
            t(255, 258, 'Troparion of the feast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(254).rstrip(':')),
        ],
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(261, 265, 'Sessional 1', sl=259, sm=260, label='plain', saint=FE),
            t(266, 266, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(269, 274, 'Sessional 2', sl=267, sm=268, label='plain', saint=FE),
            t(275, 275, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(276, 276, 'Both canons of the feast, with 12 Troparia'),
        'canons': [
            {'title': s.raw(278, 279), 'composer': 'Cosmas of Maiuma', 'tone': 1,
             'acrostic': 'Having become man, Christ remaineth God as He was before',
             'odes': {
                 1: s.ode(1, (280, 282), [285, 289, 292]),
                 3: s.ode(3, (309, 312), [315, 318, 321]),
                 4: s.ode(4, (355, 359), [363, 367, 371]),
                 5: s.ode(5, (389, 392), [395, 398]),
                 6: s.ode(6, (412, 415), [419, 422]),
                 7: s.ode(7, (451, 456), [459, 462]),
                 8: s.ode(8, (481, 485), [490, 494, 498]),
                 9: ode9_c1,
             }},
            {'title': s.raw(294), 'composer': 'John of Damascus', 'tone': 1,
             'odes': {
                 1: ode1_c2,
                 3: s.ode(3, (323, 326), [330, 335]),
                 4: s.ode(4, (374, 377), [380, 383, 386]),
                 5: s.ode(5, (400, 402), [405, 408]),
                 6: s.ode(6, (424, 427), [430, 434]),
                 7: s.ode(7, (464, 467), [470, 474, 478]),
                 8: s.ode(8, (500, 503), [506, 510]),
                 9: ode9_c2,
             }},
        ],
        # After Ode III the kontakion and ikos of the FEAST and a sessional hymn; after Ode VI
        # the kontakion and ikos of the Synaxis (entry level).
        'kontakia_ode3': [
            t(337, 340, 'Kontakion of the feast (after Ode III)', sl=336, label='plain', saint=FE),
            t(341, 346, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(348, 352, 'Ode III sessional', sl=347, label='plain', saint=FE),
        ],
        'kontakia_ode6': [
            t(436, 439, 'Kontakion of the Synaxis (after Ode VI)', sl=435, label='plain', saint=SY),
            t(440, 447, 'Ikos of the Synaxis', pre='Ikos: ', label='plain', saint=SY),
        ],
        # Printed "(Thrice)".
        'exapostilarion': t(584, 586, 'Exapostilarion', sourceLabel='Exapostilarion of the feast', saint=FE),
        'praises_rubric': r(587, 587, 'Praises rubric'),
        'praises': s.seq(588, [592, 597, 602, 606], 'Praises', label='plain', first={'tone': 4}, saint=FE),
        'praises_glory': t(608, 612, 'Praises Glory', sl=607, saint=FE),
        'praises_closer': t(614, 618, 'Praises Both now', sl=613, type='of_the_feast', saint=FE, composer='John the Monk'),
        'great_doxology_rubric': r(619, 620, 'Great Doxology; the Troparion of the feast; First Hour'),
        'hours_rubric': r(622, 622, 'At the Hours: Troparion of the feast; Kontakion of the synaxis'),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'entrance_clause_rubric', 'entrance_clause',
                  'entrance_clause_note', 'troparia', 'kontakia', 'trisagion_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion', 'communion_verses'],
        # "8 Troparia: 4 from ODE III of Canon I, and 4 from ODE VI of Canon II": five printed,
        # three marked Twice.
        'beatitudes_rubric': r(625, 626, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 627, 629), ('t', 630, 632), ('t', 633, 635), ('t', 636, 639), ('t', 640, 643)],
                            'Beatitude'),
        'entrance_clause_rubric': r(644, 644, 'After the entrance, the Introit'),
        'entrance_clause': t(645, 646, 'The Entrance verse of the afterfeast'),
        'entrance_clause_note': r(647, 647, 'Thus up to and including the apodosis'),
        'troparia': [
            t(649, 652, 'Troparion of the feast at Liturgy', sl=648, label='plain', saint=FE),
        ],
        'kontakia': [
            t(654, 657, 'Kontakion of the Synaxis at Liturgy', sl=653, label=['glory', 'both_now'], saint=SY),
        ],
        'trisagion_rubric': r(658, 658, 'The Trisagion is sung'),
        'prokeimenon': t(660, 661, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone III: '),
        'prokeimenon_verse': verse(662, 663, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(664, 677, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§ 306 (HEB 2:11-18)',
                             {'book': 'Hebrews', 'chapter': 2, 'verses': '11-18', 'pericope_number': 306}),
        'alleluia': t(678, 679, 'Alleluia', pre='Alleluia, in Tone VIII: '),
        'alleluia_verse': verse(680, 680, 'Alleluia verse'),
        'gospel': s.reading(681, 703, 'Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§4 (MT 2:13-23)',
                            {'book': 'Matthew', 'chapter': 2, 'verses': '13-23', 'pericope_number': 4}),
        'megalynarion_rubric': r(704, 704, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(705, 706, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        'megalynarion': t(707, 710, 'Irmos of Ode IX of Canon I, at Liturgy', pre='Katavasia I: '),
        'communion_verses': [
            t(711, 711, 'Communion Verse of the feast', pre='Communion Verse: ', label='of_the_feast', saint=FE),
        ],
    }
    assert same(liturgy['megalynarion'], ode9_c1['irmos']), 'Liturgy irmos differs from Ode IX'

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy Hieromartyr Euthymius, Bishop of Sardis',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'doxology',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE SECOND DAY OF THE NATIVITY: the Synaxis of the Most Holy Theotokos. RANK: ODS vol. III prints '
                 '"a doxology-rank service" for 26 December (ods3-1226-mon pp. 98-101, ods3-1226-tue-sat pp. '
                 '101-104): decisive; in the afterfeast, section 2G1. The whole service is of the FEAST (items '
                 'tagged `feast`): at Vespers 6 stichera of the feast, the Entrance and the Great Prokeimenon "What '
                 'God is as great as our God" (with the usual prokeimenon printed for a Saturday evening), the '
                 'aposticha of the feast and its troparion; at Matins both canons of the feast with their Ode IX of '
                 'refrains, the kontakion and ikos of the feast after Ode III, and after Ode VI the kontakion and '
                 'ikos of the SYNAXIS (tagged for the Synaxis). The Hieromartyr Euthymius has NO hymn '
                 'in the day\'s services: his canon (Theophanes, Tone IV) and stichera are printed AT COMPLINE, "on '
                 'some other day", with the rubrics for Compline and Nocturnes through the afterfeast; stored in '
                 '`compline`; no service of the tool uses it. "AT THE HOURS: Troparion of the feast; Kontakion of '
                 'the synaxis" is stored as `matins.hours_rubric`. At Liturgy: 8 Beatitude troparia (five printed, '
                 'three Twice); "After the entrance, the Introit: O Son of God Who wast born of the Virgin ... And '
                 'thus do we chant up to and including the apodosis", stored as `entrance_clause` (it is the clause '
                 'of the Entrance verse, not a verse sung instead of it); the troparion of the feast and the '
                 'kontakion of the Synaxis; in place of "Meet it is" the refrain and the irmos of Canon I, as on '
                 'the feast (Q-0024). The heading of Ode IX is printed "OODDEE IIXX".'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
