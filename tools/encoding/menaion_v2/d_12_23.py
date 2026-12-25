# 12-23.pdf — FOREFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE 10 HOLY MARTYRS OF
# CRETE. ONE printed service: one entry, items tagged `saint`. AT COMPLINE a Triodion
# (Odes V, VIII, IX), Tone VI. Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, MA = 'forefeast', 'Martyrs of Crete'

def build():
    s = Src('12-23')
    t, r = s.t, s.r
    s.mark(5, 86, 148, 529)
    s.mark(91, 108, 130)
    s.mark(180, 212, 261, 286, 315, 353, 383, 421)
    fe_labels = [213, 262, 287, 316, 354, 384, 422]
    ma_labels = [227, 275, 300, 327, 365, 404, 439]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    # Printed "Canon of the of the holy martyrs" at every ode after the first (doubled "of the").
    for n in ma_labels:
        assert s.raw(n) == 'Canon of the of the holy martyrs', (n, s.raw(n))
    s.mark(*fe_labels, *ma_labels)
    s.mark(90, 181, 182, 196, 197)

    fe_sites = [t(80, 84, 'a'), t(150, 154, 'b'), t(553, 557, 'c')]
    for x in fe_sites:
        x.pop('repeat', None)
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(74, 77, 'a'), t(156, 159, 'b'), t(559, 562, 'c')), 'troparion of the martyrs: sites diverge'
    assert same(t(343, 345, 'a'), t(564, 566, 'b')), 'kontakion of the martyrs: sites diverge'
    assert same(t(105, 107, 'a'), t(241, 243, 'b'), t(569, 571, 'c')), 'kontakion of the forefeast: sites diverge'

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia'],
        'lic_rubric': r(6, 6, 'LIC rubric'),
        # "And 3 Stichera of the holy martyrs, in the same melody": Tone IV.
        'lic': s.seq(8, [11, 16, 20], 'LIC', sm=7, label='plain', first={'tone': 4}, saint=FE)
               + s.seq(22, [25, 29, 33], 'LIC (martyrs)', sl=21, label='plain', first={'tone': 4}, saint=MA),
        # Printed "Glory ..., in Tone III:" with no type; the hymn is of the martyrs and the forefeast.
        'lic_glory': t(35, 40, 'LIC Glory', sl=34, saint=MA),
        'lic_closer': t(43, 48, 'LIC Both now', sl=42, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(49, 49, 'Aposticha rubric'),
        'aposticha': [
            t(51, 53, 'Aposticha 1', sm=50, label='plain', tone=6, saint=FE),
            t(54, 55, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(56, 58, 'Aposticha 2', sm=50, label='plain', saint=FE),
            t(59, 60, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(61, 63, 'Aposticha 3', sm=50, label='plain', saint=FE),
        ],
        'aposticha_glory': t(65, 66, 'Aposticha Glory', sl=64, saint=MA),
        'aposticha_closer': t(68, 72, 'Aposticha Both now', sl=67, type='of_the_feast', saint=FE),
        'troparia': [
            t(74, 77, 'Troparion of the holy martyrs', sl=73, label='plain', saint=MA),
            t(80, 84, 'Troparion of the forefeast', sl=79, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
    }

    def plain(a, b, d):
        return t(a, b, d, label='plain')
    triodion = {
        'title': s.raw(90), 'tone': 6,
        'odes': {
            5: {'irmos': t(92, 95, 'Triodion Ode 5 irmos', pre='Irmos: '),
                'items': [plain(96, 98, 'Triodion Ode 5 troparion 1'), plain(99, 101, 'Triodion Ode 5 troparion 2')]},
            8: {'irmos': t(109, 112, 'Triodion Ode 8 irmos', pre='Irmos: '),
                'items': [plain(113, 116, 'Triodion Ode 8 troparion 1'), plain(117, 120, 'Triodion Ode 8 troparion 2'),
                          plain(121, 124, 'Triodion Ode 8 troparion 3'), plain(126, 129, 'Triodion Ode 8 troparion 4')]},
            9: {'irmos': t(131, 133, 'Triodion Ode 9 irmos', pre='Irmos: '),
                'items': [plain(134, 136, 'Triodion Ode 9 troparion 1'), plain(137, 139, 'Triodion Ode 9 troparion 2'),
                          plain(140, 142, 'Triodion Ode 9 troparion 3'), plain(143, 145, 'Triodion Ode 9 troparion 4'),
                          t(146, 146, 'The Irmos is repeated, followed by a prostration', device=False, label='rubric')]},
        }}
    compline = {
        'order': ['frame_rubric', 'canon', 'kontakion_rubric', 'kontakion'],
        'frame_rubric': r(87, 89, 'We chant a Triodion'),
        'canon': triodion,
        # After Ode V of the Triodion.
        'kontakion_rubric': r(102, 102, 'Lord, have mercy! (Thrice), Glory, Both now'),
        'kontakion': t(105, 107, 'Kontakion of the forefeast at Compline', sl=103, sm=104, saint=FE),
    }

    canon_fe = {'title': s.raw(181, 182), 'composer': 'Joseph', 'tone': 6,
                'acrostic': 'the (Greek) alphabet',
                'odes': {
                    1: s.ode(1, (183, 186), [190, 192, 195]),
                    3: s.ode(3, (214, 216), [219, 222, 225]),
                    4: s.ode(4, (263, 265), [268, 271, 274]),
                    5: s.ode(5, (288, 291), [293, 296, 299]),
                    6: s.ode(6, (317, 319), [321, 324, 326]),
                    7: s.ode(7, (355, 357), [360, 362, 364]),
                    8: s.ode(8, (385, 389), [394, 398, 403]),
                    9: s.ode(9, (423, 426), [430, 434, 438]),
                }}
    canon_ma = {'title': s.raw(196, 197), 'composer': 'George', 'tone': 2,
                'acrostic': 'contained in the Theotokia',
                'odes': {
                    1: s.ode(1, (198, 200), [202, 204, 206, 208, 211]),
                    3: s.ode(3, (228, 229), [232, 235, 238]),
                    4: s.ode(4, (276, 277), [279, 281, 283, 285]),
                    5: s.ode(5, (301, 302), [306, 309, 311, 314]),
                    6: s.ode(6, (328, 329), [331, 333, 336, 339]),
                    7: s.ode(7, (366, 369), [372, 375, 379, 382]),
                    8: s.ode(8, (405, 407), [410, 414, 417, 420]),
                    9: s.ode(9, (440, 443), [446, 450, 453, 456]),
                }}

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer'],
        'god_is_lord_rubric': r(149, 149, 'God is the Lord rubric'),
        'troparia': [
            t(150, 154, 'Troparion of the forefeast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(149).rstrip(':')),
            t(156, 159, 'Troparion of the holy martyrs at God is the Lord', sl=155, label='glory', saint=MA),
        ],
        'troparia_closing_rubric': r(160, 160, 'Both now, that of the forefeast (Once)'),
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(163, 166, 'Sessional 1', sl=161, sm=162, label='plain', saint=FE),
            t(167, 167, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(170, 176, 'Sessional 2', sl=168, sm=169, label='plain', saint=FE),
            t(177, 177, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(178, 179, 'Canon rubric'),
        'canons': [canon_fe, canon_ma],
        'kontakia_ode3': [
            t(241, 243, 'Kontakion of the forefeast (after Ode III)', sl=239, sm=240, label='plain', saint=FE),
            t(244, 249, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(252, 255, 'Ode III sessional', sl=250, sm=251, label='plain', saint=MA),
            # Printed "in the melody:" (for "in the same melody"): the melody, and so the tone,
            # of the hymn before it, Tone I. Set by hand.
            t(257, 260, 'Ode III sessional, of the forefeast', sl=256, type='of_the_feast', saint=FE, tone=1,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(343, 345, 'Kontakion of the holy martyrs (after Ode VI)', sl=341, sm=342, label='plain', saint=MA),
            t(346, 352, 'Ikos of the holy martyrs', pre='Ikos: ', label='plain', saint=MA),
        ],
        'exapostilarion': t(459, 462, 'Exapostilarion of the holy martyrs', sl=457, sm=458, label='plain', saint=MA),
        'exapostilarion_closer': t(465, 468, 'Exapostilarion of the forefeast', sl=463, sm=464,
                                   type='of_the_feast', saint=FE, label=['glory', 'both_now', 'of_the_feast']),
        'praises_rubric': r(469, 469, 'Praises rubric'),
        'praises': s.seq(471, [475, 479, 484, 489], 'Praises', sm=470, label='plain', first={'tone': 6}, saint=FE),
        'praises_glory': t(492, 495, 'Praises Glory', sl=490, sm=491, saint=FE),
        # "in the same melody": Tone VI.
        'praises_closer': t(497, 501, 'Praises Both now', sl=496, type='of_the_feast', saint=FE, tone=6),
        'aposticha_rubric': r(502, 502, 'Matins Aposticha rubric'),
        'aposticha': [
            t(504, 505, 'Matins Aposticha 1', sm=503, label='plain', tone=2, saint=FE),
            t(506, 507, 'Matins Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(508, 509, 'Matins Aposticha 2', sm=503, label='plain', saint=FE),
            t(510, 511, 'Matins Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(512, 513, 'Matins Aposticha 3', sm=503, label='plain', saint=FE),
        ],
        'aposticha_glory': t(515, 519, 'Matins Aposticha Glory', sl=514, saint=MA),
        'aposticha_closer': t(522, 527, 'Matins Aposticha Both now', sl=521, type='of_the_feast', saint=FE),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(530, 531, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 532, 535), ('t', 536, 538), ('t', 539, 541), ('t', 542, 543), ('t', 544, 545),
                             ('t', 546, 548), ('theot', 549, 551)], 'Beatitude'),
        'troparia': [
            t(553, 557, 'Troparion of the forefeast at Liturgy', sl=552, label='plain', saint=FE),
            t(559, 562, 'Troparion of the holy martyrs at Liturgy', sl=558, label='plain', saint=MA),
        ],
        'kontakia': [
            t(564, 566, 'Kontakion of the holy martyrs at Liturgy', sl=563, label='plain', saint=MA),
            t(569, 571, 'Kontakion of the forefeast at Liturgy', sl=568, label='plain', saint=FE),
        ],
        'prokeimenon': t(572, 573, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': t(574, 575, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(576, 586, 'Epistle', 'EPISTLE TO THE EPHESIANS,', '§233 (6: 10-17)',
                             {'book': 'Ephesians', 'chapter': 6, 'verses': '10-17', 'pericope_number': 233}),
        'alleluia': t(587, 588, 'Alleluia', pre='Alleluia, in Tone IV: '),
        'alleluia_verse': t(589, 590, 'Alleluia verse', pre='Verse: ', label='refrain'),
        'gospel': s.reading(591, 600, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§106 (LK. 21:12-19)',
                            {'book': 'Luke', 'chapter': 21, 'verses': '12-19', 'pericope_number': 106}),
        'communion_verse': t(601, 602, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        'name': 'the ten holy Martyrs of Crete',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('The forefeast of the Nativity with the ten Martyrs of Crete: one entry, items tagged with `saint`. '
                 'Rank word by Bill\'s ruling of 14 Nov 2026 (a forefeast day with 3 + 3 stichera and no doxology is '
                 '`six_stichera`); Fekula 2G1. The troparion of the martyrs printed here is the general one ("In '
                 'their sufferings"). AT COMPLINE a Triodion in Tone VI (Odes V, VIII, IX; no acrostic named) with '
                 'the kontakion of the forefeast after Ode V and the irmos repeated with a prostration at the end; '
                 'stored in `compline`; no service of the tool uses Compline. Matins: God is the Lord, the troparion '
                 'of the forefeast Twice, and "(Once)" at Both now; each Psalter sessional is followed by "the '
                 'foregoing is repeated"; two canons, the forefeast\'s by Joseph in Tone VI "with 8 Troparia" and '
                 'the martyrs\' by George in Tone II "with 6" (its heading reads "Canon of the of the holy martyrs" '
                 'from Ode III on); the kontakion and ikos of the forefeast after Ode III, of the martyrs after Ode '
                 'VI; the sessional of the forefeast after Ode III is headed "in the melody" (tone set by hand, Tone '
                 'I); stichera on the Praises and an aposticha, no Great Doxology. At Liturgy the kontakion of the '
                 'forefeast is the same Tone III hymn as at Matins and Compline.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
