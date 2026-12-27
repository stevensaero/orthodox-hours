# 01-02A.pdf — FOREFEAST OF THEOPHANY. COMMEMORATION OF THE HOLY AND RIGHTEOUS JULIANA OF
# LAZAREVO.
#
# A separate service from 01-02 (St. Seraphim of Sarov, the OCA's commemoration, which is
# first). Rank by encoding_rule_v2.md 1.1: no Little Vespers is printed; the page appoints the
# POLYELEOS with a magnification and a Gospel, so Polyeleos (2G2, in a forefeast). ODS vol.
# III has no entry for 2 January. Boundaries read off the extracted page, 26 Dec 2026.
from daily_lib import Src, same

FF, JL = 'forefeast', 'Juliana of Lazarevo'

def build():
    s = Src('01-02A')
    t, r = s.t, s.r
    s.mark(5, 166, 602)
    s.mark(250, 290, 344, 378, 407, 446, 485, 520)
    labels = {'Canon of the forefeast': [291, 345, 379, 408, 447, 486, 521],
              'Canon of the righteous one': [302, 360, 390, 418, 463, 504, 542]}
    for text, ns in labels.items():
        for n in ns:
            assert s.raw(n) == text, (n, s.raw(n))
        s.mark(*ns)
    s.mark(251, 252, 270)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'readings',
                  'litiya', 'litiya_glory', 'litiya_closer', 'aposticha_rubric', 'aposticha', 'aposticha_glory',
                  'aposticha_closer', 'troparion_rubric', 'troparia'],
        'rubric': r(6, 6, 'After the Introductory Psalm, Blessed is the man, the first antiphon'),
        # "8 Stichera: 3 Stichera of the forefeast, in Tone IV" and "5 Stichera of the righteous
        # one, in Tone VIII": three are printed, the first two "(Twice)".
        'lic_rubric': r(7, 7, 'LIC rubric'),
        'lic': s.seq(9, [12, 16, 20], 'LIC (forefeast)', sm=8, label='plain', first={'tone': 4}, saint=FF)
               + s.seq(23, [27, 32, 37], 'LIC (righteous one)', sl=21, sm=22, label='plain', first={'tone': 8}, saint=JL),
        'lic_glory': t(40, 46, 'LIC Glory', sl=39, saint=JL),
        'lic_closer': t(48, 51, 'LIC Both now, of the forefeast', sl=47, type='of_the_feast', saint=FF),
        'entrance_rubric': r(52, 52, 'Entrance. Prokeimenon of the day. Three Lessons'),
        # The headings print no reference. The same three lessons as 01-02.pdf, which prints them
        # with their references (3:1-9; 5:15-6:3; 4:7-15); identified by that correspondence.
        'readings': [
            s.reading_id(53, 65, 'Lesson 1', {'book': 'Wisdom of Solomon', 'chapter': 3, 'verses': '3:1-9'},
                         'Heading "A READING FROM THE WISDOM OF SOLOMON" with no reference; the lesson 01-02.pdf prints as (3:1-9).'),
            s.reading_id(66, 83, 'Lesson 2', {'book': 'Wisdom of Solomon', 'chapter': 5, 'verses': '5:15-6:3'},
                         'Heading with no reference; the lesson 01-02.pdf prints as (5:15-6:3).'),
            s.reading_id(84, 96, 'Lesson 3', {'book': 'Wisdom of Solomon', 'chapter': 4, 'verses': '4:7-15'},
                         'Heading with no reference; the lesson 01-02.pdf prints as (4:7-15).'),
        ],
        'litiya': [t(99, 102, 'Litiya sticheron', sl=97, sm=98, label='plain', saint=JL)],
        'litiya_glory': t(104, 108, 'Litiya Glory', sl=103, saint=JL),
        'litiya_closer': t(110, 113, 'Litiya Theotokion', sl=109, type='theotokion'),
        # "these Stichera, in Tone VIII".
        'aposticha_rubric': r(115, 115, 'Aposticha rubric'),
        'aposticha': [
            plain(117, 120, 'Aposticha 1', sm=116, tone=8, saint=JL),
            verse(121, 121, 'Aposticha verse 1'),
            plain(122, 124, 'Aposticha 2', sm=116, saint=JL),
            verse(125, 125, 'Aposticha verse 2'),
            plain(126, 129, 'Aposticha 3', sm=116, saint=JL),
        ],
        'aposticha_glory': t(131, 138, 'Aposticha Glory', sl=130, saint=JL),
        'aposticha_closer': t(140, 151, 'Aposticha Both now, of the forefeast', sl=139, type='of_the_feast', saint=FF),
        'troparion_rubric': r(153, 153, 'After Now lettest Thou Thy servant depart'),
        'troparia': [
            t(155, 158, 'Troparion of the righteous one at Vespers', sl=154, label='plain', saint=JL),
            t(160, 164, 'Troparion of the forefeast at Vespers', sl=159, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
    }

    mr, mt = s.split_inline(201, 203, 'Polyeleos, and this magnification', 'Magnification of the righteous one')

    def rt(n, irmos, ends, kat, kpre='Katavasia: '):
        d = s.ode(n, irmos, ends)
        d['katavasia'] = t(kat[0], kat[1], 'Ode %d Katavasia' % n, pre=kpre)
        return d

    matins = {
        'order': ['troparia', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel', 'psalm50_sticheron',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer', 'praises_rubric', 'praises', 'praises_glory',
                  'praises_closer', 'great_doxology_rubric'],
        # The forefeast's first, "(Twice)"; Glory, of the righteous one; "Both now ..., that of
        # the forefeast (Once)".
        'troparia': [
            t(168, 172, 'Troparion of the forefeast at God is the Lord', sl=167, label='of_the_feast', saint=FF),
            t(174, 177, 'Troparion of the righteous one at God is the Lord', sl=173, label='glory', saint=JL),
            rub(178, 178, 'Both now, that of the forefeast (Once)'),
        ],
        'sessional_1': [
            t(180, 183, 'Sessional 1', sl=179, label='plain', saint=JL),
            t(186, 189, 'Sessional 1, of the forefeast', sl=184, sm=185, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'sessional_2': [
            t(191, 194, 'Sessional 2', sl=190, label='plain', saint=JL),
            t(197, 200, 'Sessional 2, of the forefeast', sl=195, sm=196, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(205, 205, 'Selected Psalm verses'),
        'megalynarion_verse': [
            t(206, 207, 'Selected Psalm verse A', pre='A: ', label='refrain'),
            t(208, 208, 'Selected Psalm verse B', pre='B: ', label='refrain'),
        ],
        'megalynarion_closing_rubric': r(209, 209, 'after the selected verses'),
        'sessional_polyeleos': [
            t(212, 215, 'Polyeleos sessional', sl=210, sm=211, label='plain', saint=JL),
            t(218, 221, 'Polyeleos sessional, of the forefeast', sl=216, sm=217, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'anabathmoi_rubric': r(222, 222, 'Song of Ascents rubric'),
        'prokeimenon': t(223, 223, 'Prokeimenon', pre='Prokeimenon, in Tone IV: ', tone=4, saint=JL),
        'prokeimenon_verse': verse(224, 224, 'Prokeimenon verse'),
        'gospel_rubric': r(225, 225, 'Let every breath'),
        'gospel': s.reading(226, 240, 'Matins Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§ 104 (MT. 25: 1-13)',
                            {'book': 'Matthew', 'chapter': 25, 'verses': '1-13', 'pericope_number': 104}),
        'psalm50_sticheron': t(243, 247, 'After Psalm 50 sticheron', sl=242, saint=JL),
        'canon_rubric': r(248, 249, 'Canon rubric'),
        'canons': [
            {'title': s.raw(251, 252), 'composer': 'Joseph', 'tone': 2, 'acrostic': 'the (Greek) alphabet',
             'odes': {
                 1: s.ode(1, (253, 255), [258, 262, 266, 269]),
                 3: s.ode(3, (292, 293), [296, 299, 301]),
                 4: s.ode(4, (346, 348), [350, 352, 355, 359]),
                 5: s.ode(5, (380, 381), [384, 387, 389]),
                 6: s.ode(6, (409, 410), [413, 415, 417]),
                 7: s.ode(7, (448, 451), [455, 458, 462]),
                 8: s.ode(8, (487, 489), [492, 496, 499, 503]),
                 9: s.ode(9, (522, 525), [528, 531, 534, 537, 541]),
             }},
            {'title': s.raw(270), 'tone': 8,
             'odes': {
                 1: rt(1, (271, 274), [277, 281, 284, 286], (287, 289), kpre='Katavasia, in Tone II: '),
                 3: rt(3, (303, 305), [308, 311, 313, 315], (317, 319)),
                 4: rt(4, (361, 362), [364, 367, 370, 372], (373, 377)),
                 5: rt(5, (391, 392), [395, 397, 399, 401], (402, 406)),
                 6: rt(6, (419, 420), [422, 424, 426, 428], (430, 433)),
                 7: rt(7, (464, 466), [470, 473, 476, 479], (480, 484)),
                 8: rt(8, (505, 506), [509, 511, 513, 515], (516, 519)),
                 9: rt(9, (543, 545), [549, 553, 556, 560], (561, 565)),
             }},
        ],
        'kontakia_ode3': [
            t(322, 323, 'Kontakion of the forefeast (after Ode III)', sl=320, sm=321, label='plain', saint=FF),
            t(324, 331, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FF),
        ],
        # Printed "(Twice)".
        'sessional_ode3': [
            t(333, 336, 'Ode III sessional of the righteous one', sl=332, label='plain', saint=JL),
            t(339, 343, 'Ode III sessional of the forefeast', sl=337, sm=338, label=['glory', 'both_now', 'of_the_feast'], saint=FF),
        ],
        'kontakia_ode6': [
            t(435, 437, 'Kontakion of the righteous one (after Ode VI)', sl=434, label='plain', saint=JL),
            t(438, 445, 'Ikos of the righteous one', pre='Ikos: ', label='plain', saint=JL),
        ],
        'exapostilarion': t(567, 568, 'Exapostilarion of the righteous one', sl=566, saint=JL),
        'exapostilarion_closer': t(571, 574, 'Exapostilarion of the forefeast', sl=569, sm=570, type='of_the_feast', saint=FF),
        # "4 Stichera of the righteous one, in Tone VIII": three are printed.
        'praises_rubric': r(575, 575, 'Praises rubric'),
        'praises': [
            plain(576, 579, 'Praises 1', tone=8, saint=JL),
            plain(580, 582, 'Praises 2', saint=JL),
            plain(584, 586, 'Praises 3', saint=JL),
        ],
        'praises_glory': t(588, 592, 'Praises Glory', sl=587, saint=JL),
        # The label runs over two lines: "Both now ..., Doxasticon of the forefeast, / the
        # composition of Anatolius, in Tone VIII:".
        'praises_closer': t(595, 599, 'Praises Both now, of the forefeast', sourceLabel=s.raw(593, 594),
                            type='of_the_feast', saint=FF, composer='Anatolius', tone=8),
        'great_doxology_rubric': r(600, 600, 'Great Doxology. Troparia. Litanies. Dismissal. First Hour'),
    }
    s.mark(593, 594)

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia', 'prokeimenon', 'prokeimenon_verse',
                  'epistle', 'alleluia', 'alleluia_verse', 'gospel', 'communion_verses'],
        'beatitudes_rubric': r(603, 604, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 605, 607), ('t', 608, 610), ('t', 611, 612), ('t', 613, 614), ('t', 615, 616),
                             ('t', 617, 618), ('theot', 619, 620)], 'Beatitude'),
        # "Troparion of the forefeast, in the same tone": nothing precedes it; the forefeast's
        # troparion is Tone IV at every other site.
        'troparia': [
            t(622, 626, 'Troparion of the forefeast at Liturgy', sl=621, label='of_the_feast', saint=FF, tone=4),
            t(628, 631, 'Troparion of the righteous one at Liturgy', sl=627, label='plain', saint=JL),
        ],
        'kontakia': [
            t(633, 635, 'Kontakion of the righteous one at Liturgy', sl=632, label='glory', saint=JL),
            t(637, 638, 'Kontakion of the forefeast at Liturgy', sl=636, label=['both_now', 'of_the_feast'], saint=FF),
        ],
        'prokeimenon': t(640, 640, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV: ', tone=4, saint=JL),
        'prokeimenon_verse': verse(641, 641, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(642, 650, 'Epistle', 'EPISTLE TO THE GALATIANS,', '§208 (GAL 3:23~29)',
                             {'book': 'Galatians', 'chapter': 3, 'verses': '23-29', 'pericope_number': 208}),
        'alleluia': t(651, 652, 'Alleluia', pre='Alleluia, in Tone I: ', tone=1, saint=JL),
        'alleluia_verse': verse(653, 654, 'Alleluia verse'),
        'gospel': s.reading(655, 668, 'Gospel', 'GOSPEL ACCORDING TO MARK,', '§ 21 (MK. 5: 24-6: 1)',
                            {'book': 'Mark', 'chapter': 5, 'verses': '5:24-6:1', 'pericope_number': 21}),
        'communion_verses': [
            t(669, 670, 'Communion Verse', pre='Communion Verse: ', label='plain', saint=JL),
        ],
    }
    ff3 = matins['canons'][0]['odes'][3]['items']; j6 = matins['canons'][1]['odes'][6]['items']
    for i in range(3):
        assert same(liturgy['beatitudes'][i], ff3[i]), ('Beatitude differs from Ode III of the forefeast', i)
    for i in range(4):
        assert same(liturgy['beatitudes'][3 + i], j6[i]), ('Beatitude differs from Ode VI of the righteous one', i)

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'theophany',
        'name': 'the holy and righteous Juliana of Lazarevo',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'polyeleos',
        'fekula_section': '2G2',
        'oca_primary': False,
        'source_file': s.file,
        'note': ('THE FOREFEAST OF THEOPHANY with the Righteous Juliana of Lazarevo. A separate service from 01-02 '
                 '(St. Seraphim of Sarov), which the OCA keeps and which is first; this is the choice. One entry, items '
                 'tagged `forefeast` or the saint; each printed site of the troparia and kontakia is kept in the list '
                 'of its own service. Rank by the encoding_rule_v2.md 1.1 waterfall: no Little Vespers; the page '
                 'appoints the Polyeleos with a magnification and a Gospel, so Polyeleos (2G2, in a forefeast). ODS vol. '
                 'III has no entry for 2 January. Great Vespers with "Blessed is the man": 3 stichera of the forefeast '
                 'and 5 of the righteous one (three printed, two of them Twice); three lessons whose headings print NO '
                 'reference (the same three 01-02.pdf prints with theirs); one sticheron at the Litiya. The forefeast '
                 'hymns are those of 01-02.pdf in another printing, with small differences of wording. At the Praises '
                 '"4 Stichera of the righteous one": three are printed. At Liturgy the forefeast troparion is headed '
                 '"in the same tone" with nothing before it (Tone IV at its other sites).'),
        'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'great_vespers', 'matins', 'liturgy']
