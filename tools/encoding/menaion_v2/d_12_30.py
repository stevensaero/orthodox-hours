# 12-30.pdf — AFTERFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE HOLY MARTYR ANYSIA
# & THE VENERABLE ZOTICUS; "the commemoration of the venerable Melania is transferred to
# this day because of the apodosis of the Nativity of Christ". ONE printed service: one
# entry, items tagged `saint` (the feast, Anysia, Melania). St. Zoticus has only a canon
# and stichera AT COMPLINE. Three canons at Matins, interleaved in print, stored whole.
# Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, AN, ME, ZO = 'feast', 'Anysia', 'Melania', 'Zoticus'

def build():
    s = Src('12-30')
    t, r = s.t, s.r
    s.mark(8, 75, 200, 656)
    s.mark(77, 86, 95, 104, 114, 134, 147, 167)   # the ODE headings of Compline
    s.mark(231, 278, 336, 382, 419, 475, 525, 579)
    fe_labels = [279, 337, 383, 420, 476, 526, 580]
    an_labels = [292, 351, 394, 433, 492, 538, 592]
    me_labels = [303, 366, 405, 447, 508, 558, 608]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the feast', (n, s.raw(n))
    for n in an_labels:
        assert s.raw(n) == 'Canon of the holy martyr', (n, s.raw(n))
    for n in me_labels:
        assert s.raw(n) == 'Canon of the venerable one', (n, s.raw(n))
    s.mark(*fe_labels, *an_labels, *me_labels)
    s.mark(76, 232, 245, 261)

    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')

    # Each site of the troparion and kontakion of the feast is stored where it is printed.
    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        'lic_rubric': r(9, 9, 'LIC rubric'),
        'lic': s.seq(11, [14, 19, 24], 'LIC', sm=10, label='plain', first={'tone': 4}, saint=AN)
               + s.seq(27, [32, 38, 44], 'LIC (Melania)', sl=25, sm=26, label='plain', first={'tone': 4}, saint=ME),
        'lic_closer': t(46, 50, 'LIC Glory, Both now, of the feast', sl=45, type='of_the_feast', saint=FE,
                        label=['glory', 'both_now', 'of_the_feast']),
        'aposticha_rubric': r(51, 51, 'Aposticha rubric'),
        'aposticha': [
            plain(53, 54, 'Aposticha 1', sm=52, tone=2, saint=FE),
            verse(55, 56, 'Aposticha verse 1'),
            plain(57, 59, 'Aposticha 2', sm=52, saint=FE),
            verse(60, 60, 'Aposticha verse 2'),
            plain(61, 62, 'Aposticha 3', sm=52, saint=FE),
        ],
        'aposticha_closer': t(64, 68, 'Aposticha Glory, Both now', sl=63, type='of_the_feast', saint=FE,
                              label=['glory', 'both_now', 'of_the_feast']),
        # Only the troparion of the feast is printed; none of the saints.
        'troparia': [
            t(70, 73, 'Troparion of the feast', sl=69, label='of_the_feast', saint=FE),
        ],
    }

    compline = {
        'order': ['canon', 'sessional_ode6', 'stichera', 'stichera_glory', 'stichera_closer'],
        'canon': {'title': s.raw(76), 'tone': 8,
                  'odes': {
                      1: s.ode(1, (78, 79), [81, 83, 85]),
                      3: s.ode(3, (87, 88), [90, 92, 94]),
                      4: s.ode(4, (96, 97), [99, 101, 103]),
                      5: s.ode(5, (105, 106), [108, 110, 113]),
                      6: s.ode(6, (115, 118), [121, 124, 127]),
                      7: s.ode(7, (135, 137), [140, 143, 146]),
                      8: s.ode(8, (148, 152), [157, 161, 166]),
                      9: s.ode(9, (168, 171), [174, 177, 181]),
                  }},
        'sessional_ode6': t(130, 133, 'Sessional of the venerable one', sl=128, sm=129, saint=ZO),
        'stichera': s.seq(184, [186, 189], 'Stichera of the venerable one', sl=182, sm=183, label='plain',
                          first={'tone': 6}, saint=ZO),
        'stichera_glory': t(192, 194, 'Stichera Glory', sl=191, saint=ZO),
        # "in the same tone": Tone VI.
        'stichera_closer': t(196, 198, 'Stichera Both now', sl=195, type='of_the_feast', saint=FE, tone=6),
    }

    canon_fe = {'title': s.raw(232), 'composer': 'John the Monk', 'tone': 1,
                'odes': {
                    1: s.ode(1, (233, 236), [241, 244]),
                    3: s.ode(3, (280, 283), [287, 291]),
                    4: s.ode(4, (338, 341), [344, 347, 350]),
                    5: s.ode(5, (384, 386), [389, 392]),
                    6: s.ode(6, (421, 424), [427, 431]),
                    7: s.ode(7, (477, 480), [483, 487, 491]),
                    8: s.ode(8, (527, 530), [533, 537]),
                    9: s.ode(9, (581, 584), [587, 591]),
                }}
    canon_an = {'title': s.raw(245), 'composer': 'Theophanes', 'tone': 4,
                'odes': {
                    1: s.ode(1, (246, 248), [251, 254, 257, 260]),
                    3: s.ode(3, (293, 294), [296, 298, 300, 302]),
                    4: s.ode(4, (352, 354), [358, 360, 363, 365]),
                    5: s.ode(5, (395, 396), [398, 400, 402, 404]),
                    6: s.ode(6, (434, 436), [438, 440, 443, 446]),
                    7: s.ode(7, (493, 495), [498, 501, 504, 507]),
                    8: s.ode(8, (539, 541), [545, 549, 553, 557]),
                    9: s.ode(9, (593, 595), [598, 601, 604, 607]),
                }}
    canon_me = {'title': s.raw(261), 'composer': 'Joseph', 'tone': 4,
                'odes': {
                    1: s.ode(1, (262, 264), [267, 270, 273, 276]),
                    3: s.ode(3, (304, 306), [308, 311, 314, 318]),
                    4: s.ode(4, (367, 369), [372, 375, 378, 381]),
                    5: s.ode(5, (406, 408), [410, 412, 415, 418]),
                    6: s.ode(6, (448, 450), [453, 455, 458, 461]),
                    7: s.ode(7, (509, 511), [515, 518, 521, 524]),
                    8: s.ode(8, (559, 562), [566, 570, 574, 578]),
                    9: s.ode(9, (609, 612), [616, 619, 622, 626]),
                }}

    s.mark(628)
    assert s.raw(628) == 'Exapostilarion of the feast:', s.raw(628)
    # p22: the rubric is printed "At. the Aposticha", with a stray full stop.
    assert s.raw(632).startswith('At. the Aposticha'), s.raw(632)
    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'aposticha_rubric', 'aposticha', 'aposticha_closer'],
        'god_is_lord_rubric': r(201, 201, 'God is the Lord rubric'),
        # Printed "(Thrice)".
        'troparia': [
            t(202, 205, 'Troparion of the feast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(201).rstrip(':')),
        ],
        'sessional_1': [
            t(208, 212, 'Sessional 1', sl=206, sm=207, label='plain', saint=FE),
            # "The foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
            t(213, 213, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(216, 220, 'Sessional 2', sl=214, sm=215, label='plain', saint=FE),
            t(223, 228, 'Sessional 2, at Glory, Both now', sl=221, sm=222, label=['glory', 'both_now'], saint=FE),
        ],
        'canon_rubric': r(229, 230, 'Canon rubric'),
        'canons': [canon_fe, canon_an, canon_me],
        # After Ode III only sessional hymns ("in the same tone": Tone IV, twice); the one
        # kontakion, of the feast, after Ode VI.
        'sessional_ode3': [
            t(321, 324, 'Ode III sessional, of the martyr', sl=319, sm=320, label='plain', saint=AN),
            t(327, 330, 'Ode III sessional, of the venerable one', sl=325, sm=326, label='glory', saint=ME, tone=4),
            t(332, 335, 'Ode III sessional, of the feast', sl=331, type='of_the_feast', saint=FE, tone=4,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(464, 467, 'Kontakion of the feast (after Ode VI)', sl=462, sm=463, label='plain', saint=FE),
            t(468, 473, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        # Printed "(Thrice)".
        'exapostilarion': t(629, 631, 'Exapostilarion', sourceLabel='Exapostilarion of the feast', saint=FE),
        'aposticha_rubric': r(632, 632, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(634, 637, 'Matins Aposticha 1', sm=633, tone=6, saint=FE),
            verse(638, 639, 'Matins Aposticha verse 1'),
            plain(640, 643, 'Matins Aposticha 2', sm=633, saint=FE),
            verse(644, 644, 'Matins Aposticha verse 2'),
            plain(645, 648, 'Matins Aposticha 3', sm=633, saint=FE),
        ],
        # "in the same melody": Tone VI.
        'aposticha_closer': t(650, 654, 'Matins Aposticha Glory, Both now', sl=649, type='of_the_feast', saint=FE,
                              tone=6, label=['glory', 'both_now', 'of_the_feast']),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion', 'communion_verses'],
        # "6 Troparia, from ODE VIII of both canons of the feast": five printed, the fourth Twice.
        'beatitudes_rubric': r(657, 657, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 658, 661), ('t', 662, 665), ('t', 666, 669), ('t', 670, 673), ('t', 674, 677)],
                            'Beatitude'),
        'troparia': [
            t(679, 682, 'Troparion of the feast at Liturgy', sl=678, label='plain', saint=FE),
        ],
        'kontakia': [
            t(684, 687, 'Kontakion of the feast at Liturgy', sl=683, label='plain', saint=FE),
        ],
        'megalynarion_rubric': r(688, 688, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(689, 690, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        'megalynarion': t(692, 695, 'Irmos of Ode IX of Canon I of the feast, at Liturgy', pre='Katavasia I: '),
        'communion_verses': [
            t(696, 697, 'Communion Verse of the Feast', pre='Communion Verse of the Feast: ', label='of_the_feast', saint=FE),
        ],
    }

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy Martyr Anysia and the venerable Melania',
        'title': s.node(s.raw(3, 7), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE SIXTH DAY OF THE NATIVITY: the afterfeast with the Martyr Anysia, and the venerable Melania, '
                 'whose commemoration "is transferred to this day because of the apodosis" (her own day is 31 '
                 'December). The title also names the venerable Zoticus; he has NO hymn in the day\'s services, '
                 'only a canon (Tone VIII) and stichera printed AT COMPLINE, stored in `compline`; no service of '
                 'the tool uses it. One entry, items tagged with `saint`. Rank word by Bill\'s ruling of 14 Nov '
                 '2026 (a day in a feast period with 3 + 3 stichera and no doxology is `six_stichera`); Fekula 2G1. '
                 'ODS vol. III has no fixed entry for 30 December. Lord I have cried: 3 of the martyr and 3 of '
                 'Melania; one Glory, Both now, of the feast. ONLY the troparion and kontakion of the feast are '
                 'printed anywhere: none of the martyr or of Melania. Matins: the second canon of the feast (John '
                 'the Monk) "with 6 Troparia; and two canons, one for each of the saints, with a total of 8"; after '
                 'Ode III three sessional hymns and no kontakion; the kontakion and ikos of the feast after Ode VI; '
                 'the exapostilarion of the feast Thrice; no stichera on the Praises; an aposticha of the feast. At '
                 'Liturgy only the Beatitudes rubric and troparia, the troparion and kontakion of the feast, the '
                 'hymn in place of "Meet it is" (Q-0024) and the communion verse are printed: no prokeimenon, '
                 'Epistle, Alleluia or Gospel.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
