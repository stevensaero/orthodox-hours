# 12-22.pdf — FOREFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE HOLY GREAT-MARTYR
# ANASTASIA, THE DELIVERER FROM BONDAGE. ONE printed service: one entry, items tagged
# `saint`. AT COMPLINE a full canon of the forefeast (Odes I, III-IX), Tone VI.
# Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, AN = 'forefeast', 'Anastasia'

def build():
    s = Src('12-22')
    t, r = s.t, s.r
    s.mark(6, 90, 215, 594)
    s.mark(93, 110, 122, 138, 149, 159, 173, 196)   # the ODE headings of Compline
    s.mark(243, 277, 334, 359, 387, 431, 464, 495)
    fe_labels = [278, 335, 360, 388, 432, 465, 496]
    an_labels = [294, 348, 376, 402, 449, 481, 514]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    for n in an_labels:
        assert s.raw(n) == 'Canon of the holy great-martyr', (n, s.raw(n))
    s.mark(*fe_labels, *an_labels)
    s.mark(244, 260, 261)

    fe_sites = [t(84, 88, 'a'), t(620, 624, 'b')]
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(76, 81, 'a'), t(626, 631, 'b')), 'troparion of the great-martyr: sites diverge'
    assert same(t(423, 425, 'a'), t(634, 636, 'b')), 'kontakion of the great-martyr: sites diverge'
    assert same(t(312, 314, 'a'), t(638, 640, 'b')), 'kontakion of the forefeast: sites diverge'

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia'],
        'lic_rubric': r(7, 7, 'LIC rubric'),
        'lic': s.seq(9, [12, 16, 20], 'LIC', sm=8, label='plain', first={'tone': 1}, saint=FE)
               + s.seq(23, [27, 32, 37], 'LIC (great-martyr)', sl=21, sm=22, label='plain', first={'tone': 8}, saint=AN),
        'lic_glory': t(39, 41, 'LIC Glory', sl=38, saint=AN),
        'lic_closer': t(44, 49, 'LIC Both now', sl=43, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(50, 50, 'Aposticha rubric'),
        'aposticha': [
            t(52, 53, 'Aposticha 1', sm=51, label='plain', tone=2, saint=FE),
            t(54, 55, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(56, 57, 'Aposticha 2', sm=51, label='plain', saint=FE),
            t(58, 59, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(60, 61, 'Aposticha 3', sm=51, label='plain', saint=FE),
        ],
        'aposticha_glory': t(63, 68, 'Aposticha Glory', sl=62, saint=AN),
        'aposticha_closer': t(70, 74, 'Aposticha Both now', sl=69, type='of_the_feast', saint=FE),
        'troparia': [
            t(76, 81, 'Troparion of the holy great-martyr', sl=75, label='plain', saint=AN),
            # "in the same tone": Tone IV.
            t(84, 88, 'Troparion of the forefeast', sl=83, label=['glory', 'both_now', 'of_the_feast'], saint=FE, tone=4),
        ],
    }

    # COMPLINE: a canon of the forefeast. Lines 91-92 run its title and a rubric together.
    run = s.raw(91, 92)
    cut = run.index('; The Irmos is chanted twice')
    s.mark(91, 92)
    def plain(a, b, d):
        return t(a, b, d, label='plain')
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')
    def code(n, irmos, ends, extra=()):
        items, a = [], irmos[1] + 1
        for i, b in enumerate(ends, 1):
            while s.lines[a - 1].startswith('===== PAGE'):
                a += 1
            items.append(plain(a, b, 'Compline Ode %d troparion %d' % (n, i)))
            a = b + 1
        return {'irmos': t(irmos[0], irmos[1], 'Compline Ode %d irmos' % n, pre='Irmos: '), 'items': items + list(extra)}
    ode8 = code(8, (174, 178), [182, 186])
    ode8['items'] += [
        rub(187, 187, 'Instead of Glory, We bless Father, Son and Holy Spirit'),
        plain(188, 192, 'Compline Ode 8 troparion 3'),
        rub(193, 194, 'Then both choirs chant together: We praise, we bless'),
        rub(195, 195, 'And we chant again the Irmos'),
    ]
    ccanon = {
        'title': run[:cut], 'acrostic': 'I chant the hymn of great Thursday', 'tone': 6,
        'odes': {
            1: code(1, (94, 98), [101, 105, 109]),
            3: code(3, (111, 114), [117, 121]),
            4: code(4, (123, 126), [131, 134, 137]),
            5: code(5, (139, 141), [144, 148]),
            6: code(6, (150, 152), [155, 158]),
            7: code(7, (160, 162), [166, 169, 172]),
            8: ode8,
            9: code(9, (197, 200), [204, 207, 211],
                    extra=[rub(212, 212, 'And we chant again the Irmos'), rub(213, 213, 'And a prostration')]),
        }}
    assert 'I chant the hymn of great Thursday' in run
    compline = {
        'order': ['frame_rubric', 'canon'],
        'frame_rubric': s.node(run[cut + 2:], 92, 'The Irmos is chanted twice, followed by 6 Troparia'),
        'canon': ccanon,
    }

    canon_fe = {'title': s.raw(244), 'tone': 6,
                'odes': {
                    1: s.ode(1, (245, 247), [250, 252, 256, 259]),
                    3: s.ode(3, (279, 281), [283, 286, 289, 292]),
                    4: s.ode(4, (336, 337), [339, 341, 344, 347]),
                    5: s.ode(5, (361, 363), [365, 368, 371, 375]),
                    6: s.ode(6, (389, 391), [393, 396, 399, 401]),
                    7: s.ode(7, (433, 435), [438, 441, 444, 447]),
                    8: s.ode(8, (466, 468), [471, 474, 477, 480]),
                    9: s.ode(9, (497, 500), [503, 506, 510, 513]),
                }}
    canon_an = {'title': s.raw(260, 261), 'composer': 'Joseph', 'tone': 8,
                'acrostic': 'I hymn thee with love, O martyr Anastasia',
                'odes': {
                    1: s.ode(1, (262, 264), [267, 270, 273, 276]),
                    3: s.ode(3, (295, 297), [300, 303, 306, 309]),
                    4: s.ode(4, (349, 350), [352, 354, 356, 358]),
                    5: s.ode(5, (377, 378), [380, 382, 384, 386]),
                    6: s.ode(6, (403, 406), [409, 413, 416, 420]),
                    7: s.ode(7, (450, 452), [455, 458, 460, 463]),
                    8: s.ode(8, (482, 483), [485, 489, 491, 494]),
                    9: s.ode(9, (515, 517), [519, 521, 523, 526]),
                }}
    assert 'I hymn thee with love, O martyr Anastasia' in s.raw(260, 261).replace('  ', ' ')

    matins = {
        # No "God is the Lord" rubric and no troparia are printed at Matins on this page.
        'order': ['sessional_1', 'sessional_2', 'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3',
                  'kontakia_ode6', 'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer'],
        'sessional_1': [
            t(218, 222, 'Sessional 1', sl=216, sm=217, label='plain', saint=FE),
            t(225, 228, 'Sessional 1, at Glory, Both now', sl=223, sm=224, label=['glory', 'both_now'], saint=FE),
        ],
        'sessional_2': [
            t(231, 234, 'Sessional 2', sl=229, sm=230, label='plain', saint=FE),
            t(237, 240, 'Sessional 2, at Glory, Both now', sl=235, sm=236, label=['glory', 'both_now'], saint=FE),
        ],
        'canon_rubric': r(241, 242, 'Canon rubric'),
        'canons': [canon_fe, canon_an],
        'kontakia_ode3': [
            t(312, 314, 'Kontakion of the forefeast (after Ode III)', sl=310, sm=311, label='plain', saint=FE),
            t(315, 320, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(323, 326, 'Ode III sessional', sl=321, sm=322, label='plain', saint=AN),
            t(329, 332, 'Ode III sessional, of the forefeast', sl=327, sm=328, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(423, 425, 'Kontakion of the holy great-martyr (after Ode VI)', sl=421, sm=422, label='plain', saint=AN),
            t(426, 430, 'Ikos of the holy great-martyr', pre='Ikos: ', label='plain', saint=AN),
        ],
        'exapostilarion': t(529, 532, 'Exapostilarion of the holy great-martyr', sl=527, sm=528, label='plain', saint=AN),
        'exapostilarion_closer': t(534, 536, 'Exapostilarion of the forefeast', sl=533, type='of_the_feast', saint=FE,
                                   label=['glory', 'both_now', 'of_the_feast']),
        'praises_rubric': r(537, 537, 'Praises rubric'),
        'praises': s.seq(539, [542, 547, 551, 555], 'Praises', sm=538, label='plain', first={'tone': 6}, saint=FE),
        # "in the same melody": Tone VI.
        'praises_glory': t(557, 561, 'Praises Glory', sl=556, saint=FE, tone=6),
        'praises_closer': t(565, 569, 'Praises Both now', sl=563, sm=564, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(570, 570, 'Matins Aposticha rubric'),
        'aposticha': [
            t(572, 573, 'Matins Aposticha 1', sm=571, label='plain', tone=2, saint=FE),
            t(574, 575, 'Matins Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(576, 577, 'Matins Aposticha 2', sm=571, label='plain', saint=FE),
            t(578, 579, 'Matins Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(580, 581, 'Matins Aposticha 3', sm=571, label='plain', saint=FE),
        ],
        'aposticha_glory': t(583, 586, 'Matins Aposticha Glory', sl=582, saint=AN),
        'aposticha_closer': t(588, 592, 'Matins Aposticha Both now, of the forefeast', sl=587,
                              type='of_the_feast', saint=FE),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(595, 596, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 597, 599), ('t', 600, 602), ('t', 603, 605), ('t', 606, 608), ('t', 609, 611),
                             ('t', 612, 614), ('theot', 615, 618)], 'Beatitude'),
        'troparia': [
            t(620, 624, 'Troparion of the forefeast at Liturgy', sl=619, label='plain', saint=FE),
            t(626, 631, 'Troparion of the holy great-martyr at Liturgy', sl=625, label='plain', saint=AN),
        ],
        'kontakia': [
            t(634, 636, 'Kontakion of the holy great-martyr at Liturgy', sl=633, label='plain', saint=AN),
            t(638, 640, 'Kontakion of the forefeast at Liturgy', sl=637, label='plain', saint=FE),
        ],
        'prokeimenon': t(641, 641, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': t(642, 642, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(643, 651, 'Epistle', 'EPISTLE TO THE GALATIANS,', '§208 (GAL 3:23-29)',
                             {'book': 'Galatians', 'chapter': 3, 'verses': '23-29', 'pericope_number': 208}),
        'alleluia': t(652, 653, 'Alleluia', pre='Alleluia, in Tone I: '),
        'alleluia_verse': t(654, 655, 'Alleluia verse', pre='Verse: ', label='refrain'),
        # Printed "(LK 7:36-5O)", a letter O for the zero.
        'gospel': s.reading(656, 681, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§33 (LK 7:36-5O)',
                            {'book': 'Luke', 'chapter': 7, 'verses': '36-50', 'pericope_number': 33}),
        'communion_verse': t(682, 683, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy Great-martyr Anastasia, the Deliverer from Bondage',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('The forefeast of the Nativity with the Great-martyr Anastasia: one entry, items tagged with '
                 '`saint`. Rank word by Bill\'s ruling of 14 Nov 2026 (a forefeast day with 3 + 3 stichera and no '
                 'doxology is `six_stichera`); Fekula 2G1. The title prints "FORE FEAST" as two words. AT COMPLINE a '
                 'full canon of the forefeast in Tone VI (Odes I, III to IX), "the Irmos is chanted twice, followed '
                 'by 6 Troparia"; in Ode VIII the rubrics "Instead of Glory, We bless Father, Son and Holy Spirit" '
                 'and "Then both choirs chant together" and the irmos chanted again; after Ode IX the irmos again '
                 'and a prostration; stored in `compline`; no service of the tool uses Compline. Matins: NO "God is '
                 'the Lord" rubric and no troparia are printed there; two canons, the forefeast\'s in Tone VI "with '
                 '8 Troparia" and the great-martyr\'s by Joseph in Tone VIII "with 6"; the kontakion and ikos of the '
                 'forefeast after Ode III, of the great-martyr after Ode VI; stichera on the Praises and an '
                 'aposticha, no Great Doxology. At Liturgy the kontakion of the forefeast is the same Tone III hymn '
                 'as at Matins. The Gospel heading prints "(LK 7:36-5O)" with a letter O.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
