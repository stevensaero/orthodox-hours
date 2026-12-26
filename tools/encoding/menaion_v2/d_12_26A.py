# 12-26A.pdf — SUNDAY ON OR AFTER THE 26th OF DECEMBER: THE SUNDAY AFTER THE NATIVITY OF
# CHRIST. COMMEMORATION OF THE HOLY RIGHTEOUS ONES: JOSEPH THE BETROTHED, DAVID THE KING, AND
# JAMES THE BROTHER OF THE LORD.
#
# A MOVABLE SUNDAY (Q-0019, ruled by Bill 24 Dec 2026): stored under the date the book prints
# it, as a service of 26 December, with `movable` giving its window and weekday. It is hidden
# on every other day and comes first on its Sunday. It carries NO rank: ODS vol. III states
# none (ods3-1226x1230-sun pp. 104-107, ods3-1231-sun pp. 108-110) and its order drives it.
# Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, RO = 'feast', 'Righteous Ones'

def build():
    s = Src('12-26A')
    t, r = s.t, s.r
    s.mark(10, 113, 464)
    s.mark(134, 166, 221, 255, 280, 322, 350, 386)
    c1_labels = [167, 222, 256, 281, 323, 351, 387]
    c2_labels = [181, 241, 267, 293, 336, 369, 400]
    for n in c1_labels:
        assert s.raw(n) == 'Canon I', (n, s.raw(n))
    for n in c2_labels:
        assert s.raw(n) == 'Canon II', (n, s.raw(n))
    s.mark(*c1_labels, *c2_labels)
    s.mark(135, 136, 151)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer_rubric', 'entrance_rubric',
                  'litiya_rubric', 'litiya', 'litiya_closer', 'aposticha_rubric', 'aposticha_glory',
                  'aposticha_closer', 'troparia', 'no_vigil_rubric'],
        'rubric': r(11, 11, 'The first Kathisma in its entirety'),
        # "3 Stichera of the Resurrection. Then 4 Stichera of the Feast, in Tone II" and "3
        # Stichera of the righteous ones, in Tone I".
        'lic_rubric': r(12, 12, 'LIC rubric: 3 Stichera of the Resurrection'),
        'lic': [
            plain(14, 22, 'LIC 1 (feast)', sl=13, tone=2, saint=FE),
            t(23, 26, 'LIC 2 (feast)', pre='The composition of Anatolius: ', composer='Anatolius', saint=FE),
            plain(27, 33, 'LIC 3 (feast)', saint=FE),
            plain(34, 38, 'LIC 4 (feast)', saint=FE),
        ] + s.seq(42, [45, 48, 51], 'LIC (righteous ones)', sl=40, sm=41, label='plain', first={'tone': 1}, saint=RO),
        'lic_glory': t(53, 56, 'LIC Glory', sl=52, saint=RO),
        'lic_closer_rubric': r(57, 57, 'Both now, Dogmatic Theotokion, in the Tone of the week'),
        'entrance_rubric': r(58, 58, 'Entrance. Prokeimenon of the day'),
        'litiya_rubric': r(59, 59, 'At the Litiya, the Stichera chanted on the Feast, in Tone I'),
        'litiya': s.seq(60, [66, 71, 76, 82], 'Litiya', label='plain', first={'tone': 1}, saint=FE),
        'litiya_closer': t(84, 87, 'Litiya Glory, Both now', sl=83, type='of_the_feast', saint=FE, composer='John the Monk'),
        'aposticha_rubric': r(88, 88, 'On the Aposticha, the Stichera of the Resurrection'),
        'aposticha_glory': t(90, 92, 'Aposticha Glory', sl=89, saint=RO),
        # "in the same tone": Tone VI.
        'aposticha_closer': t(94, 98, 'Aposticha Both now', sl=93, type='of_the_feast', saint=FE, tone=6),
        # "After the Blessing of the Loaves, the Troparion of the feast (Twice) and that of the
        # righteous ones (Once)".
        'troparia': [
            t(100, 103, 'Troparion of the feast at Vespers', sl=99, label='of_the_feast', saint=FE),
            t(105, 108, 'Troparion of the righteous ones at Vespers', sl=104, label='plain', saint=RO),
        ],
        'no_vigil_rubric': r(109, 111, 'Where the vigil is not served: at Compline the kontakia'),
    }

    # Canon I is the FIRST CANON OF THE FEAST (Cosmas, Tone I), printed here in the troparia
    # this Sunday takes of it; Canon II is the canon of the righteous ones (Tone IV).
    ode1_c2 = s.ode(1, (152, 154), [157, 160, 162, 164])
    ode1_c2['katavasia_rubric'] = r(165, 165, 'Katavasia: "Christ is born"')
    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'psalter_rubric', 'canon_rubric', 'canons',
                  'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion_rubric', 'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer_rubric',
                  'great_doxology_rubric', 'hours_rubric'],
        'god_is_lord_rubric': r(114, 114, 'God is the Lord: the Troparion of the Resurrection, Twice'),
        'troparia': [
            t(116, 119, 'Troparion of the righteous ones at God is the Lord', sl=115, label='glory', saint=RO),
            t(121, 124, 'Troparion of the feast at God is the Lord', sl=120, label=['both_now', 'of_the_feast'], saint=FE),
        ],
        'psalter_rubric': r(125, 128, 'Sessional hymns, Evlogitaria, Hypakoe, Gospel of the Resurrection'),
        'canon_rubric': r(129, 133, 'The canons: Resurrection 4, Theotokos 2, Feast 4, righteous ones 4'),
        'canons': [
            {'title': s.raw(135, 136), 'composer': 'Cosmas of Maiuma', 'tone': 1,
             'acrostic': 'Having become man, Christ remaineth God as He was before',
             'odes': {
                 1: s.ode(1, (137, 139), [142, 146, 149]),
                 3: s.ode(3, (168, 171), [174, 177, 180]),
                 4: s.ode(4, (223, 227), [232, 236, 240]),
                 5: s.ode(5, (257, 260), [263, 266]),
                 6: s.ode(6, (282, 285), [289, 292]),
                 7: s.ode(7, (324, 326), [329, 332, 335]),
                 8: s.ode(8, (352, 356), [360, 364, 368]),
                 9: s.ode(9, (388, 390), [393, 396, 399]),
             }},
            {'title': s.raw(151), 'composer': 'Cosmas the Monk', 'tone': 4,
             'odes': {
                 1: ode1_c2,
                 3: s.ode(3, (182, 183), [185, 187, 190, 192]),
                 4: s.ode(4, (242, 243), [246, 249, 252, 254]),
                 5: s.ode(5, (269, 271), [273, 275, 277, 279]),
                 6: s.ode(6, (294, 296), [298, 301, 304, 308]),
                 7: s.ode(7, (337, 339), [341, 343, 347, 349]),
                 8: s.ode(8, (370, 372), [375, 378, 381, 385]),
                 9: s.ode(9, (401, 403), [407, 410, 413, 416]),
             }},
        ],
        'kontakia_ode3': [
            t(195, 198, 'Kontakion of the feast (after Ode III)', sl=193, sm=194, label='plain', saint=FE),
            t(199, 204, 'Ikos of the feast', pre='Ikos: ', label='plain', saint=FE),
        ],
        # "Glory ..., in the same melody": Tone III.
        'sessional_ode3': [
            t(207, 210, 'Ode III sessional of the righteous ones', sl=205, sm=206, label='plain', saint=RO),
            t(212, 214, 'Ode III sessional, Glory', sl=211, label='glory', tone=3, saint=FE),
            t(217, 220, 'Ode III sessional, Both now', sl=215, sm=216, label='both_now', saint=RO),
        ],
        'kontakia_ode6': [
            t(311, 314, 'Kontakion of the righteous ones (after Ode VI)', sl=309, sm=310, label='plain', saint=RO),
            t(315, 321, 'Ikos of the righteous ones', pre='Ikos: ', label='plain', saint=RO),
        ],
        'exapostilarion_rubric': r(417, 417, 'Exapostilarion of the Resurrection; Glory, that of the righteous ones'),
        'exapostilarion': t(419, 422, 'Exapostilarion of the righteous ones', sm=418,
                            sourceLabel='Exapostilarion of the righteous ones', saint=RO),
        # Printed "(Thrice)".
        'exapostilarion_closer': t(425, 427, 'Exapostilarion of the feast', sl=423, type='of_the_feast', saint=FE),
        'praises_rubric': r(428, 428, 'On the Praises, 4 Stichera of the Resurrection, and 4 of the feast'),
        'praises': [
            plain(430, 434, 'Praises 1', sl=429, saint=FE),
            plain(435, 439, 'Praises 2', saint=FE),
            verse(440, 441, 'Praises verse 1'),
            plain(442, 446, 'Praises 3', saint=FE),
            verse(447, 448, 'Praises verse 2'),
            plain(449, 451, 'Praises 4', saint=FE),
        ],
        'praises_glory': t(453, 456, 'Praises Glory', sl=452, saint=RO),
        'praises_closer_rubric': r(457, 457, 'Now and ever: Most blessed art Thou, O Virgin Theotokos'),
        'great_doxology_rubric': r(458, 459, 'Great Doxology; Troparion of the Resurrection; Evangelical Sticheron'),
        'hours_rubric': r(460, 462, 'At the Hours'),
    }
    # p12 Praises 2: the text layer joins "testing" and "but" (as 12-25 p22); the page prints
    # them apart. Stored as extracted.
    assert 'testingbut' in s.raw(438), s.raw(438)
    matins['praises'][1]['provenance_note'] = ('The text layer joins "testing" and "but" ("testingbut"); '
                                                'pdftotext -layout reads "testing but". Stored as extracted.')
    assert s.raw(457).startswith('Now and even.,'), s.raw(457)

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'entrance_rubric', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia_rubric', 'alleluia', 'gospel',
                  'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion', 'communion_verses'],
        # "12 Troparia: 4 from the Octoechos, 4 from the canon of the feast (which varies
        # depending on the day on which the Sunday falls), and 4 from ODE VI of the canon of
        # the righteous ones": the four of the righteous ones are printed.
        'beatitudes_rubric': r(465, 467, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 468, 469), ('t', 470, 472), ('t', 473, 475), ('theot', 476, 478)], 'Beatitude'),
        'entrance_rubric': r(479, 479, 'After the Entrance, the Troparia of the Resurrection'),
        'troparia': [
            t(481, 484, 'Troparion of the feast at Liturgy', sl=480, label='of_the_feast', saint=FE),
            t(486, 489, 'Troparion of the righteous ones at Liturgy', sl=485, label='plain', saint=RO),
        ],
        'kontakia': [
            t(491, 494, 'Kontakion of the righteous ones at Liturgy', sl=490, label='glory', saint=RO),
            t(496, 499, 'Kontakion of the feast at Liturgy', sl=495, label=['both_now', 'of_the_feast'], saint=FE),
        ],
        'prokeimenon': t(502, 502, 'Liturgy Prokeimenon of the righteous ones', sl=501, saint=RO),
        'prokeimenon_verse': verse(503, 503, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(504, 516, 'Epistle', 'THE EPISTLE TO THE GALATIANS', '(1:11-19)',
                             {'book': 'Galatians', 'chapter': 1, 'verses': '11-19'}),
        'alleluia_rubric': r(517, 517, 'Alleluia in the Tone of the week, with its Verse. Then'),
        'alleluia': t(518, 518, 'Alleluia of the righteous ones', pre='Alleluia, in Tone IV: ', tone=4, saint=RO),
        'gospel': s.reading(519, 541, 'Gospel', 'THE GOSPEL ACCORDING TO ST. MATTHEW', '(2:13-23)',
                            {'book': 'Matthew', 'chapter': 2, 'verses': '13-23'}),
        'megalynarion_rubric': r(542, 542, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(543, 544, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        'megalynarion': t(545, 548, 'Irmos of Ode IX of Canon I, at Liturgy', pre='Katavasia I: '),
        'communion_verses': [
            # Verse I is the SUNDAY'S (the Octoechos gives it); tagged so that no plan counts it
            # among the hymns of the service.
            t(549, 550, 'Communion Verse I (of the Sunday)', pre='Communion Verse I: ', label='plain', saint='resurrection'),
            t(551, 552, 'Communion Verse II', pre='Communion Verse II: ', label='plain', saint=RO),
        ],
    }
    assert same(liturgy['megalynarion'], matins['canons'][0]['odes'][9]['irmos']), 'Liturgy irmos differs from Ode IX'
    # The four Beatitude troparia are Ode VI of the canon of the righteous ones, printed again.
    o6 = matins['canons'][1]['odes'][6]['items']
    for i in range(4):
        assert same(liturgy['beatitudes'][i], o6[i]), ('Beatitude differs from Ode VI', i)

    entry = {
        'kind': 'afterfeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy and righteous Joseph the Betrothed, David the King, and James the Brother of the Lord',
        'title': s.node(s.raw(3, 6), 3, 'title', sourceLabel=s.raw(2)),
        'rank': None,
        'movable': {'from': '12-26', 'to': '12-31', 'weekday': 0},
        'fekula_section': None,
        'preface_rubric': r(7, 9, 'N.B. If this Sunday fall on 26 to 30 December: Little Vespers as usual'),
        'source_file': s.file,
        'note': ('A MOVABLE SUNDAY: "Sunday on or after the 26th of December", the Sunday after the Nativity, '
                 'with the commemoration of the Righteous Ones (Joseph the Betrothed, David the King, James the '
                 'Brother of the Lord). Stored under 26 December, where the book prints it, with `movable` '
                 '(the Sunday falling from 26 to 31 December); hidden on every other day and first on its Sunday '
                 '(Q-0019, ruled by Bill 24 Dec 2026). NO RANK: ODS vol. III states none ("not stated by the '
                 'editor": ods3-1226x1230-sun pp. 104-107; ods3-1231-sun pp. 108-110 for the Sunday that is the '
                 'Apodosis), and encoding_rule_v2.md 1.1 forbids inferring one; its vol. III order drives it. '
                 'A service of the Resurrection, the feast and the righteous ones together: at Great Vespers 3 '
                 'stichera of the Resurrection (not printed), 4 of the feast and 3 of the righteous ones, with '
                 'the dogmatikon of the tone; the Litiya of the feast; the Aposticha of the Resurrection with a '
                 'Glory of the righteous ones and a Both now of the feast. At Matins the page prints Canon I of '
                 'the FEAST in the troparia this Sunday takes of it, and the canon of the righteous ones (Tone '
                 'IV) as Canon II. At Liturgy the four Beatitude troparia of Ode VI of the righteous ones are '
                 'printed; the four of the feast "vary depending on the day on which the Sunday falls" and are '
                 'not printed here. In place of "Meet it is": the refrain and the irmos of Canon I (Q-0024). '
                 'WHEN THE NATIVITY FALLS ON A SUNDAY there is no Sunday from 26 to 31 December: vol. III '
                 '(ods3-1226-mon) then joins these hymns to the Synaxis on Monday 26 December; that order is '
                 'not entered. p12: "Now and even." for "Now and ever".'),
        'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'great_vespers', 'matins', 'liturgy']
