# 12-19.pdf — COMMEMORATION OF THE HOLY MARTYR BONIFACE (6 pages). A simple service.
# NO troparion is printed, no aposticha rubric, no ikos, no exapostilarion, nothing for
# the Liturgy. Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, ABS

def build():
    s = Src('12-19')
    t, r = s.t, s.r
    s.mark(4, 49)
    s.mark(53, 70, 102, 114, 128, 148, 164, 183)

    kontakion = t(145, 147, 'Kontakion of the holy martyr', sl=143, sm=144)

    vespers = {
        'order': ['lic_rubric', 'lic', 'theotokos_stichera_rubric', 'theotokos_stichera',
                  'lic_closer', 'lic_stavrotheotokion'],
        'lic_rubric': r(5, 5, 'LIC rubric'),
        'lic': s.seq(7, [10, 14, 19], 'LIC', sm=6, label='plain', first={'tone': 4}),
        'theotokos_stichera_rubric': r(20, 21, 'Stichera of the Theotokos rubric (Alleluia days)'),
        'theotokos_stichera': s.seq(22, [26, 31, 36], 'Sticheron of the Theotokos', label='plain'),
        # "in the same melody": the melody, and so the tone, of the stichera (Tone IV).
        'lic_closer': t(38, 41, 'LIC Glory/Both now Theotokion', sl=37, type='theotokion', tone=4),
        'lic_stavrotheotokion': t(43, 47, 'LIC Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion'),
    }

    matins = {
        'order': ['canon_rubric', 'canons', 'sessional_ode3', 'kontakion'],
        'canon_rubric': r(50, 52, 'Canon rubric'),
        'canons': [{
            'title': s.raw(50, 52),
            'composer': 'Joseph',
            'acrostic': 'With faith I hymn thee, O most radiant martyr',
            'tone': 4,
            'odes': {
                1: s.ode(1, (54, 57), [60, 63, 66, 69]),
                3: s.ode(3, (71, 73), [76, 78, 81, 84]),
                4: s.ode(4, (103, 105), [107, 109, 111, 113]),
                5: s.ode(5, (115, 116), [119, 121, 124, 127]),
                6: s.ode(6, (129, 131), [134, 136, 139, 142]),
                7: s.ode(7, (149, 151), [154, 156, 159, 162]),
                8: s.ode(8, (165, 167), [170, 173, 176, 179, 182]),
                9: s.ode(9, (184, 187), [190, 193, 196, 199, 202]),
            },
        }],
        'sessional_ode3': [
            t(88, 91, 'Ode III sessional', sl=86, sm=87, label='plain'),
            t(93, 96, 'Ode III sessional Theotokion', sl=92, type='theotokion', label=['glory', 'both_now', 'theotokion']),
            t(97, 101, 'Ode III sessional Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion',
              label='stavrotheotokion'),
        ],
    }

    entry = {
        'kind': 'saint',
        # Hand-entered: how the dismissal names the day's saint. From the title line.
        'name': 'the holy Martyr Boniface',
        'title': s.node(s.raw(3), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'simple',
        'fekula_section': '2A',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('Rank by the encoding_rule_v2.md 1.1 waterfall: 3 stichera of the martyr at Lord I have cried, no '
                 'Polyeleos, no Great Doxology appointed. ODS vol. III has no fixed 12-19 entry (its 18 to 19 December '
                 'entry is the movable Sunday before the Nativity, 12-18B, Q-0019). A SHORT service: three stichera, '
                 'the three stichera of the Theotokos for Alleluia days, a Theotokion and Stavrotheotokion, then '
                 'Matins; NO aposticha rubric and NO TROPARION is printed anywhere in the file. One canon by Joseph '
                 '"with 4 Troparia"; a sessional hymn after Ode III; a kontakion after Ode VI with no ikos; no '
                 'exapostilarion; nothing for the Liturgy.'),
        'troparion': ABS('No troparion is printed anywhere in 12-19.pdf.'),
        'kontakion': kontakion,
        'general_fallback': {
            'type': 'Martyr', 'name': 'Boniface',
            'basis': ('The page heads the service "the holy martyr Boniface" (singular) and prints no troparion, so '
                      'the General Menaion service to one martyr supplies it. What the OCA sings for him was not '
                      'checked: there is no OCA text for 19 December.'),
        },
        'vespers': vespers, 'matins': matins,
    }
    return s, entry, ['identity', 'vespers', 'matins']
