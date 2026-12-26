# 12-27.pdf — AFTERFEAST OF THE NATIVITY; COMMEMORATION OF THE HOLY APOSTLE, PROTOMARTYR
# AND ARCHDEACON STEPHEN; COMMEMORATION OF OUR VENERABLE FATHER THEODORE THE BRANDED, THE
# CONFESSOR. ONE printed service for three subjects: one entry, items tagged `saint` (the
# feast, Stephen, Theodore). Three canons at Matins, interleaved in print, stored whole.
# Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, ST, TH = 'feast', 'Stephen', 'Theodore the Branded'

def build():
    s = Src('12-27')
    t, r = s.t, s.r
    s.mark(8, 95, 619)
    s.mark(129, 182, 256, 299, 336, 390, 436, 493)
    fe_labels = [183, 257, 300, 337, 391, 437, 494]
    st_labels = [197, 275, 311, 349, 405, 456, 507]
    th_labels = [215, 283, 324, 361, 421, 474, 524]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the feast', (n, s.raw(n))
    for n in st_labels:
        assert s.raw(n) == 'Canon of the holy apostle', (n, s.raw(n))
    for n in th_labels:
        assert s.raw(n) == 'Canon of the venerable one', (n, s.raw(n))
    s.mark(*fe_labels, *st_labels, *th_labels)
    s.mark(130, 145, 161, 162)

    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')

    # Each site of each troparion and kontakion is stored where it is printed; the sites of a
    # hymn differ here and there by an asterisk, so none is collapsed into another.
    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia'],
        # "6 Stichera; 3 of the holy apostle, in Tone IV:" then "And 3 Stichera of the
        # venerable one, in the same melody": Tone IV.
        'lic_rubric': r(9, 9, 'LIC rubric'),
        'lic': s.seq(11, [15, 20, 24], 'LIC', sm=10, label='plain', first={'tone': 4}, saint=ST)
               + s.seq(26, [30, 34, 39], 'LIC (venerable one)', sl=25, label='plain', first={'tone': 4}, saint=TH),
        'lic_glory': t(42, 47, 'LIC Glory', sl=41, saint=ST),
        # "in the same tone": Tone II.
        'lic_closer': t(49, 52, 'LIC Both now', sl=48, type='of_the_feast', saint=FE, tone=2),
        'aposticha_rubric': r(53, 53, 'Aposticha rubric'),
        'aposticha': [
            plain(55, 58, 'Aposticha 1', sm=54, tone=1, saint=FE),
            verse(59, 59, 'Aposticha verse 1'),
            plain(60, 62, 'Aposticha 2', sm=54, saint=FE),
            verse(63, 63, 'Aposticha verse 2'),
            plain(64, 67, 'Aposticha 3', sm=54, saint=FE),
        ],
        'aposticha_glory': t(69, 73, 'Aposticha Glory', sl=68, saint=ST),
        'aposticha_closer': t(75, 77, 'Aposticha Both now', sl=74, type='of_the_feast', saint=FE),
        'troparia': [
            t(80, 83, 'Troparion of the holy apostle', sl=79, label='plain', saint=ST),
            t(85, 88, 'Troparion of the venerable one', sl=84, label='glory', saint=TH),
            t(90, 93, 'Troparion of the feast', sl=89, label=['both_now', 'of_the_feast'], saint=FE),
        ],
    }

    canon_fe = {'title': s.raw(130), 'tone': 1,
                'odes': {
                    1: s.ode(1, (131, 133), [137, 141, 144]),
                    3: s.ode(3, (184, 187), [190, 193, 196]),
                    4: s.ode(4, (258, 262), [266, 270, 274]),
                    5: s.ode(5, (301, 304), [307, 310]),
                    6: s.ode(6, (338, 341), [345, 348]),
                    7: s.ode(7, (392, 397), [400, 403]),
                    8: s.ode(8, (438, 442), [447, 451, 455]),
                    9: s.ode(9, (495, 497), [500, 503, 506]),
                }}
    # p4: the title of the apostle's canon ends "in Tone V" with no colon.
    assert s.raw(145) == 'Canon of the holy apostle, the composition of John of Damascus, in Tone V', s.raw(145)
    canon_st = {'title': s.raw(145), 'composer': 'John of Damascus', 'tone': 5,
                'odes': {
                    1: s.ode(1, (146, 148), [151, 154, 157, 160]),
                    3: s.ode(3, (198, 201), [204, 207, 210, 214]),
                    4: s.ode(4, (276, 278), [280, 282]),
                    5: s.ode(5, (312, 316), [318, 320, 323]),
                    6: s.ode(6, (350, 352), [354, 356, 358, 360]),
                    7: s.ode(7, (406, 407), [410, 413, 415, 417, 420]),
                    8: s.ode(8, (457, 458), [461, 464, 467, 470, 473]),
                    9: s.ode(9, (508, 510), [513, 516, 519, 523]),
                }}
    canon_th = {'title': s.raw(161, 162), 'composer': 'Theophanes', 'tone': 4,
                'acrostic': 'I weave thy praises, O my brother',
                'odes': {
                    1: s.ode(1, (163, 165), [168, 171, 175, 178, 181]),
                    3: s.ode(3, (216, 217), [219, 221, 223, 225]),
                    4: s.ode(4, (284, 286), [290, 293, 295, 298]),
                    5: s.ode(5, (325, 326), [329, 331, 333, 335]),
                    6: s.ode(6, (362, 364), [368, 371, 374, 377]),
                    7: s.ode(7, (422, 424), [426, 429, 432, 435]),
                    8: s.ode(8, (475, 477), [480, 485, 488, 492]),
                    9: s.ode(9, (525, 527), [530, 533, 536, 539]),
                }}
    assert 'I weave thy praises, O my' in s.raw(161, 162)

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer'],
        'god_is_lord_rubric': r(96, 96, 'God is the Lord rubric'),
        'troparia': [
            t(97, 100, 'Troparion of the feast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(96).rstrip(':')),
            t(102, 105, 'Troparion of the apostle at God is the Lord', sl=101, label='plain', saint=ST),
            t(107, 110, 'Troparion of the venerable one at God is the Lord', sl=106, label='glory', saint=TH),
        ],
        'troparia_closing_rubric': r(111, 111, 'Both now, the Troparion of the feast (Once)'),
        # "the foregoing (is) repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(114, 116, 'Sessional 1', sl=112, sm=113, label='plain', saint=FE),
            t(117, 117, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(120, 125, 'Sessional 2', sl=118, sm=119, label='plain', saint=FE),
            t(126, 126, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(127, 128, 'Canon rubric'),
        'canons': [canon_fe, canon_st, canon_th],
        'kontakia_ode3': [
            t(227, 230, 'Kontakion of the feast (after Ode III)', sl=226, label='plain', saint=FE),
            t(231, 236, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(239, 242, 'Ode III sessional, of the apostle', sl=237, sm=238, label='plain', saint=ST),
            t(245, 248, 'Ode III sessional, of the venerable one', sl=243, sm=244, label='glory', saint=TH),
            t(251, 255, 'Ode III sessional, Theotokion', sl=250, label='both_now', saint=FE),
        ],
        'kontakia_ode6': [
            t(380, 383, 'Kontakion of the holy apostle (after Ode VI)', sl=378, sm=379, label='plain', saint=ST),
            t(384, 389, 'Ikos of the holy apostle', pre='Ikos: ', label='plain', saint=ST),
        ],
        'exapostilarion': t(542, 545, 'Exapostilarion of the holy apostle', sl=540, sm=541, label='plain', saint=ST),
        'exapostilarion_closer': t(547, 550, 'Exapostilarion of the Feast', sl=546, type='of_the_feast', saint=FE,
                                   label=['glory', 'both_now', 'of_the_feast']),
        # "6 Stichera of the holy apostle, in the appointed Tone": Tones I, II and IV.
        'praises_rubric': r(551, 551, 'Praises rubric'),
        'praises': [
            t(552, 555, 'Praises 1', pre='In Tone I, the composition of Cyprian: ', tone=1, composer='Cyprian',
              label='plain', saint=ST),
            t(557, 561, 'Praises 2', pre='In Tone II, the composition of Anatolius: ', tone=2, composer='Anatolius',
              label='plain', saint=ST),
            plain(562, 564, 'Praises 3', saint=ST),
            plain(565, 567, 'Praises 4', saint=ST),
            t(568, 569, 'Praises 5', pre='In Tone IV, the composition of John the Monk: ', tone=4,
              composer='John the Monk', label='plain', saint=ST),
            plain(570, 575, 'Praises 6', saint=ST),
        ],
        'praises_glory': t(577, 583, 'Praises Glory', sl=576, saint=ST),
        'praises_closer': t(585, 591, 'Praises Both now', sl=584, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(593, 593, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(595, 598, 'Matins Aposticha 1', sm=594, tone=6, saint=FE),
            verse(599, 599, 'Matins Aposticha verse 1'),
            plain(600, 603, 'Matins Aposticha 2', sm=594, saint=FE),
            verse(604, 604, 'Matins Aposticha verse 2'),
            plain(605, 608, 'Matins Aposticha 3', sm=594, saint=FE),
        ],
        'aposticha_glory': t(610, 612, 'Matins Aposticha Glory', sl=609, saint=ST),
        'aposticha_closer': t(614, 617, 'Matins Aposticha Both now', sl=613, type='of_the_feast', saint=FE),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimena', 'epistles',
                  'alleluias', 'gospels', 'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion',
                  'communion_verses'],
        # "8 Troparia: 4 from ODE I of the canon of the feast, and 4 from ODE III of the canon
        # of the holy apostle". The three of the feast are in ANOTHER WORDING than at Matins.
        'beatitudes_rubric': r(620, 621, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 622, 624), ('t', 625, 628), ('t', 629, 631), ('t', 632, 634), ('t', 635, 637),
                             ('t', 638, 640), ('theot', 641, 643)], 'Beatitude'),
        'troparia': [
            t(645, 648, 'Troparion of the feast at Liturgy', sl=644, label='plain', saint=FE),
            t(650, 653, 'Troparion of the holy apostle at Liturgy', sl=649, label='plain', saint=ST),
            t(656, 659, 'Troparion of the venerable one at Liturgy', sl=655, label='plain', saint=TH),
        ],
        'kontakia': [
            t(661, 663, 'Kontakion of the holy apostle at Liturgy', sl=660, label='plain', saint=ST),
            t(665, 668, 'Kontakion of the feast at Liturgy', sl=664, label='plain', saint=FE),
        ],
        'prokeimena': [
            t(669, 670, 'Prokeimenon of the feast', pre='The Prokeimenon, in the VIII Tone: ', tone=8, saint=FE),
            t(671, 672, 'Prokeimenon of the apostle', pre='Prokeimenon, in Tone VIII: ', tone=8, saint=ST),
            t(673, 674, 'Prokeimenon verse', pre='Verse: ', label='refrain', saint=ST),
        ],
        'epistles': [s.reading(675, 713, 'Epistle', 'THE ACTS OF THE APOSTLES', '(6:8-7:60)',
                               {'book': 'Acts', 'chapter': 6, 'verses': '6:8-7:60'})],
        'alleluias': [
            t(714, 715, 'Alleluia of the feast', pre='Alleluia, in Tone I: ', saint=FE),
            t(716, 717, 'Alleluia of the apostle', pre='Alleluia, in Tone I: ', saint=ST),
            t(718, 718, 'Alleluia verse', pre='Verse: ', label='refrain', saint=ST),
        ],
        # Printed "(21 :33-42)", with a space before the colon.
        'gospels': [s.reading(719, 736, 'Gospel', 'THE GOSPEL ACCORDING TO ST. MATTHEW', '(21 :33-42)',
                              {'book': 'Matthew', 'chapter': 21, 'verses': '33-42'})],
        'megalynarion_rubric': r(737, 737, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(738, 739, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        'megalynarion': t(740, 743, 'Irmos of Ode IX of the feast, at Liturgy', pre='Katavasia I: '),
        'communion_verses': [
            t(744, 745, 'Communion Verse of the Feast', pre='Communion Verse of the Feast: ', label='of_the_feast', saint=FE),
            t(746, 747, 'Verse of the holy apostle', pre='Verse of the holy apostle: ', label='plain', saint=ST),
        ],
    }
    assert same(liturgy['megalynarion'], canon_fe['odes'][9]['irmos']), 'Liturgy irmos differs from Ode IX'
    # The kontakion of the apostle at Liturgy (p25) is printed without phrase marks and in a
    # slightly different wording ("He that reigneth over the flesh") than after Ode VI.
    assert 'He that reigneth over the flesh' in liturgy['kontakia'][0]['text'] and 'He Who reigneth over all flesh' in matins['kontakia_ode6'][0]['text']

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy Apostle, Protomartyr and Archdeacon Stephen',
        'title': s.node(s.raw(3, 7), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE THIRD DAY OF THE NATIVITY. One printed service for the afterfeast, the Protomartyr Stephen and '
                 'St. Theodore the Branded: one entry, items tagged with `saint`. Rank by the 1.1 waterfall: no '
                 'Little Vespers, no Polyeleos, no Great Doxology (stichera on the Praises AND an aposticha at '
                 'Matins), 3 + 3 stichera at Lord I have cried: `six_stichera`; in the afterfeast, Fekula 2G1. ODS '
                 'vol. III has no fixed entry for 27 December (its 26 to 30 December Sunday entry is the movable '
                 'Sunday after the Nativity). Lord I have cried: 3 of the apostle and 3 of the venerable one; none '
                 'of the feast until the Both now. Three troparia (apostle; Glory, the venerable one; Both now, the '
                 'feast). Matins: the first canon of the feast "with 6 Troparia, including the Irmos; and two '
                 'canons, of the saints, with 4 Troparia each" (the apostle\'s by John of Damascus, Tone V; the '
                 'venerable one\'s by Theophanes, Tone IV); Ode IV of the apostle\'s canon prints two troparia and '
                 'no Theotokion; the kontakion and ikos of the feast after Ode III, of the apostle after Ode VI; six '
                 'stichera of the apostle on the Praises in three tones. At Liturgy: two prokeimena, the Acts '
                 'reading (6:8-7:60, printed without a pericope number), two Alleluias, and two communion verses; '
                 'in place of "Meet it is" the refrain and the irmos of Canon I (Q-0024). The three Beatitude '
                 'troparia of the feast are in another wording than the same troparia at Matins, and the kontakion of '
                 'the apostle at Liturgy is unpointed and worded a little differently than after Ode VI; all as '
                 'printed, each at its own place.'),
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
