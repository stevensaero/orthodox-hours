# 12-18.pdf — COMMEMORATION OF THE HOLY MARTYR SEBASTIAN & HIS COMPANY (7 pages). A
# simple service. The page says twice that there is NO KONTAKION. Boundaries read off
# the extracted page, 24 Dec 2026.
from daily_lib import Src, ABS, same

def build():
    s = Src('12-18')
    t, r = s.t, s.r
    s.mark(4, 51, 225)
    s.mark(55, 75, 111, 131, 147, 165, 185, 204)

    assert same(t(46, 49, 'tr1'), t(227, 230, 'tr2')), 'troparion sites diverge'
    s.mark(226)
    troparion = t(46, 49, 'Troparion of the holy martyrs', sl=45,
                  verified_sites=[{'locus': 'p2 end of Vespers', 'tone': 4}, {'locus': 'p7 AT LITURGY', 'tone': 4}])

    vespers = {
        'order': ['lic_rubric', 'lic', 'theotokos_stichera_rubric', 'theotokos_stichera',
                  'lic_closer', 'lic_stavrotheotokion', 'troparion'],
        'lic_rubric': r(5, 5, 'LIC rubric'),
        'lic': s.seq(7, [10, 14, 18], 'LIC', sm=6, label='plain', first={'tone': 1}),
        'theotokos_stichera_rubric': r(19, 20, 'Stichera of the Theotokos rubric (Alleluia days)'),
        'theotokos_stichera': s.seq(21, [25, 29, 33], 'Sticheron of the Theotokos', label='plain'),
        # "in the same melody": the melody, and so the tone, of the stichera (Tone I).
        'lic_closer': t(35, 38, 'LIC Glory/Both now Theotokion', sl=34, type='theotokion', tone=1),
        'lic_stavrotheotokion': t(40, 44, 'LIC Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion'),
    }

    matins = {
        'order': ['canon_rubric', 'canons', 'sessional_ode3', 'kontakion_rubric'],
        'canon_rubric': r(52, 54, 'Canon rubric'),
        'canons': [{
            'title': s.raw(52, 54),
            'composer': 'Joseph',
            'acrostic': 'I wisely render divine honor to thee, O martyr,',
            'tone': 1,
            'odes': {
                1: s.ode(1, (56, 58), [61, 64, 67, 70, 74]),
                3: s.ode(3, (76, 79), [82, 85, 88, 93]),
                4: s.ode(4, (112, 114), [117, 120, 123, 126, 130]),
                5: s.ode(5, (132, 135), [137, 140, 143, 146]),
                6: s.ode(6, (148, 150), [153, 156, 159, 162]),
                7: s.ode(7, (166, 169), [172, 175, 178, 181, 184]),
                8: s.ode(8, (186, 189), [192, 195, 198, 202]),
                9: s.ode(9, (205, 208), [211, 215, 218, 221, 224]),
            },
        }],
        'sessional_ode3': [
            t(96, 100, 'Ode III sessional', sl=94, sm=95, label='plain'),
            t(102, 105, 'Ode III sessional Theotokion', sl=101, type='theotokion', label=['glory', 'both_now', 'theotokion']),
            t(106, 110, 'Ode III sessional Stavrotheotokion', pre='Stavrotheotokion: ', type='stavrotheotokion',
              label='stavrotheotokion'),
        ],
        'kontakion_rubric': r(163, 163, 'N.B.: There is no Kontakion for this service'),
    }

    liturgy = {
        'order': ['troparion', 'kontakion_rubric'],
        'kontakion_rubric': r(231, 231, 'There is no Kontakion'),
    }

    entry = {
        'kind': 'saint',
        # Hand-entered: how the dismissal names the day's saints. From the title line.
        'name': 'the holy Martyr Sebastian and those with him',
        'title': s.node(s.raw(3), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'simple',
        'fekula_section': '2A',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('Rank by the encoding_rule_v2.md 1.1 waterfall: 3 stichera of the martyrs at Lord I have cried, no '
                 'Polyeleos, no Great Doxology appointed. ODS vol. III has no fixed 12-18 entry (its 18 to 19 December '
                 'entry is the movable Sunday before the Nativity, file 12-18B, held under Q-0019). Three stichera of '
                 'the Theotokos for Alleluia days; no aposticha rubric. One canon by Joseph "with 4 Troparia". THE '
                 'PAGE SAYS TWICE THAT THERE IS NO KONTAKION: "N.B.: There is no Kontakion for this service" after '
                 'Ode VI, and "There is no Kontakion" at Liturgy; both are stored as rubrics. No exapostilarion. The '
                 'troparion is the general one of martyrs. The Ode V irmos is printed "O Hou hast shone".'),
        'troparion': troparion,
        'kontakion': ABS('The page states it: "N.B.: There is no Kontakion for this service" (p5) and "There is no '
                         'Kontakion" at Liturgy (p7).'),
        'general_fallback': {
            'type': 'Martyrs', 'name': 'Sebastian and those with him',
            'basis': ('The page heads the service "the holy martyrs" and states that it has no kontakion, so where '
                      'the order of a service calls for one the General Menaion service to several martyrs supplies '
                      'it. Whether the page\'s "There is no Kontakion" means none is to be sung at all is not '
                      'settled.'),
        },
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
