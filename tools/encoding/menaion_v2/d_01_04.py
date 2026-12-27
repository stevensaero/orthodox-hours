# 01-04.pdf — THE FORE-FEAST OF THE ENLIGHTENMENT. THE SYNAXIS OF THE SEVENTY APOSTLES. THE
# COMMEMORATION OF OUR VENERABLE FATHER THEOCTISTUS OF CUOMO IN SICILY. ONE printed service:
# one entry, items tagged `saint`. AT COMPLINE a full canon of the forefeast (Odes I, III-IX),
# Tone VI. Three canons at Matins. ODS vol. III has no entry for 4 January.
# Boundaries read off the extracted page, 26 Dec 2026.
from daily_lib import Src, same

FF, AP, TH = 'forefeast', 'Seventy Apostles', 'Theoctistus'

def build():
    s = Src('01-04')
    t, r = s.t, s.r
    s.mark(7, 77, 194, 713)
    # The ODE headings of Compline. Line 144 is printed with every letter doubled
    # ("OODDEE VVIIII"): the heading of Ode VII.
    assert s.raw(144) == 'OODDEE VVIIII', s.raw(144)
    s.mark(80, 96, 108, 124, 134, 144, 159, 178)
    s.mark(78, 79)
    s.mark(230, 279, 355, 400, 447, 497, 551, 600)
    labels = {'Canon of the forefeast': [280, 356, 401, 448, 498, 552, 601],
              'Canon of the holy apostles': [293, 367, 413, 463, 513, 564, 616],
              'Canon of the venerable one': [309, 384, 430, 478, 534, 584, 639]}
    for text, ns in labels.items():
        for n in ns:
            assert s.raw(n) == text, (n, s.raw(n))
        s.mark(*ns)
    s.mark(231, 242, 243, 262)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        # "6 Stichera: 3 of the holy apostles, in Tone IV" and "3 Stichera of the venerable one,
        # in Tone II".
        'lic_rubric': r(8, 8, 'LIC rubric'),
        'lic': s.seq(10, [13, 17, 21], 'LIC (apostles)', sm=9, label='plain', first={'tone': 4}, saint=AP)
               + s.seq(24, [28, 33, 38], 'LIC (venerable one)', sl=22, sm=23, label='plain', first={'tone': 2}, saint=TH),
        'lic_closer': t(41, 44, 'LIC Glory, Both now', sl=40, type='of_the_feast', saint=FF),
        # "these Stichera, in Tone VIII".
        'aposticha_rubric': r(45, 45, 'Aposticha rubric'),
        'aposticha': [
            plain(47, 50, 'Aposticha 1', sm=46, tone=8, saint=FF),
            verse(51, 52, 'Aposticha verse 1'),
            plain(53, 56, 'Aposticha 2', sm=46, saint=FF),
            verse(57, 57, 'Aposticha verse 2'),
            plain(58, 61, 'Aposticha 3', sm=46, saint=FF),
        ],
        'aposticha_closer': t(63, 66, 'Aposticha Glory, Both now', sl=62, type='of_the_feast', saint=FF),
        'troparia': [
            t(68, 69, 'Troparion of the holy apostles at Vespers', sl=67, label='plain', saint=AP),
            t(71, 75, 'Troparion of the forefeast at Vespers', sl=70, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
    }

    # COMPLINE: a canon of the forefeast. Lines 78-79 are its title, with its rubric ("the
    # Irmoi whereof are repeated twice, with 6 Troparia"); two or three troparia are printed.
    def code(n, irmos, ends, extra=()):
        items, a = [], irmos[1] + 1
        for i, b in enumerate(ends, 1):
            while s.lines[a - 1].startswith('===== PAGE'):
                a += 1
            items.append(plain(a, b, 'Compline Ode %d troparion %d' % (n, i)))
            a = b + 1
        return {'irmos': t(irmos[0], irmos[1], 'Compline Ode %d irmos' % n, pre='Irmos: '), 'items': items + list(extra)}
    assert 'I chant the long hymn of Great Thursday' in s.raw(78, 79)
    ccanon = {
        'title': s.raw(78, 79), 'acrostic': 'I chant the long hymn of Great Thursday', 'tone': 6,
        'odes': {
            1: code(1, (81, 85), [88, 92, 95]),
            3: code(3, (97, 101), [104, 107]),
            4: code(4, (109, 111), [115, 120, 123]),
            5: code(5, (125, 127), [130, 133]),
            6: code(6, (135, 137), [140, 143]),
            7: code(7, (145, 147), [150, 154, 158]),
            8: code(8, (160, 164), [169, 173, 177]),
            9: code(9, (179, 182), [185, 188, 191],
                    extra=[rub(192, 192, 'Then again, the Irmos is sung')]),
        }}
    compline = {'order': ['canon'], 'canon': ccanon}

    canon_ff = {'title': s.raw(231), 'tone': 6, 'acrostic': 'the Greek alphabet',
                'odes': {
                    1: s.ode(1, (232, 234), [236, 238, 241]),
                    3: s.ode(3, (281, 283), [286, 289, 292]),
                    4: s.ode(4, (357, 358), [361, 364, 366]),
                    5: s.ode(5, (402, 404), [407, 410, 412]),
                    6: s.ode(6, (449, 451), [453, 456, 459, 462]),
                    7: s.ode(7, (499, 501), [504, 509, 512]),
                    8: s.ode(8, (553, 555), [558, 561, 563]),
                    9: s.ode(9, (602, 605), [608, 611, 615]),
                }}
    canon_ap = {'title': s.raw(242, 243), 'composer': 'Joseph', 'tone': 4,
                'acrostic': 'Let me praise the second circle of Christ’s disciples',
                'odes': {
                    1: s.ode(1, (244, 246), [249, 252, 255, 258, 261]),
                    3: s.ode(3, (294, 296), [299, 301, 304, 307]),
                    4: s.ode(4, (368, 370), [372, 375, 378, 380, 383]),
                    5: s.ode(5, (414, 416), [419, 422, 425, 429]),
                    6: s.ode(6, (464, 466), [469, 472, 474, 477]),
                    7: s.ode(7, (514, 517), [520, 523, 526, 529, 533]),
                    8: s.ode(8, (565, 568), [571, 574, 578, 582]),
                    9: s.ode(9, (617, 620), [624, 627, 630, 634, 638]),
                }}
    assert 'Let me praise the second circle' in s.raw(242, 243)
    canon_th = {'title': s.raw(262), 'tone': 2,
                'odes': {
                    1: s.ode(1, (263, 265), [268, 272, 275, 278]),
                    3: s.ode(3, (310, 313), [316, 319, 322, 325]),
                    4: s.ode(4, (385, 387), [391, 393, 396, 399]),
                    5: s.ode(5, (431, 433), [436, 439, 442, 446]),
                    6: s.ode(6, (479, 480), [482, 484, 487]),
                    7: s.ode(7, (535, 537), [540, 543, 547, 550]),
                    8: s.ode(8, (585, 587), [590, 593, 596, 599]),
                    9: s.ode(9, (640, 642), [645, 648, 651, 654]),
                }}

    matins = {
        'order': ['troparia', 'sessional_1', 'sessional_2', 'canon_rubric', 'canons', 'kontakia_ode3',
                  'sessional_ode3', 'kontakia_ode6', 'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer'],
        # The forefeast's first; Glory, of the apostles; "Now and ever ..., the Troparion of the
        # forefeast (Once)".
        'troparia': [
            t(196, 200, 'Troparion of the forefeast at God is the Lord', sl=195, label='of_the_feast', saint=FF),
            t(202, 203, 'Troparion of the holy apostles at God is the Lord', sl=201, label='glory', saint=AP),
            rub(204, 204, 'Now and ever, the Troparion of the forefeast (Once)'),
        ],
        'sessional_1': [
            t(207, 210, 'Sessional 1', sl=205, sm=206, label='plain', saint=FF),
            t(213, 216, 'Sessional 1, at Glory, Both now', sl=211, sm=212, label=['glory', 'both_now'], saint=FF),
        ],
        'sessional_2': [
            t(219, 221, 'Sessional 2', sl=217, sm=218, label='plain', saint=FF),
            t(223, 226, 'Sessional 2, at Glory, Both now', sl=222, label=['glory', 'both_now'], saint=FF),
        ],
        'canon_rubric': r(227, 228, 'Canon rubric'),
        'canons': [canon_ff, canon_ap, canon_th],
        'kontakia_ode3': [
            t(328, 329, 'Kontakion of the forefeast (after Ode III)', sl=326, sm=327, label='plain', saint=FF),
            t(330, 336, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FF),
        ],
        'sessional_ode3': [
            t(339, 341, 'Ode III sessional of the holy apostles', sl=337, sm=338, label='plain', saint=AP),
            t(344, 348, 'Ode III sessional of the venerable one', sl=342, sm=343, label='glory', saint=TH),
            t(351, 354, 'Ode III sessional, at Both now', sl=350, type='of_the_feast', saint=FF,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(490, 492, 'Kontakion of the holy apostles (after Ode VI)', sl=488, sm=489, label='plain', saint=AP),
            t(493, 496, 'Ikos of the holy apostles', pre='Ikos: ', label='plain', saint=AP),
        ],
        'exapostilarion': t(657, 660, 'Exapostilarion of the holy apostles', sl=655, sm=656, label='plain', saint=AP),
        'exapostilarion_closer': t(664, 666, 'Exapostilarion of the forefeast', sl=662, sm=663, type='of_the_feast',
                                   saint=FF, label=['glory', 'both_now', 'of_the_feast']),
        # "4 Stichera, in Tone VI".
        'praises_rubric': r(667, 667, 'Praises rubric'),
        'praises': s.seq(669, [672, 677, 681, 685], 'Praises', sm=668, label='plain', first={'tone': 6}, saint=FF),
        # "Glory ..., in the same melody" and "Both now ..., in the same melody": Tone VI.
        'praises_glory': t(687, 690, 'Praises Glory', sl=686, saint=FF, tone=6),
        'praises_closer': t(692, 696, 'Praises Both now', sl=691, type='of_the_feast', saint=FF, tone=6),
        # "these Stichera, in Tone II".
        'aposticha_rubric': r(697, 697, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(699, 700, 'Matins Aposticha 1', sm=698, tone=2, saint=FF),
            verse(702, 703, 'Matins Aposticha verse 1'),
            plain(704, 705, 'Matins Aposticha 2', sm=698, saint=FF),
            verse(706, 706, 'Matins Aposticha verse 2'),
            plain(707, 708, 'Matins Aposticha 3', sm=698, saint=FF),
        ],
        # "in the same melody": Tone II.
        'aposticha_closer': t(710, 711, 'Matins Aposticha Glory, Both now', sl=709, type='of_the_feast', saint=FF, tone=2),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimenon', 'prokeimenon_verse',
                  'epistle', 'alleluia', 'alleluia_verse', 'gospel', 'communion_verse'],
        # "8 Troparia: 4 from ODE III of the canon of the forefeast, and 4 from ODE VI of the
        # canon of the holy apostles": Ode III has three troparia, the first printed "(Twice)".
        'beatitudes_rubric': r(714, 715, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 716, 718), ('t', 719, 721), ('t', 722, 724), ('t', 725, 726), ('t', 727, 729),
                             ('t', 730, 731), ('theot', 732, 734)], 'Beatitude'),
        'troparia': [
            t(736, 740, 'Troparion of the forefeast at Liturgy', sl=735, label='of_the_feast', saint=FF),
            t(742, 743, 'Troparion of the holy apostles at Liturgy', sl=741, label='plain', saint=AP),
        ],
        'kontakia': [
            t(745, 747, 'Kontakion of the holy apostles at Liturgy', sl=744, label='glory', saint=AP),
            t(749, 750, 'Kontakion of the forefeast at Liturgy', sl=748, label=['both_now', 'of_the_feast'], saint=FF),
        ],
        'prokeimenon': t(752, 753, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone VIII: ', tone=8, saint=AP),
        'prokeimenon_verse': verse(754, 755, 'Liturgy Prokeimenon verse'),
        # The heading prints no pericope number.
        'epistle': s.reading(756, 766, 'Epistle', 'EPISTLE TO THE ROMANS,', '(ROM 8: 8-14)',
                             {'book': 'Romans', 'chapter': 8, 'verses': '8-14'}),
        'alleluia': t(767, 768, 'Alleluia', pre='Alleluia, in Tone I: ', tone=1, saint=AP),
        'alleluia_verse': verse(769, 769, 'Alleluia verse'),
        'gospel': s.reading(770, 792, 'Gospel', 'GOSPEL ACCORDING TO ST. LUKE,', '§50 (LK 10:1-15)',
                            {'book': 'Luke', 'chapter': 10, 'verses': '1-15', 'pericope_number': 50}),
        'communion_verse': t(793, 794, 'Communion Verse', pre='Communion Verse: ', saint=AP),
    }
    ff3 = canon_ff['odes'][3]['items']; ap6 = canon_ap['odes'][6]['items']
    for i in range(3):
        assert same(liturgy['beatitudes'][i], ff3[i]), ('Beatitude differs from Ode III of the forefeast', i)
    for i in range(4):
        assert same(liturgy['beatitudes'][3 + i], ap6[i]), ('Beatitude differs from Ode VI of the apostles', i)
    assert same(vespers['troparia'][1], matins['troparia'][0], liturgy['troparia'][0]), 'troparion of the forefeast: sites diverge'
    # The troparion of the apostles is printed in one wording at Vespers and Matins ("entreat the
    # Merciful God", no full stop) and in another at Liturgy ("beseech the merciful God"); each
    # site is stored as printed.
    assert same(vespers['troparia'][0], matins['troparia'][1]), 'troparion of the apostles: Vespers and Matins diverge'
    assert not same(vespers['troparia'][0], liturgy['troparia'][1]) and 'beseech the merciful God' in liturgy['troparia'][1]['text']
    assert same(matins['kontakia_ode6'][0], liturgy['kontakia'][0]), 'kontakion of the apostles: sites diverge'
    assert same(matins['kontakia_ode3'][0], liturgy['kontakia'][1]), 'kontakion of the forefeast: sites diverge'

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'theophany',
        'name': 'the Synaxis of the Seventy Apostles; our venerable father Theoctistus of Cuomo in Sicily',
        'title': s.node(s.raw(3, 6), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('The forefeast of Theophany with the Synaxis of the Seventy Apostles and the Venerable Theoctistus: '
                 'one entry, items tagged with `saint`. Rank word by Bill\'s ruling of 14 Nov 2026 (a forefeast day '
                 'with 3 + 3 stichera and no doxology is `six_stichera`); Fekula 2G1. ODS vol. III has no entry for 4 '
                 'January. Vespers: 3 stichera of the apostles (Tone IV) and 3 of the venerable one (Tone II); the '
                 'troparion of the apostles and of the forefeast (none of the venerable one is printed). AT COMPLINE a '
                 'full canon of the forefeast in Tone VI (Odes I, III to IX), "the Irmoi whereof are repeated twice, '
                 'with 6 Troparia", two or three printed; the heading of its Ode VII is printed with every letter '
                 'doubled ("OODDEE VVIIII"); after Ode IX the irmos again; stored in `compline`; no service of the tool '
                 'uses Compline. Matins: three canons, the forefeast\'s in Tone VI "with 6 Troparia, including its '
                 'Irmos", the apostles\' by Joseph in Tone IV and the venerable one\'s in Tone II, "with 4" each; the '
                 'kontakion and ikos of the forefeast after Ode III, of the apostles after Ode VI; stichera on the '
                 'Praises and an aposticha, no Great Doxology. At "God is the Lord" the last rubric reads "Now and '
                 'ever" where the page elsewhere prints "Both now". At Liturgy the Beatitudes rubric appoints 4 from '
                 'Ode III of the forefeast, which has three troparia: the first is printed "(Twice)". The troparion of '
                 'the apostles is printed in one wording at Vespers and Matins and in another at Liturgy; each site is '
                 'kept as printed. The Epistle heading prints no pericope number.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
