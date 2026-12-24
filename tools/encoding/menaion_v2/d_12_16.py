# 12-16.pdf — COMMEMORATION OF THE HOLY PROPHET HAGGAI (5 pages). A simple service.
# NO troparion, NO kontakion, no aposticha rubric, no exapostilarion, nothing for the
# Liturgy. Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, ABS

def build():
    s = Src('12-16')
    t, r = s.t, s.r
    s.mark(4, 41)
    s.mark(44, 56, 86, 98, 112, 126, 139, 153)

    vespers = {
        'order': ['lic_rubric', 'lic', 'theotokos_stichera_rubric', 'theotokos_stichera',
                  'lic_closer', 'lic_stavrotheotokion'],
        'lic_rubric': r(5, 5, 'LIC rubric'),
        'lic': s.seq(7, [10, 14, 17], 'LIC', sm=6, label='plain', first={'tone': 8}),
        'theotokos_stichera_rubric': r(18, 19, 'Stichera of the Theotokos rubric (Alleluia days)'),
        'theotokos_stichera': s.seq(20, [23, 28, 31], 'Sticheron of the Theotokos', label='plain'),
        'lic_closer': t(33, 35, 'LIC Glory/Both now Theotokion', sl=32, type='theotokion'),
        'lic_stavrotheotokion': t(36, 39, 'LIC Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion'),
    }

    matins = {
        'order': ['canon_rubric', 'canons', 'sessional_ode3'],
        'canon_rubric': r(42, 43, 'Canon rubric'),
        'canons': [{
            'title': s.raw(42, 43),
            'composer': 'Theophanes',
            'acrostic': 'We sing the divinely given words of Haggai',
            'tone': 7,
            'odes': {
                1: s.ode(1, (45, 46), [48, 50, 52, 55]),
                3: s.ode(3, (57, 59), [62, 64, 66, 69]),
                4: s.ode(4, (87, 88), [91, 93, 95, 97]),
                5: s.ode(5, (99, 101), [104, 106, 108, 111]),
                6: s.ode(6, (113, 115), [118, 120, 122, 125]),
                7: s.ode(7, (127, 129), [132, 135, 138]),
                8: s.ode(8, (140, 142), [145, 148, 151]),
                9: s.ode(9, (154, 156), [159, 162, 164, 167]),
            },
        }],
        'sessional_ode3': [
            t(72, 75, 'Ode III sessional', sl=70, sm=71, label='plain'),
            t(78, 81, 'Ode III sessional Theotokion', sl=77, type='theotokion', label=['glory', 'both_now', 'theotokion']),
            t(82, 85, 'Ode III sessional Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion',
              label='stavrotheotokion'),
        ],
    }

    entry = {
        'kind': 'saint',
        # Hand-entered: how the dismissal names the day's saint. From the title line.
        'name': 'the holy Prophet Haggai',
        'title': s.node(s.raw(3), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'simple',
        'fekula_section': '2A',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('Rank by the encoding_rule_v2.md 1.1 waterfall: 3 stichera of the prophet at Lord I have cried, no '
                 'Polyeleos, no Great Doxology appointed. ODS vol. III has no fixed 12-16 entry (its 11 to 17 December '
                 'entries are the movable Sunday of the Forefathers, Q-0019). A SHORT service: three stichera, the '
                 'three stichera of the Theotokos for Alleluia days, a Theotokion and Stavrotheotokion, then Matins; '
                 'NO aposticha rubric, NO TROPARION and NO KONTAKION are printed anywhere in the file. One canon by '
                 'Theophanes (Odes VII and VIII have two troparia and a Theotokion); a sessional hymn after Ode III; '
                 'no exapostilarion; nothing for the Liturgy.'),
        'troparion': ABS('No troparion is printed anywhere in 12-16.pdf.'),
        'kontakion': ABS('No kontakion is printed anywhere in 12-16.pdf; Ode VI is followed at once by Ode VII.'),
        'general_fallback': {
            'type': 'Prophet', 'name': 'Haggai',
            'basis': ('The page heads the service "the holy prophet Haggai" and prints neither troparion nor '
                      'kontakion, so the General Menaion service to a prophet supplies them. What the OCA sings for '
                      'him was not checked: there is no OCA text for 16 December.'),
        },
        'vespers': vespers, 'matins': matins,
    }
    return s, entry, ['identity', 'vespers', 'matins']
