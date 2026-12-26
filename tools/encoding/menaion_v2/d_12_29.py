# 12-29.pdf — AFTERFEAST OF THE NATIVITY; COMMEMORATION OF THE FOURTEEN THOUSAND INFANTS
# SLAIN FOR CHRIST'S SAKE IN BETHLEHEM; AND OF OUR VENERABLE FATHER MARCELLUS, ABBOT OF THE
# MONASTERY OF THE SLEEPLESS ONES. ONE printed service for three subjects: one entry, items
# tagged `saint`. Three canons at Matins, interleaved in print, stored whole.
# Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, IN, MC = 'feast', 'Holy Innocents', 'Marcellus'

def build():
    s = Src('12-29')
    t, r = s.t, s.r
    s.mark(8, 92, 564)
    s.mark(125, 166, 236, 280, 317, 368, 406, 454)
    fe_labels = [167, 237, 281, 318, 369, 407, 455]
    in_labels = [182, 256, 293, 331, 382, 425, 468]
    mc_labels = [195, 269, 305, 344, 392, 440, 481]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the feast', (n, s.raw(n))
    for n in in_labels:
        assert s.raw(n) == 'Canon of the holy innocents', (n, s.raw(n))
    for n in mc_labels:
        assert s.raw(n) == 'Canon of the venerable one', (n, s.raw(n))
    s.mark(*fe_labels, *in_labels, *mc_labels)
    s.mark(126, 141, 154)

    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')

    # Each site of each troparion and kontakion is stored where it is printed.
    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia'],
        # "6 Stichera: 3 of the holy infants, in Tone IV:" then "And 3 Stichera of the
        # venerable one, in the same melody": Tone IV.
        'lic_rubric': r(9, 9, 'LIC rubric'),
        'lic': s.seq(11, [14, 18, 23], 'LIC', sm=10, label='plain', first={'tone': 4}, saint=IN)
               + s.seq(25, [29, 34, 38], 'LIC (venerable one)', sl=24, label='plain', first={'tone': 4}, saint=MC),
        'lic_glory': t(41, 45, 'LIC Glory, of the innocents', sl=40, saint=IN),
        # "in the same Tone": Tone VIII.
        'lic_closer': t(47, 49, 'LIC Both now', sl=46, type='of_the_feast', saint=FE, tone=8),
        'aposticha_rubric': r(50, 50, 'Aposticha rubric'),
        'aposticha': [
            plain(52, 54, 'Aposticha 1', sm=51, tone=6, saint=FE),
            verse(55, 56, 'Aposticha verse 1'),
            plain(57, 59, 'Aposticha 2', sm=51, saint=FE),
            verse(60, 60, 'Aposticha verse 2'),
            plain(61, 62, 'Aposticha 3', sm=51, saint=FE),
        ],
        'aposticha_glory': t(64, 71, 'Aposticha Glory, of the innocents', sl=63, saint=IN),
        'aposticha_closer': t(73, 76, 'Aposticha Both now', sl=72, type='of_the_feast', saint=FE),
        'troparia': [
            t(79, 80, 'Troparion of the holy innocents', sl=78, label='plain', saint=IN),
            t(82, 85, 'Troparion of the venerable one', sl=81, label='glory', saint=MC),
            t(87, 90, 'Troparion of the feast', sl=86, label=['both_now', 'of_the_feast'], saint=FE),
        ],
    }

    canon_fe = {'title': s.raw(126), 'composer': 'Cosmas of Maiuma', 'tone': 1,
                'odes': {
                    1: s.ode(1, (127, 129), [133, 137, 140]),
                    3: s.ode(3, (168, 171), [175, 178, 181]),
                    4: s.ode(4, (238, 242), [246, 250, 255]),
                    5: s.ode(5, (282, 285), [288, 292]),
                    6: s.ode(6, (319, 322), [326, 330]),
                    7: s.ode(7, (370, 375), [378, 381]),
                    8: s.ode(8, (408, 412), [416, 420, 424]),
                    9: s.ode(9, (456, 458), [461, 464, 467]),
                }}
    canon_in = {'title': s.raw(141), 'tone': 4,
                'odes': {
                    1: s.ode(1, (142, 144), [147, 150, 153]),
                    3: s.ode(3, (183, 185), [187, 190, 194]),
                    4: s.ode(4, (257, 259), [262, 265, 268]),
                    5: s.ode(5, (294, 296), [299, 301, 304]),
                    6: s.ode(6, (332, 334), [337, 340, 343]),
                    7: s.ode(7, (383, 385), [387, 389, 391]),
                    8: s.ode(8, (426, 429), [432, 435, 439]),
                    9: s.ode(9, (469, 471), [474, 477, 480]),
                }}
    canon_mc = {'title': s.raw(154), 'tone': 6,
                'odes': {
                    1: s.ode(1, (155, 157), [160, 162, 165]),
                    3: s.ode(3, (196, 198), [201, 203, 205]),
                    4: s.ode(4, (270, 271), [273, 276, 279]),
                    5: s.ode(5, (306, 308), [310, 313, 316]),
                    6: s.ode(6, (345, 347), [350, 353, 356]),
                    7: s.ode(7, (393, 395), [398, 401, 404]),
                    8: s.ode(8, (441, 443), [447, 450, 453]),
                    9: s.ode(9, (482, 485), [490, 494, 497]),
                }}

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer'],
        'god_is_lord_rubric': r(93, 93, 'God is the Lord rubric'),
        'troparia': [
            # Printed "(Once)".
            t(94, 97, 'Troparion of the feast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(93).rstrip(':')),
            t(99, 100, 'Troparion of the holy innocents at God is the Lord', sl=98, label='plain', saint=IN),
            t(102, 105, 'Troparion of the venerable one at God is the Lord', sl=101, label='glory', saint=MC),
        ],
        'troparia_closing_rubric': r(106, 106, 'Both now, that of the feast (Once)'),
        'sessional_1': [
            t(109, 111, 'Sessional 1', sl=107, sm=108, label='plain', saint=FE),
            # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
            t(112, 112, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(115, 118, 'Sessional 2', sl=113, sm=114, label='plain', saint=FE),
            # "in the same tone and melody": Tone VIII.
            t(120, 122, 'Sessional 2, at Glory, Both now', sl=119, label=['glory', 'both_now'], saint=FE, tone=8),
        ],
        'canon_rubric': r(123, 124, 'Canon rubric'),
        'canons': [canon_fe, canon_in, canon_mc],
        'kontakia_ode3': [
            t(207, 210, 'Kontakion of the feast (after Ode III)', sl=206, label='plain', saint=FE),
            t(212, 217, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(220, 221, 'Ode III sessional, of the innocents', sl=218, sm=219, label='plain', saint=IN),
            t(224, 227, 'Ode III sessional, of the venerable one', sl=222, sm=223, label='glory', saint=MC),
            # "in the same tone": Tone IV.
            t(230, 235, 'Ode III sessional, at Both now', sl=228, sm=229, label='both_now', saint=FE, tone=4),
        ],
        'kontakia_ode6': [
            t(359, 360, 'Kontakion of the holy innocents (after Ode VI)', sl=357, sm=358, label='plain', saint=IN),
            t(361, 366, 'Ikos of the holy innocents', pre='Ikos: ', label='plain', saint=IN),
        ],
        'exapostilarion': t(500, 502, 'Exapostilarion of the holy innocents', sl=498, sm=499, label='plain', saint=IN),
        'exapostilarion_closer': t(504, 506, 'Exapostilarion of the feast', sl=503, type='of_the_feast', saint=FE,
                                   label=['glory', 'both_now', 'of_the_feast']),
        # "4 Stichera of the holy innocents, by Cyprian, in Tone I": three printed, the first
        # Twice, the second and third each in a tone of its own.
        'praises_rubric': r(507, 507, 'Praises rubric'),
        'praises': [
            t(508, 511, 'Praises 1', tone=1, composer='Cyprian', saint=IN),
            t(512, 515, 'Praises 2', pre='In Tone II: ', tone=2, label='plain', saint=IN),
            t(516, 520, 'Praises 3', pre='In Tone III: ', tone=3, label='plain', saint=IN),
        ],
        'praises_glory': t(522, 526, 'Praises Glory, of the venerable one', sl=521, saint=MC),
        'praises_closer': t(529, 534, 'Praises Both now', sl=528, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(535, 535, 'Matins Aposticha rubric'),
        'aposticha': [
            plain(537, 540, 'Matins Aposticha 1', sm=536, tone=6, saint=FE),
            verse(541, 542, 'Matins Aposticha verse 1'),
            plain(543, 546, 'Matins Aposticha 2', sm=536, saint=FE),
            verse(547, 547, 'Matins Aposticha verse 2'),
            plain(548, 552, 'Matins Aposticha 3', sm=536, saint=FE),
        ],
        # "in the same melody": Tone VI, both.
        'aposticha_glory': t(554, 557, 'Matins Aposticha Glory', sl=553, saint=FE, tone=6),
        'aposticha_closer': t(559, 562, 'Matins Aposticha Both now', sl=558, type='of_the_feast', saint=FE, tone=6),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimena', 'epistles',
                  'alleluias', 'gospels', 'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion',
                  'communion_verses'],
        'beatitudes_rubric': r(565, 566, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 567, 569), ('t', 570, 572), ('t', 573, 575), ('t', 576, 578), ('t', 579, 581),
                             ('theot', 582, 584)], 'Beatitude'),
        'troparia': [
            t(586, 589, 'Troparion of the feast at Liturgy', sl=585, label='plain', saint=FE),
            t(591, 592, 'Troparion of the holy innocents at Liturgy', sl=590, label='plain', saint=IN),
            t(594, 597, 'Troparion of the venerable one at Liturgy', sl=593, label='plain', saint=MC),
        ],
        'kontakia': [
            t(599, 600, 'Kontakion of the holy innocents at Liturgy', sl=598, label='plain', saint=IN),
            t(603, 606, 'Kontakion of the feast at Liturgy', sl=602, label='plain', saint=FE),
        ],
        'prokeimena': [
            t(607, 608, 'Prokeimenon of the feast', pre='The Prokeimenon, in the VIII Tone: ', tone=8, saint=FE),
            t(609, 610, 'Prokeimenon of the innocents', pre='Prokeimenon, in Tone VI: ', tone=6, saint=IN),
            t(611, 612, 'Prokeimenon verse', pre='Verse: ', label='refrain', saint=IN),
        ],
        'epistles': [s.reading(613, 625, 'Epistle', 'EPISTLE TO THE CORINTHIANS,', '§ 180 (II COR. 5: 15-21)',
                               {'book': '2 Corinthians', 'chapter': 5, 'verses': '15-21', 'pericope_number': 180})],
        'alleluias': [
            t(626, 627, 'Alleluia of the feast', pre='Alleluia, in Tone I: ', saint=FE),
            t(628, 629, 'Alleluia of the innocents', pre='Alleluia, in Tone V: ', saint=IN),
        ],
        'gospels': [s.reading(630, 652, 'Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§ 4 (2: 13-23)',
                              {'book': 'Matthew', 'chapter': 2, 'verses': '13-23', 'pericope_number': 4})],
        'megalynarion_rubric': r(653, 653, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(654, 655, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        'megalynarion': t(656, 659, 'Irmos of Ode IX of the feast, at Liturgy', pre='Katavasia I: '),
        'communion_verses': [
            t(660, 660, 'Communion Hymn of the feast', pre='Communion Hymn: ', label='of_the_feast', saint=FE),
            t(661, 662, 'Another, for the martyrs', pre='Another for the martyrs: ', label='plain', saint=IN),
        ],
    }
    assert same(liturgy['megalynarion'], canon_fe['odes'][9]['irmos']), 'Liturgy irmos differs from Ode IX'

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'nativity_christ',
        'name': 'the fourteen thousand holy Infants slain for Christ\'s sake in Bethlehem',
        'title': s.node(s.raw(3, 7), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE FIFTH DAY OF THE NATIVITY: the afterfeast with the Holy Innocents and St. Marcellus. One printed '
                 'service: one entry, items tagged with `saint`. Rank by the 1.1 waterfall: no Little Vespers, no '
                 'Polyeleos, no Great Doxology (stichera on the Praises AND an aposticha at Matins), 3 + 3 stichera: '
                 '`six_stichera`; in the afterfeast, Fekula 2G1. ODS vol. III has no fixed entry for 29 December. '
                 'Lord I have cried: 3 of the infants and 3 of the venerable one; Glory of the innocents (Andrew of '
                 'Crete), Both now of the feast. Three troparia. Matins: the first canon of the feast "with 6 '
                 'Troparia; and two canons of the saints, with a total of 8"; the kontakion and ikos of the feast '
                 'after Ode III, of the innocents after Ode VI; on the Praises "4 Stichera of the holy innocents" '
                 '(three printed, the first Twice, in Tones I, II and III), Glory of the venerable one. At Liturgy: '
                 'two prokeimena, two Alleluias (neither with a verse), the Gospel of the flight into Egypt, two '
                 'communion verses; in place of "Meet it is" the refrain and the irmos of Canon I (Q-0024).'),
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
