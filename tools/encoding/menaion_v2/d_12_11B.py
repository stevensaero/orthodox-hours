# 12-11B.pdf — SUNDAY OF THE HOLY FOREFATHERS, WHICH FALLETH BETWEEN THE 11th AND 17th DAYS OF
# THE MONTH OF DECEMBER.
#
# A MOVABLE SUNDAY (encoding_rule_v2.md 1.7; Q-0019, ruled by Bill 24 Dec 2026): stored under
# the date the book prints it, as a service of 11 December, with `movable`. Hidden on every
# other day and first on its Sunday. NO rank: ODS vol. III states none (ods3-1211x1217-sun,
# pp. 64-66) and its order drives it. Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FO, YO = 'Forefathers', 'Three Holy Youths'

def build():
    s = Src('12-11B')
    t, r = s.t, s.r
    s.mark(5, 73, 482, 291)
    s.mark(98, 133, 169, 205, 243, 327, 361, 411)
    y_labels = [134, 170, 206, 244, 328, 362, 412]
    f_labels = [145, 181, 223, 258, 344, 384, 426]
    for n in y_labels:
        assert s.raw(n) == 'Canon of the three holy youths', (n, s.raw(n))
    for n in f_labels:
        assert s.raw(n) == 'Canon of the holy forefathers', (n, s.raw(n))
    s.mark(*y_labels, *f_labels)
    s.mark(99, 100, 101, 116, 117)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer_rubric', 'litiya_rubric', 'litiya_glory',
                  'litiya_closer', 'aposticha_rubric', 'aposticha_glory', 'aposticha_closer',
                  'troparion_rubric', 'troparia'],
        # "3 Stichera of the Resurrection, 3 by Anatolius; and the following 4 Stichera of the
        # holy forefathers, in Tone VIII": Tone VIII by hand from the rubric.
        'lic_rubric': r(6, 7, 'LIC rubric'),
        'lic': s.seq(8, [13, 19, 25, 31], 'LIC', label='plain', first={'tone': 8}, saint=FO),
        'lic_glory': t(33, 37, 'LIC Glory', sl=32, composer='Anatolius', saint=FO),
        'lic_closer_rubric': r(38, 38, 'Both now, the Dogmatic Theotokion, in the Tone of the Week'),
        # "At the Litiya, the Sticheron of the temple, and Glory ..., in Tone I": Tone I by hand.
        'litiya_rubric': r(40, 40, 'At the Litiya, the Sticheron of the temple, and Glory'),
        'litiya_glory': t(41, 44, 'Litiya Glory', tone=1, saint=FO),
        'litiya_closer': t(46, 51, 'Litiya Both now, Theotokion', sl=45, type='theotokion'),
        'aposticha_rubric': r(52, 52, 'The Aposticha Stichera from the Octoechos'),
        'aposticha_glory': t(54, 59, 'Aposticha Glory', sl=53, composer='Germanus', saint=FO),
        'aposticha_closer': t(61, 65, 'Aposticha Both now, Theotokion', sl=60, type='theotokion'),
        'troparion_rubric': r(66, 66, 'Troparion of the Resurrection'),
        'troparia': [
            t(68, 71, 'Troparion of the holy forefathers at Vespers', sl=67, label=['glory', 'both_now'], saint=FO),
        ],
    }

    f1 = s.ode(1, (118, 120), [123, 125, 128, 131])
    f1['katavasia_rubric'] = r(132, 132, 'Katavasia: Christ is born')
    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'psalter_rubric', 'polyeleos_rubric', 'sessional_polyeleos',
                  'canon_rubric', 'canons', 'sessional_ode3', 'kontakia_ode6', 'synaxarion',
                  'exapostilarion_rubric', 'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer_rubric',
                  'great_doxology_rubric'],
        'god_is_lord_rubric': r(74, 74, 'God is the Lord: the Troparion of the Resurrection, Twice'),
        'troparia': [
            t(76, 79, 'Troparion of the holy forefathers at God is the Lord', sl=75, label=['glory', 'both_now'], saint=FO),
        ],
        'psalter_rubric': r(80, 80, 'After each Kathisma, the Sessional Hymns and Theotokia of the Resurrection'),
        # "After the Polyeleos, the Hypacoi of the Tone, and the following Sessional Hymns of the
        # holy forefathers, in Tone VIII": Tone VIII by hand.
        'polyeleos_rubric': r(81, 82, 'After the Polyeleos, the Hypakoe of the Tone, and the Sessional Hymns'),
        'sessional_polyeleos': [
            t(84, 88, 'Sessional hymn after the Polyeleos', sm=83, label='plain', tone=8, saint=FO),
            t(90, 95, 'Sessional hymn after the Polyeleos, Theotokion', sl=89, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(96, 97, 'Three canons: Resurrection 4, the Three Youths 4, the forefathers 6'),
        'canons': [
            {'title': s.raw(99, 101), 'composer': 'Theophanes', 'tone': 8,
             'acrostic': 'I hymn the three youths and the great Daniel',
             'odes': {
                 1: s.ode(1, (102, 104), [106, 108, 111, 115]),
                 3: s.ode(3, (135, 136), [138, 140, 142, 144]),
                 4: s.ode(4, (171, 172), [174, 176, 178, 180]),
                 5: s.ode(5, (207, 210), [213, 216, 219, 222]),
                 6: s.ode(6, (245, 248), [251, 254, 257]),
                 7: s.ode(7, (329, 331), [334, 337, 340, 343]),
                 8: s.ode(8, (363, 367), [371, 375, 379, 383]),
                 9: s.ode(9, (413, 415), [417, 419, 422, 425]),
             }},
            {'title': s.raw(116, 117), 'composer': 'Joseph', 'tone': 1,
             'acrostic': 'I now offer up fitting praise to the fathers',
             'odes': {
                 1: f1,
                 3: s.ode(3, (146, 149), [153, 156, 159, 162]),
                 4: s.ode(4, (182, 186), [190, 194, 198, 201, 204]),
                 5: s.ode(5, (224, 227), [230, 234, 238, 242]),
                 6: s.ode(6, (259, 262), [265, 269, 274, 278]),
                 7: s.ode(7, (345, 347), [350, 354, 357, 360]),
                 8: s.ode(8, (385, 389), [394, 398, 402, 406, 410]),
                 9: s.ode(9, (427, 429), [433, 436, 439, 442, 446]),
             }},
        ],
        # Headed "Sessional Hymn of the holy youths"; ODS vol. III calls the hymn sung here "the
        # hypakoe of the Forefathers". Stored under the page's heading.
        'sessional_ode3': [
            t(164, 168, 'Ode III sessional of the holy youths', sl=163, label='plain', saint=YO),
        ],
        # Headed "Kontakion of the three holy youths" here and "of the holy forefathers" at Liturgy.
        'kontakia_ode6': [
            t(280, 284, 'Kontakion (after Ode VI)', sl=279, label='plain', saint=FO),
            t(285, 290, 'Ikos', pre='Ikos: ', label='plain', saint=FO),
        ],
        # The Synaxarion is printed: two verses and a reading in modern English.
        'synaxarion': [
            verse(292, 293, 'Synaxarion verse 1'),
            verse(294, 295, 'Synaxarion verse 2'),
            t(296, 326, 'Synaxarion reading', label='plain'),
        ],
        'exapostilarion_rubric': r(447, 447, 'Exapostilarion of the Resurrection; Glory, of the Forefathers'),
        'exapostilarion': t(449, 451, 'Exapostilarion of the Forefathers', sm=448,
                            sourceLabel='Exapostilarion of the Forefathers', saint=FO),
        'exapostilarion_closer': t(453, 456, 'Exapostilarion, Both now, Theotokion', sl=452, type='theotokion'),
        # "4 Stichera to the Resurrection, and the following 4 to the forefathers, in Tone II":
        # three are printed; Tone II by hand.
        'praises_rubric': r(457, 458, 'On the Praises, 4 of the Resurrection and 4 of the forefathers'),
        'praises': [
            plain(460, 461, 'Praises 1', sm=459, tone=2, saint=FO),
            verse(462, 463, 'Praises verse 1'),
            plain(464, 465, 'Praises 2', sm=459, saint=FO),
            verse(467, 467, 'Praises verse 2'),
            plain(468, 469, 'Praises 3', sm=459, saint=FO),
        ],
        'praises_glory': t(471, 476, 'Praises Glory', sl=470, composer='Germanus', saint=FO),
        'praises_closer_rubric': r(477, 477, 'Both now: Most blessed art thou'),
        'great_doxology_rubric': r(478, 480, 'Great Doxology, Litanies, Dismissal; the Gospel Sticheron; First Hour'),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'entrance_rubric', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verses'],
        'beatitudes_rubric': r(483, 484, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 485, 487), ('t', 488, 490), ('t', 491, 493), ('theot', 494, 496)], 'Beatitude'),
        'entrance_rubric': r(497, 497, 'After the Entrance, the Troparia of the Resurrection'),
        'troparia': [
            t(499, 502, 'Troparion of the holy forefathers at Liturgy', sl=498, label='plain', saint=FO),
        ],
        'kontakia': [
            t(504, 508, 'Kontakion of the holy forefathers at Liturgy', sl=503, label=['glory', 'both_now'], saint=FO),
        ],
        'prokeimenon': t(509, 510, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV, the hymn of the Fathers: ',
                         tone=4, saint=FO),
        'prokeimenon_verse': verse(511, 511, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(512, 523, 'Epistle', 'THE EPISTLE TO THE COLOSSIANS', '(3:4-11)',
                             {'book': 'Colossians', 'chapter': 3, 'verses': '4-11'}),
        'alleluia': t(524, 525, 'Alleluia', pre='Alleluia, in Tone IV: ', tone=4, saint=FO),
        'alleluia_verse': verse(526, 526, 'Alleluia verse'),
        'gospel': s.reading(527, 541, 'Gospel', 'THE GOSPEL ACCORDING TO ST. LUKE', '(14:16-24)',
                            {'book': 'Luke', 'chapter': 14, 'verses': '16-24'}),
        'communion_verses': [
            # The first is the SUNDAY'S (the Octoechos gives it): encoding_rule_v2.md 1.7.
            t(542, 543, 'Communion Verse (of the Sunday)', pre='Communion Verse: ', label='plain', saint='resurrection'),
            t(544, 545, 'Communion Verse of the forefathers', pre='Communion Verse: ', label='plain', saint=FO),
        ],
    }
    o3 = matins['canons'][1]['odes'][3]['items']
    for i in range(4):
        assert same(liturgy['beatitudes'][i], o3[i]), ('Beatitude differs from Ode III', i)
    assert same(liturgy['kontakia'][0], matins['kontakia_ode6'][0]), 'the kontakion at Liturgy differs from Ode VI'

    entry = {
        'kind': 'saint',
        'name': 'the holy Forefathers',
        'title': s.node(s.raw(2, 4), 2, 'title'),
        'rank': None,
        'movable': {'from': '12-11', 'to': '12-17', 'weekday': 0},
        'fekula_section': None,
        'source_file': s.file,
        'note': ('A MOVABLE SUNDAY: the Sunday of the Holy Forefathers, "which falleth between the 11th and 17th '
                 'days of the month of December". Stored under 11 December, where the book prints it, with '
                 '`movable`; hidden on every other day and first on its Sunday (encoding_rule_v2.md 1.7; Q-0019, '
                 'ruled by Bill 24 Dec 2026). NO RANK: ODS vol. III states none ("not stated by the editor", '
                 'ods3-1211x1217-sun pp. 64-66) and none is inferred, though the page appoints the Polyeleos; its '
                 'vol. III order drives it. At Vespers 3 stichera of the Resurrection and 3 by Anatolius (not '
                 'printed) and 4 of the forefathers, with the dogmatikon of the tone; at the Litiya the sticheron '
                 'of the temple and a Glory of the forefathers; the Aposticha from the Octoechos with a Glory of '
                 'the forefathers. At Matins three canons: the Resurrection, the Three Youths and Daniel '
                 '(Theophanes, Tone VIII) and the forefathers (Joseph, Tone I). After Ode III the page prints a '
                 '"Sessional Hymn of the holy youths" (vol. III names the hymn sung there the hypakoe of the '
                 'Forefathers); after Ode VI one kontakion, headed "of the three holy youths" at Matins and "of '
                 'the holy forefathers" at Liturgy (the same text). A SYNAXARION is printed after the kontakion: '
                 'two verses and a reading in modern English, stored as printed. Three stichera are printed at the '
                 'Praises for the "4" appointed (vol. III: the first is repeated). At Liturgy the four Beatitude '
                 'troparia of Ode III of the forefathers are printed again; the first Communion Verse is the '
                 'Sunday\'s own.'),
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
