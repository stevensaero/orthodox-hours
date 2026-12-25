# 12-21A.pdf — FOREFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE HOLY MARTYR
# JULIANA OF NICOMEDIA (14 pages). A lettered file: a separate service of the day
# (Bill's ruling, 15 Nov 2026); 12-21 is the service of St. Peter of Kiev.
# ONE printed service: one entry, items tagged `saint`. AT COMPLINE a Triodion.
# Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, JU = 'forefeast', 'Juliana'

def build():
    s = Src('12-21A')
    t, r = s.t, s.r
    s.mark(5, 79, 135, 493)
    s.mark(84, 101, 118)
    s.mark(178, 210, 254, 282, 306, 346, 375, 406)
    fe_labels = [211, 255, 283, 307, 347, 376, 407]
    ju_labels = [223, 267, 295, 319, 359, 389, 421]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    for n in ju_labels:
        assert s.raw(n) == 'Canon of the holy martyr', (n, s.raw(n))
    s.mark(*fe_labels, *ju_labels)
    s.mark(83, 192, 193)

    fe_sites = [t(73, 77, 'a'), t(137, 141, 'b'), t(495, 499, 'c')]
    for x in fe_sites:
        x.pop('repeat', None)
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(66, 71, 'a'), t(143, 148, 'b'), t(501, 506, 'c')), 'troparion of the martyr: sites diverge'
    assert same(t(236, 239, 'a'), t(508, 511, 'b')), 'kontakion of the martyr: sites diverge'
    assert same(t(97, 100, 'a'), t(336, 339, 'b')), 'kontakion of the forefeast (Tone II): sites diverge'

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        'lic_rubric': r(6, 6, 'LIC rubric'),
        'lic': s.seq(8, [12, 17, 22], 'LIC', sm=7, label='plain', first={'tone': 4}, saint=FE)
               + s.seq(25, [28, 33, 37], 'LIC (martyr)', sl=23, sm=24, label='plain', first={'tone': 4}, saint=JU),
        'lic_closer': t(40, 44, 'LIC Glory, Both now, of the forefeast', sl=39, type='of_the_feast', saint=FE,
                        label=['glory', 'both_now', 'of_the_feast']),
        'aposticha_rubric': r(45, 45, 'Aposticha rubric'),
        'aposticha': [
            t(47, 48, 'Aposticha 1', sm=46, label='plain', tone=2, saint=FE),
            t(49, 50, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(51, 52, 'Aposticha 2', sm=46, label='plain', saint=FE),
            t(53, 54, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(55, 56, 'Aposticha 3', sm=46, label='plain', saint=FE),
        ],
        'aposticha_closer': t(58, 64, 'Aposticha Glory, Both now', sl=57, type='of_the_feast', saint=FE,
                              label=['glory', 'both_now', 'of_the_feast']),
        'troparia': [
            t(66, 71, 'Troparion of the holy martyr', sl=65, label='plain', saint=JU),
            # "in the same tone": Tone IV.
            t(73, 77, 'Troparion of the forefeast', sl=72, label=['glory', 'both_now', 'of_the_feast'], saint=FE, tone=4),
        ],
    }

    def plain(a, b, d):
        return t(a, b, d, label='plain')
    triodion = {
        'title': s.raw(83), 'acrostic': 'To the fourth', 'tone': 2,
        'odes': {
            3: {'irmos': t(85, 88, 'Triodion Ode 3 irmos', pre='Irmos: '),
                'items': [plain(89, 91, 'Triodion Ode 3 troparion 1'), plain(92, 94, 'Triodion Ode 3 troparion 2')]},
            8: {'irmos': t(102, 105, 'Triodion Ode 8 irmos', pre='Irmos: '),
                'items': [plain(106, 108, 'Triodion Ode 8 troparion 1'), plain(109, 112, 'Triodion Ode 8 troparion 2'),
                          plain(113, 116, 'Triodion Ode 8 troparion 3')]},
            9: {'irmos': t(119, 121, 'Triodion Ode 9 irmos', pre='Irmos: '),
                'items': [plain(122, 125, 'Triodion Ode 9 troparion 1'), plain(126, 129, 'Triodion Ode 9 troparion 2'),
                          plain(130, 133, 'Triodion Ode 9 troparion 3')]},
        }}
    assert 'To the fourth' in s.raw(83), s.raw(83)
    compline = {
        'order': ['frame_rubric', 'canon', 'kontakion_rubric', 'kontakion'],
        'frame_rubric': r(80, 82, 'We chant a Triodion'),
        'canon': triodion,
        # After Ode III of the Triodion.
        'kontakion_rubric': r(95, 95, 'Lord, have mercy! (Thrice) Glory, Both now'),
        'kontakion': t(97, 100, 'Kontakion of the forefeast at Compline', sl=96, saint=FE),
    }

    # Lines 175-177 run the rubric and the first canon's title together; cut at the sentence.
    run = s.raw(175, 177)
    cut = run.index(' Canon of the forefeast, the acrostic')
    canon_rubric = s.node(run[:cut], 175, 'Canon rubric')
    s.mark(175, 176, 177)
    canon_fe = {'title': run[cut + 1:], 'composer': 'Joseph', 'tone': 4,
                'acrostic': 'the (Greek) alphabet',
                'odes': {
                    1: s.ode(1, (179, 182), [185, 188, 191]),
                    3: s.ode(3, (212, 214), [217, 219, 222]),
                    4: s.ode(4, (256, 258), [260, 263, 266]),
                    5: s.ode(5, (284, 286), [289, 292, 294]),
                    6: s.ode(6, (308, 310), [313, 316, 318]),
                    7: s.ode(7, (348, 350), [353, 355, 358]),
                    8: s.ode(8, (377, 379), [382, 385, 388]),
                    9: s.ode(9, (408, 411), [414, 417, 420]),
                }}
    canon_ju = {'title': s.raw(192, 193), 'composer': 'Joseph', 'tone': 4,
                'acrostic': s.raw(192, 193).split('“')[1].split('”')[0],
                'odes': {
                    1: s.ode(1, (194, 196), [199, 202, 205, 208]),
                    3: s.ode(3, (224, 225), [227, 229, 231, 233]),
                    4: s.ode(4, (268, 270), [272, 275, 278, 281]),
                    5: s.ode(5, (296, 297), [299, 301, 303, 305]),
                    6: s.ode(6, (320, 322), [324, 327, 330, 333]),
                    7: s.ode(7, (360, 362), [364, 368, 371, 374]),
                    8: s.ode(8, (390, 392), [395, 398, 401, 404]),
                    9: s.ode(9, (422, 424), [427, 430, 432, 435, 438]),
                }}

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer'],
        'god_is_lord_rubric': r(136, 136, 'God is the Lord rubric'),
        'troparia': [
            t(137, 141, 'Troparion of the forefeast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(136).rstrip(':')),
            t(143, 148, 'Troparion of the holy martyr at God is the Lord', sl=142, label='glory', saint=JU),
        ],
        'troparia_closing_rubric': r(149, 149, 'Both now, that of the forefeast'),
        'sessional_1': [
            t(152, 155, 'Sessional 1', sl=150, sm=151, label='plain', saint=FE),
            t(158, 161, 'Sessional 1, another, at Glory, Both now', sl=156, sm=157, label=['glory', 'both_now'], saint=FE),
        ],
        'sessional_2': [
            t(164, 167, 'Sessional 2', sl=162, sm=163, label='plain', saint=FE),
            t(170, 173, 'Sessional 2, another, at Glory, Both now', sl=168, sm=169, label=['glory', 'both_now'], saint=FE),
        ],
        'canon_rubric': canon_rubric,
        'canons': [canon_fe, canon_ju],
        # After Ode III the kontakion of the martyr; after Ode VI the kontakion and ikos of
        # the forefeast.
        'kontakia_ode3': [
            t(236, 239, 'Kontakion of the holy martyr (after Ode III)', sl=234, sm=235, label='plain', saint=JU),
        ],
        'sessional_ode3': [
            t(242, 245, 'Ode III sessional', sl=240, sm=241, label='plain', saint=JU),
            t(249, 253, 'Ode III sessional, of the forefeast', sl=247, sm=248, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(336, 339, 'Kontakion of the forefeast (after Ode VI)', sl=334, sm=335, label='plain', saint=FE),
            t(340, 345, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'exapostilarion': t(441, 443, 'Exapostilarion of the forefeast', sl=439, sm=440, label='plain', saint=FE),
        'exapostilarion_closer': t(446, 447, 'Another Exapostilarion', sl=445, type='of_the_feast', saint=FE,
                                   label=['glory', 'both_now', 'of_the_feast']),
        'praises_rubric': r(448, 448, 'Praises rubric'),
        'praises': s.seq(450, [453, 457, 461, 466], 'Praises', sm=449, label='plain', first={'tone': 6}, saint=FE),
        # "in the same melody": Tone VI.
        'praises_glory': t(468, 471, 'Praises Glory', sl=467, saint=FE, tone=6),
        'praises_closer': t(473, 476, 'Praises Both now', sl=472, type='of_the_feast', saint=FE, tone=6),
        'aposticha_rubric': r(477, 477, 'Matins Aposticha rubric'),
        'aposticha': [
            t(479, 480, 'Matins Aposticha 1', sm=478, label='plain', tone=2, saint=FE),
            t(481, 482, 'Matins Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(484, 485, 'Matins Aposticha 2', sm=478, label='plain', saint=FE),
            t(486, 487, 'Matins Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(488, 489, 'Matins Aposticha 3', sm=478, label='plain', saint=FE),
        ],
        # "in the same melody": Tone II.
        'aposticha_closer': t(491, 492, 'Matins Aposticha Glory, Both now', sl=490, type='of_the_feast', saint=FE,
                              tone=2, label=['glory', 'both_now', 'of_the_feast']),
    }

    liturgy = {
        'order': ['troparia', 'kontakia'],
        'troparia': [
            t(495, 499, 'Troparion of the forefeast at Liturgy', sl=494, label='plain', saint=FE),
            t(501, 506, 'Troparion of the holy martyr at Liturgy', sl=500, label='plain', saint=JU),
        ],
        'kontakia': [
            t(508, 511, 'Kontakion of the holy martyr at Liturgy', sl=507, label='plain', saint=JU),
            t(513, 515, 'Kontakion of the forefeast at Liturgy', sl=512, label='plain', saint=FE),
        ],
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy Martyr Juliana of Nicomedia',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('A SEPARATE SERVICE OF 21 DECEMBER (lettered file; Bill\'s ruling of 15 Nov 2026): the forefeast '
                 'with the Martyr Juliana of Nicomedia; 12-21 is the vigil of St. Peter of Kiev. THE OCA KEEPS ST. '
                 'JULIANA on this day (its 2026 service text is titled for her and has nothing of St. Peter), so '
                 'this service is first (`oca_primary`) and St. Peter\'s is the choice. One entry, items '
                 'tagged with `saint`. Rank word by the ruling of 14 Nov 2026 (a forefeast day with 3 + 3 stichera '
                 'and no doxology is `six_stichera`); Fekula 2G1. AT COMPLINE a Triodion (Odes III, VIII, IX), Tone '
                 'II, with the kontakion of the forefeast in Tone II after Ode III; stored in `compline`; no service '
                 'of the tool uses Compline. Matins: two canons, both by Joseph in Tone IV, the forefeast\'s "with 8 '
                 'Troparia, including the Irmos" and the martyr\'s "with 4"; the kontakion of the martyr after Ode '
                 'III, the kontakion and ikos of the forefeast (Tone II) after Ode VI; stichera on the Praises and an '
                 'aposticha, no Great Doxology. AT LITURGY only the troparia and kontakia are printed: no '
                 'Beatitudes rubric, prokeimenon or readings. The kontakion of the forefeast printed there is the '
                 'Tone III "Today the Virgin cometh to the cave", a different hymn from the Tone II kontakion of '
                 'Compline and Matins; both stored as printed.'),
        'vespers': vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins', 'liturgy']
