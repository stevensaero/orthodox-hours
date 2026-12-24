# 12-17.pdf — FOREFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE HOLY PROPHET
# DANIEL & OF THE THREE HOLY YOUTHS, ANANIAS, AZARIAS & MISAEL (12 pages). ONE printed
# service for the prophet and the youths: one entry, items tagged with `saint` where
# the page divides them. Two canons, interleaved in print, stored whole. Boundaries
# read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

DA, YO = 'Daniel', 'the Three Youths'

def build():
    s = Src('12-17')
    t, r = s.t, s.r
    s.mark(6, 68, 376)
    s.mark(70, 103, 166, 194, 224, 263, 295, 328)
    da_labels = [104, 167, 195, 225, 264, 296, 329]
    yo_labels = [114, 183, 206, 236, 280, 306, 341]
    for n in da_labels:
        assert s.raw(n) == 'Canon of the holy prophet', (n, s.raw(n))
    for n in yo_labels:
        assert s.raw(n) == 'Canon of the holy youths', (n, s.raw(n))
    s.mark(*da_labels, *yo_labels)

    # ONE troparion "of the righteous ones", for the prophet and the youths together.
    assert same(t(62, 65, 'tr1'), t(393, 396, 'tr2')), 'troparion sites diverge'
    s.mark(392)
    troparion = t(62, 65, 'Troparion of the righteous ones', sl=61,
                  verified_sites=[{'locus': 'p2 end of Vespers', 'tone': 2}, {'locus': 'p11 AT LITURGY', 'tone': 2}])
    assert same(t(127, 130, 'a'), t(398, 401, 'b')), 'kontakion of the prophet: sites diverge'
    assert same(t(251, 255, 'a'), t(403, 407, 'b')), 'kontakion of the youths: sites diverge'

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha_closer',
                  'troparion', 'troparion_closer_rubric'],
        # "6 Stichera, 3 of the holy prophet, in Tone IV:" then "And 3 Stichera of the holy
        # youths, in Tone IV:".
        'lic_rubric': r(7, 7, 'LIC rubric'),
        'lic': s.seq(9, [12, 17, 21], 'LIC', sm=8, label='plain', first={'tone': 4}, saint=DA) + [
            t(24, 27, 'LIC 4', sl=22, sm=23, label='plain', saint=YO),
            t(28, 31, 'LIC 5', sm=23, label='plain', saint=YO),
            t(32, 36, 'LIC 6', sm=23, label='plain', saint=YO),
        ],
        'lic_glory': t(39, 50, 'LIC Glory', sl=38),
        'lic_closer': t(52, 55, 'LIC Both now, of the forefeast', sl=51, type='of_the_feast', saint='forefeast'),
        'aposticha_rubric': r(56, 56, 'Aposticha rubric'),
        # One hymn at "Glory ..., Both now ..., in Tone VI": of Daniel and of the Nativity
        # he foretold. The page gives it no type.
        'aposticha_closer': t(58, 60, 'Aposticha Glory/Both now', sl=57, type='plain'),
        'troparion_closer_rubric': r(66, 66, 'Both now, Theotokion or Stavrotheotokion'),
    }

    s.mark(71, 72, 88, 89)
    matins = {
        'order': ['canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion_glory', 'exapostilarion_closer', 'aposticha_rubric', 'aposticha_closer'],
        'canon_rubric': r(69, 69, 'Canon rubric'),
        'canons': [
            {'title': s.raw(71, 72), 'composer': 'Theophanes', 'tone': 8,
             'acrostic': 'With hymns I will crown the wise Daniel',
             'odes': {
                 1: s.ode(1, (73, 75), [78, 81, 84, 87]),
                 3: s.ode(3, (105, 106), [109, 111, 113]),
                 4: s.ode(4, (168, 170), [173, 176, 178, 181]),
                 5: s.ode(5, (196, 198), [200, 203, 205]),
                 6: s.ode(6, (226, 228), [230, 233, 235]),
                 7: s.ode(7, (265, 267), [270, 273, 276, 279]),
                 8: s.ode(8, (297, 298), [300, 303, 305]),
                 9: s.ode(9, (330, 332), [334, 336, 339]),
             }},
            {'title': s.raw(88, 89), 'composer': 'Theophanes', 'tone': 8,
             'acrostic': 'I hymn the three youths and the great Daniel',
             'odes': {
                 1: s.ode(1, (90, 92), [94, 96, 99, 102]),
                 3: s.ode(3, (115, 116), [118, 120, 122, 124]),
                 4: s.ode(4, (184, 185), [187, 189, 191, 193]),
                 5: s.ode(5, (207, 210), [213, 216, 219, 223]),
                 6: s.ode(6, (237, 240), [243, 246, 249]),
                 7: s.ode(7, (281, 283), [285, 288, 291, 294]),
                 8: s.ode(8, (307, 311), [315, 319, 323, 327]),
                 9: s.ode(9, (342, 344), [346, 348, 350, 353]),
             }},
        ],
        # After Ode III the kontakion and ikos of the prophet, then the sessional hymns;
        # after Ode VI the kontakion and ikos of the youths.
        'kontakia_ode3': [
            t(127, 130, 'Kontakion of the holy prophet (after Ode III)', sl=125, sm=126, label='plain', saint=DA),
            t(131, 135, 'Ikos of the holy prophet', pre='Ikos: ', label='plain', saint=DA),
        ],
        'sessional_ode3': [
            t(138, 143, 'Ode III sessional (youths)', sl=136, sm=137, label='plain', saint=YO),
            # "in the same melody": the melody, and so the tone, of the hymn before it (Tone VIII).
            t(146, 151, 'Ode III sessional (prophet)', sl=145, label='glory', saint=DA, tone=8),
            t(153, 158, 'Ode III sessional Theotokion', sl=152, type='theotokion', label=['both_now', 'theotokion']),
            t(159, 165, 'Ode III sessional Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion',
              label='stavrotheotokion'),
        ],
        'kontakia_ode6': [
            t(251, 255, 'Kontakion of the holy youths (after Ode VI)', sl=250, label='plain', saint=YO),
            t(256, 261, 'Ikos of the holy youths', pre='Ikos: ', label='plain', saint=YO),
        ],
        'exapostilarion_glory': t(355, 359, 'Exapostilarion of the holy prophet, at Glory', sl=354, saint=DA),
        'exapostilarion_closer': t(361, 365, 'Exapostilarion Theotokion', sl=360, type='theotokion'),
        'aposticha_rubric': r(366, 366, 'Matins Aposticha rubric'),
        'aposticha_closer': t(368, 374, 'Matins Aposticha Glory/Both now', sl=367, type='plain'),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparion', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(377, 378, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 379, 380), ('t', 381, 382), ('t', 383, 385), ('t', 386, 388),
                             ('theot', 389, 391)], 'Beatitude'),
        'kontakia': [
            t(398, 401, 'Kontakion of the holy prophet at Liturgy', sl=397, label='plain', saint=DA),
            t(403, 407, 'Kontakion of the holy youths at Liturgy', sl=402, label='plain', saint=YO),
        ],
        'prokeimenon': t(408, 408, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': t(409, 409, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(411, 424, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§330 (HEB. 11: 33-40)',
                             {'book': 'Hebrews', 'chapter': 11, 'verses': '33-40', 'pericope_number': 330}),
        'alleluia': t(425, 426, 'Alleluia', pre='Alleluia, in Tone IV: '),
        'alleluia_verse': t(427, 428, 'Alleluia verse', pre='Verse: ', label='refrain'),
        'gospel': s.reading(429, 445, 'Gospel', 'GOSPEL ACCORDING TO LUKE', '§62 (11:47-12: 1)',
                            {'book': 'Luke', 'chapter': 11, 'verses': '11:47-12:1', 'pericope_number': 62}),
        'communion_verse': t(446, 447, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'saint',
        # Hand-entered: how the dismissal names the day's saints. From the title lines.
        'name': 'the holy Prophet Daniel and the three holy Youths Ananias, Azarias and Misael',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'simple',
        'fekula_section': '2B',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('ONE printed service for the prophet and the three youths: one entry, items tagged with `saint` '
                 'where the page divides them. THE TITLE READS "FOREFEAST OF THE NATIVITY OF CHRIST" (17 December; '
                 'the forefeast proper begins on the 20th): the Both now at Lord I have cried is "of the forefeast" '
                 'and the hymns look to the Nativity, but the page still appoints the aposticha and a canon "from the '
                 'Oktoechos", so it is NOT encoded as a day of the forefeast. Rank by the encoding_rule_v2.md 1.1 '
                 'waterfall, step 6: six stichera split 3 + 3 between the prophet and the youths, no Polyeleos, no '
                 'Great Doxology: simple, Fekula 2B (a double service). ODS vol. III has an order for 17 December '
                 'ONLY when it is a Sunday (ods3-1217-sun, pp. 69-71: the Sunday of the Forefathers with the Prophet '
                 'Daniel); it is not entered yet (Q-0019). One troparion "of the righteous ones" for all. Two canons '
                 'by Theophanes, both Tone VIII. The kontakion and ikos of the prophet stand after Ode III, those of '
                 'the youths after Ode VI; both kontakia are printed at Liturgy, the prophet\'s first. A Glory at Lord '
                 'I have cried by Anatolius; one hymn at Glory, Both now at each aposticha (Vespers, Tone VI; Matins, '
                 'by Malaxas, Tone VI). At Liturgy the rubric appoints 8 Beatitude troparia, 4 from Ode III of the '
                 'prophet\'s canon and 4 from Ode VI of the youths\'; two of each are printed, the first three marked '
                 'Twice, with the Theotokion of Ode VI. Readings printed.'),
        'troparion': troparion,
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
