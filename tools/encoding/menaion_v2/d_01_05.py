# 01-05.pdf — FOREFEAST OF THE THEOPHANY (the Eve of Theophany). COMMEMORATION OF THE HOLY
# MARTYRS THEOPEMPTUS & THEONAS. COMMEMORATION OF THE VENERABLE SYNCLETICA. ONE printed
# service: one entry, items tagged `saint`. Vespers, Compline (a full canon of the forefeast,
# Tone VI) and Matins are printed; NO Liturgy is printed in this file (on a weekday the
# Liturgy of the Eve is joined to the Vespers of the feast, file 01-06; the Royal Hours are
# file 01-05A). Boundaries read off the extracted page, 26 Dec 2026.
from daily_lib import Src, same

FF, MA, SY = 'forefeast', 'Theopemptus and Theonas', 'Syncletica'

def build():
    s = Src('01-05')
    t, r = s.t, s.r
    s.mark(6, 72, 202)
    s.mark(77, 91, 104, 117, 134, 152, 168, 185)   # the ODE headings of Compline
    s.mark(234, 277, 345, 390, 433, 487, 533, 586)
    labels = {'Canon of the forefeast': [278, 346, 391, 434, 488, 534, 587],
              'Canon of the holy martyrs': [292, 362, 405, 451, 503, 553, 600],
              'Canon of the venerable one': [305, 373, 418, 465, 517, 569, 613]}
    for text, ns in labels.items():
        for n in ns:
            assert s.raw(n) == text, (n, s.raw(n))
        s.mark(*ns)
    s.mark(235, 249, 260)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        # "6 Stichera; 3 of the holy martyrs, in Tone IV" and "3 Stichera of the venerable one,
        # in Tone I".
        'lic_rubric': r(7, 7, 'LIC rubric'),
        'lic': s.seq(9, [13, 18, 22], 'LIC (martyrs)', sm=8, label='plain', first={'tone': 4}, saint=MA)
               + s.seq(25, [27, 31, 35], 'LIC (venerable one)', sl=23, sm=24, label='plain', first={'tone': 1}, saint=SY),
        'lic_closer': t(37, 41, 'LIC Glory, Both now, of the forefeast', sl=36, type='of_the_feast', saint=FF,
                        label=['glory', 'both_now', 'of_the_feast']),
        # "these Stichera of the forefeast, in Tone VI".
        'aposticha_rubric': r(43, 43, 'Aposticha rubric'),
        'aposticha': [
            plain(45, 47, 'Aposticha 1', sm=44, tone=6, saint=FF),
            verse(48, 49, 'Aposticha verse 1'),
            plain(50, 52, 'Aposticha 2', sm=44, saint=FF),
            verse(53, 53, 'Aposticha verse 2'),
            plain(54, 56, 'Aposticha 3', sm=44, saint=FF),
        ],
        'aposticha_closer': t(58, 64, 'Aposticha Glory, Both now', sl=57, type='of_the_feast', saint=FF),
        'troparia': [
            t(66, 70, 'Troparion of the forefeast at Vespers', sl=65, label='of_the_feast', saint=FF),
        ],
    }

    # COMPLINE: a canon of the forefeast. Lines 73-76 run its title and a rubric together.
    run = s.raw(73, 76)
    cut = run.index(' The Irmoi of each ODE')
    assert 'On this day I hymn the great Sabbath' in run[:cut].replace('  ', ' ')
    s.mark(73, 74, 75, 76)
    def code(n, irmos, ends, extra=(), pre='Irmos: '):
        items, a = [], irmos[1] + 1
        for i, b in enumerate(ends, 1):
            while s.lines[a - 1].startswith('===== PAGE'):
                a += 1
            items.append(plain(a, b, 'Compline Ode %d troparion %d' % (n, i)))
            a = b + 1
        return {'irmos': t(irmos[0], irmos[1], 'Compline Ode %d irmos' % n, pre=pre), 'items': items + list(extra)}
    ccanon = {
        'title': run[:cut], 'acrostic': 'On this day I hymn the great Sabbath', 'tone': 6,
        'odes': {
            1: code(1, (78, 81), [84, 87, 90]),
            3: code(3, (92, 94), [97, 100, 103]),
            4: code(4, (105, 106), [109, 113, 116]),
            5: code(5, (118, 121), [125, 129, 133]),
            6: code(6, (135, 138), [142, 146, 151]),
            7: code(7, (153, 155), [158, 161, 164, 167]),
            # The label is printed "Irmos" with no colon.
            8: code(8, (169, 172), [175, 179, 183], pre='Irmos '),
            9: code(9, (186, 188), [192, 196, 199], extra=[rub(200, 200, 'And the Irmos is chanted again')]),
        }}
    compline = {
        'order': ['frame_rubric', 'canon'],
        'frame_rubric': s.node(run[cut + 1:], 74, 'The Irmoi of each Ode are chanted twice; the canon is in Tone VI'),
        'canon': ccanon,
    }

    canon_ff = {'title': s.raw(235), 'tone': 1,
                'odes': {
                    1: s.ode(1, (236, 239), [243, 245, 248]),
                    3: s.ode(3, (279, 281), [284, 287, 291]),
                    4: s.ode(4, (347, 350), [353, 358, 361]),
                    5: s.ode(5, (392, 395), [398, 401, 404]),
                    6: s.ode(6, (435, 438), [442, 446, 450]),
                    7: s.ode(7, (489, 492), [495, 498, 501]),
                    8: s.ode(8, (535, 539), [544, 548, 552]),
                    9: s.ode(9, (588, 590), [593, 596, 599]),
                }}
    canon_ma = {'title': s.raw(249), 'tone': 7,
                'odes': {
                    1: s.ode(1, (250, 251), [253, 255, 257, 259]),
                    3: s.ode(3, (293, 295), [297, 299, 301, 304]),
                    4: s.ode(4, (363, 364), [366, 368, 370, 372]),
                    5: s.ode(5, (406, 408), [410, 412, 415, 417]),
                    6: s.ode(6, (452, 454), [456, 458, 460, 463]),
                    7: s.ode(7, (504, 506), [508, 510, 513, 516]),
                    8: s.ode(8, (554, 556), [559, 562, 565, 568]),
                    9: s.ode(9, (601, 603), [606, 608, 610, 612]),
                }}
    canon_sy = {'title': s.raw(260), 'tone': 2,
                'odes': {
                    1: s.ode(1, (261, 263), [266, 269, 272, 275]),
                    3: s.ode(3, (306, 307), [309, 312, 315, 319]),
                    4: s.ode(4, (374, 376), [379, 382, 385, 388]),
                    5: s.ode(5, (419, 420), [423, 426, 429, 432]),
                    6: s.ode(6, (466, 467), [469, 471, 473, 475]),
                    7: s.ode(7, (518, 520), [523, 526, 529, 532]),
                    8: s.ode(8, (570, 572), [575, 578, 582, 585]),
                    9: s.ode(9, (614, 616), [620, 623, 627, 630]),
                }}

    matins = {
        'order': ['troparia', 'sessional_1', 'sessional_2', 'canon_rubric', 'canons', 'kontakia_ode3',
                  'sessional_ode3', 'kontakia_ode6', 'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer', 'closing_rubric'],
        # Printed "(Thrice)".
        'troparia': [
            t(204, 208, 'Troparion of the forefeast at God is the Lord', sl=203, label='of_the_feast', saint=FF),
        ],
        'sessional_1': [
            t(211, 214, 'Sessional 1', sl=209, sm=210, label='plain', saint=FF),
            # "in the same melody": Tone I.
            t(216, 219, 'Sessional 1, at Glory, Both now', sl=215, label=['glory', 'both_now'], saint=FF, tone=1),
        ],
        'sessional_2': [
            t(222, 226, 'Sessional 2', sl=220, sm=221, label='plain', saint=FF),
            # "in the same melody": Tone III.
            t(228, 231, 'Sessional 2, at Glory, Both now', sl=227, label=['glory', 'both_now'], saint=FF, tone=3),
        ],
        'canon_rubric': r(232, 233, 'Canon rubric'),
        'canons': [canon_ff, canon_ma, canon_sy],
        # A kontakion of the forefeast after Ode III (Tone II) and another after Ode VI (Tone IV).
        'kontakia_ode3': [
            t(322, 325, 'Kontakion of the forefeast (after Ode III)', sl=320, sm=321, label='plain', saint=FF),
        ],
        'sessional_ode3': [
            t(328, 332, 'Ode III sessional of the holy martyrs', sl=326, sm=327, label='plain', saint=MA),
            t(335, 338, 'Ode III sessional of the venerable one', sl=333, sm=334, label='glory', saint=SY),
            t(341, 344, 'Ode III sessional of the forefeast', sl=339, sm=340, type='of_the_feast', saint=FF,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(477, 478, 'Kontakion of the forefeast (after Ode VI)', sl=476, label='plain', saint=FF),
            t(479, 486, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FF),
        ],
        'exapostilarion': t(633, 636, 'Exapostilarion of the forefeast', sl=631, sm=632, label='plain', saint=FF),
        'exapostilarion_closer': t(639, 641, 'Another Exapostilarion', sl=637, sm=638, type='of_the_feast', saint=FF,
                                   label=['glory', 'both_now', 'of_the_feast']),
        # "4 Stichera, in Tone VI".
        'praises_rubric': r(642, 642, 'Praises rubric'),
        'praises': s.seq(644, [648, 652, 656, 662], 'Praises', sm=643, label='plain', first={'tone': 6}, saint=FF),
        # "Glory ..., in the same melody" and "Both now ..., in the same melody": Tone VI.
        'praises_glory': t(664, 667, 'Praises Glory', sl=663, saint=FF, tone=6),
        'praises_closer': t(669, 672, 'Praises Both now', sl=668, type='of_the_feast', saint=FF, tone=6),
        # "these Stichera, in Tone II".
        'aposticha_rubric': r(673, 673, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(675, 676, 'Matins Aposticha 1', sm=674, tone=2, saint=FF),
            verse(677, 678, 'Matins Aposticha verse 1'),
            plain(679, 680, 'Matins Aposticha 2', sm=674, saint=FF),
            verse(681, 681, 'Matins Aposticha verse 2'),
            plain(682, 683, 'Matins Aposticha 3', sm=674, saint=FF),
        ],
        'aposticha_closer': t(685, 689, 'Matins Aposticha Glory, Both now', sl=684, type='of_the_feast', saint=FF,
                              composer='Anatolius'),
        'closing_rubric': r(690, 691, 'After It is good to give thanks: Trisagion, Troparion, Litanies, Dismissal'),
    }
    assert same(vespers['troparia'][0], matins['troparia'][0]), 'troparion of the forefeast: sites diverge'

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'theophany',
        'name': 'the holy Martyrs Theopemptus and Theonas; the Venerable Syncletica',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'simple',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE EVE OF THEOPHANY: the forefeast with the Martyrs Theopemptus and Theonas and the Venerable '
                 'Syncletica. One entry, items tagged with `saint`. ODS vol. III has three entries for 5 January '
                 '(ods3-0105-mon-fri p121, -sat p122, -sun p118); none states a rank. Rank word by the 1.1 waterfall, '
                 'step 6: a DOUBLE COMMEMORATION (three stichera for each of two saints, none of the forefeast at '
                 '"Lord, I have cried", no doxology), so `simple`, section 2G1; the ORDER of the day is vol. III\'s, '
                 'not the general rule\'s. This file prints Vespers, Compline and Matins and NO Liturgy: on a weekday '
                 'the Liturgy of the Eve is joined to the Vespers of the feast (file 01-06), and the Royal Hours are '
                 'file 01-05A. The troparion of the forefeast here is the Eve\'s own, "At one time the River Jordan", '
                 'and no troparion or kontakion of the saints is printed. AT COMPLINE a full canon of the forefeast '
                 'in Tone VI (acrostic "On this day I hymn the great Sabbath"), the irmoi chanted twice and the '
                 'troparia "repeated to make up the number 6"; the label of the irmos of Ode VIII is printed "Irmos" '
                 'with no colon; after Ode IX "the Irmos is chanted again"; stored in `compline`; no service of the '
                 'tool uses Compline. Matins: God is the Lord, the troparion "(Thrice)"; three canons, the '
                 'forefeast\'s in Tone I "with 6 Troparia, including the Irmos", the martyrs\' in Tone VII and the '
                 'venerable one\'s in Tone II "with 4" each; a kontakion of the forefeast in Tone II after Ode III '
                 'and another, with its ikos, in Tone IV after Ode VI; stichera on the Praises and an aposticha '
                 'whose doxasticon is by Anatolius.'),
        'vespers': vespers, 'compline': compline, 'matins': matins,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins']
