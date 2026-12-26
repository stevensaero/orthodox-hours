# 12-28.pdf — AFTERFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE TWENTY THOUSAND
# MARTYRS BURNED ALIVE IN NICOMEDIA. ONE printed service: one entry, items tagged `saint`.
# Two canons at Matins (the SECOND canon of the feast, and the martyrs'), interleaved in
# print, stored whole. Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, MA = 'feast', 'Martyrs of Nicomedia'

def build():
    s = Src('12-28')
    t, r = s.t, s.r
    s.mark(6, 85, 415)
    s.mark(115, 146, 194, 222, 248, 287, 322, 351)
    fe_labels = [147, 195, 223, 249, 288, 323, 352]
    ma_labels = [161, 210, 233, 261, 304, 335, 364]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the feast', (n, s.raw(n))
    for n in ma_labels:
        assert s.raw(n) == 'Canon of the holy martyrs', (n, s.raw(n))
    s.mark(*fe_labels, *ma_labels)
    s.mark(116, 129, 130)

    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')

    # Each site of each troparion and kontakion is stored where it is printed.
    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        'lic_rubric': r(7, 7, 'LIC rubric'),
        'lic': s.seq(9, [15, 21, 27], 'LIC', sm=8, label='plain', first={'tone': 5}, saint=FE)
               + s.seq(30, [33, 37, 41], 'LIC (martyrs)', sl=28, sm=29, label='plain', first={'tone': 4}, saint=MA),
        'lic_closer': t(44, 55, 'LIC Glory, Both now', sl=43, type='of_the_feast', saint=FE,
                        label=['glory', 'both_now', 'of_the_feast']),
        'aposticha_rubric': r(56, 56, 'Aposticha rubric'),
        'aposticha': [
            plain(58, 59, 'Aposticha 1', sm=57, tone=2, saint=FE),
            verse(60, 61, 'Aposticha verse 1'),
            plain(62, 63, 'Aposticha 2', sm=57, saint=FE),
            verse(64, 64, 'Aposticha verse 2'),
            plain(65, 66, 'Aposticha 3', sm=57, saint=FE),
        ],
        'aposticha_closer': t(68, 72, 'Aposticha Glory, Both now', sl=67, type='of_the_feast', saint=FE,
                              label=['glory', 'both_now', 'of_the_feast']),
        'troparia': [
            t(74, 77, 'Troparion of the holy martyrs', sl=73, label='plain', saint=MA),
            t(80, 83, 'Troparion of the feast', sl=79, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
    }

    canon_fe = {'title': s.raw(116), 'composer': 'John the Monk', 'tone': 1,
                'odes': {
                    1: s.ode(1, (117, 120), [125, 128]),
                    3: s.ode(3, (148, 151), [155, 159]),
                    4: s.ode(4, (196, 199), [203, 206, 209]),
                    5: s.ode(5, (224, 226), [229, 232]),
                    6: s.ode(6, (250, 253), [256, 260]),
                    7: s.ode(7, (289, 292), [295, 299, 303]),
                    8: s.ode(8, (324, 327), [330, 334]),
                    9: s.ode(9, (353, 356), [360, 363]),
                }}
    canon_ma = {'title': s.raw(129, 130), 'composer': 'Joseph', 'tone': 1,
                'acrostic': 'The multitude of right victorious martyrs saveth me',
                'odes': {
                    1: s.ode(1, (131, 133), [136, 138, 140, 142, 145]),
                    3: s.ode(3, (162, 164), [167, 170, 173, 176]),
                    4: s.ode(4, (211, 212), [215, 217, 219, 221]),
                    5: s.ode(5, (234, 236), [239, 242, 244, 247]),
                    6: s.ode(6, (262, 266), [268, 270, 273]),
                    7: s.ode(7, (305, 308), [311, 314, 317, 321]),
                    8: s.ode(8, (336, 338), [341, 344, 347, 350]),
                    9: s.ode(9, (365, 368), [371, 374, 377, 381]),
                }}
    assert 'The multitude of right victorious' in s.raw(129, 130)

    s.mark(382)
    assert s.raw(382) == 'Exapostilarion of the feast:', s.raw(382)
    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'aposticha_rubric', 'aposticha', 'aposticha_closer'],
        'god_is_lord_rubric': r(86, 86, 'God is the Lord rubric'),
        'troparia': [
            t(87, 90, 'Troparion of the feast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(86).rstrip(':')),
            t(92, 95, 'Troparion of the holy martyrs at God is the Lord', sl=91, label='glory', saint=MA),
        ],
        'troparia_closing_rubric': r(96, 96, 'Both now, that of the feast (Once)'),
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(99, 103, 'Sessional 1', sl=97, sm=98, label='plain', saint=FE),
            t(104, 104, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(107, 111, 'Sessional 2', sl=105, sm=106, label='plain', saint=FE),
            t(112, 112, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(113, 114, 'Canon rubric'),
        'canons': [canon_fe, canon_ma],
        # After Ode III the kontakion of the MARTYRS and the sessional hymns; after Ode VI the
        # kontakion and ikos of the feast.
        'kontakia_ode3': [
            t(179, 182, 'Kontakion of the holy martyrs (after Ode III)', sl=177, sm=178, label='plain', saint=MA),
        ],
        'sessional_ode3': [
            t(185, 188, 'Ode III sessional', sl=183, sm=184, label='plain', saint=MA),
            t(190, 193, 'Ode III sessional, of the feast', sl=189, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(276, 279, 'Kontakion of the feast (after Ode VI)', sl=274, sm=275, label='plain', saint=FE),
            t(281, 286, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        # Printed "(Thrice)".
        'exapostilarion': t(383, 385, 'Exapostilarion', sourceLabel='Exapostilarion of the feast', saint=FE),
        'aposticha_rubric': r(386, 386, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(388, 391, 'Matins Aposticha 1', sm=387, tone=6, saint=FE),
            verse(392, 393, 'Matins Aposticha verse 1'),
            plain(395, 399, 'Matins Aposticha 2', sm=387, saint=FE),
            verse(400, 400, 'Matins Aposticha verse 2'),
            plain(401, 405, 'Matins Aposticha 3', sm=387, saint=FE),
        ],
        'aposticha_closer': t(407, 413, 'Matins Aposticha Glory, Both now', sl=406, type='of_the_feast', saint=FE,
                              label=['glory', 'both_now', 'of_the_feast']),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimena', 'epistles',
                  'alleluias', 'gospels', 'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion',
                  'communion_verses'],
        # "6 Troparia: 3 from ODE IV, and 3 from ODE V of the canon of the feast": five
        # printed, the fourth Twice.
        'beatitudes_rubric': r(416, 417, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 418, 420), ('t', 421, 423), ('t', 424, 426), ('t', 427, 429), ('t', 430, 432)],
                            'Beatitude'),
        'troparia': [
            t(434, 437, 'Troparion of the feast at Liturgy', sl=433, label='plain', saint=FE),
            t(439, 442, 'Troparion of the holy martyrs at Liturgy', sl=438, label='plain', saint=MA),
        ],
        'kontakia': [
            t(444, 447, 'Kontakion of the holy martyrs at Liturgy', sl=443, label='plain', saint=MA),
            t(449, 452, 'Kontakion of the feast at Liturgy', sl=448, label='plain', saint=FE),
        ],
        'prokeimena': [
            t(454, 455, 'Prokeimenon of the feast', pre='The Prokeimenon, in the VIII Tone: ', tone=8, saint=FE),
            t(456, 457, 'Prokeimenon of the saints', pre='Prokeimenon of the saints, in Tone V: ', tone=5, saint=MA),
            t(458, 459, 'Prokeimenon verse', pre='Verse: ', label='refrain', saint=MA),
        ],
        'epistles': [s.reading(460, 469, 'Epistle', 'EPISTLE TO THE ROMANS,', '§ 96, (ROM. 8: 3-9)',
                               {'book': 'Romans', 'chapter': 8, 'verses': '3-9', 'pericope_number': 96})],
        'alleluias': [
            t(470, 471, 'Alleluia of the feast', pre='Alleluia, in Tone I: ', saint=FE),
            t(472, 473, 'Alleluia of the saints', pre='Alleluia, in Tone IV: ', saint=MA),
            t(474, 475, 'Alleluia verse', pre='Verse: ', label='refrain', saint=MA),
        ],
        'gospels': [s.reading(476, 483, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§51, (LK 10:19-21)',
                              {'book': 'Luke', 'chapter': 10, 'verses': '19-21', 'pericope_number': 51})],
        'megalynarion_rubric': r(484, 484, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(485, 486, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        # Printed "Katavasia I": the irmos of Ode IX of the FIRST canon of the feast, though the
        # canon of the feast chanted at Matins on this day is the second.
        'megalynarion': t(488, 491, 'Irmos of Ode IX of Canon I of the feast, at Liturgy', pre='Katavasia I: '),
        'communion_verses': [
            t(492, 492, 'Communion Verse of the feast', pre='Communion Verse: ', label='of_the_feast', saint=FE),
            t(493, 494, 'Communion Verse of the saints', pre='Communion Verse: ', label='plain', saint=MA),
        ],
    }

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'nativity_christ',
        'name': 'the twenty thousand holy Martyrs burned alive in Nicomedia',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE FOURTH DAY OF THE NATIVITY: the afterfeast with the twenty thousand Martyrs of Nicomedia. One '
                 'entry, items tagged with `saint`. Rank word by Bill\'s ruling of 14 Nov 2026 (a day in a feast '
                 'period with 3 + 3 stichera and no doxology is `six_stichera`); Fekula 2G1. ODS vol. III has no '
                 'fixed entry for 28 December. Lord I have cried: 3 of the feast and 3 of the martyrs, one Glory, '
                 'Both now of the feast. Matins: the canon of the feast is the SECOND canon (John the Monk) "with 8 '
                 'Troparia, including the Irmos", and the martyrs\' by Joseph "with 4"; the kontakion of the '
                 'martyrs after Ode III and the kontakion and ikos of the feast after Ode VI; the exapostilarion of '
                 'the feast Thrice; NO stichera on the Praises are printed; an aposticha of the feast. At Liturgy: '
                 'two prokeimena, two Alleluias and two communion verses (the feast\'s and the saints\'); in place '
                 'of "Meet it is" the refrain and "Katavasia I", the irmos of Canon I (Q-0024).'),
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
