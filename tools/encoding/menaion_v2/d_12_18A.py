# 12-18A.pdf — COMMEMORATION OF OUR FATHER AMONG THE SAINTS MODESTUS, PATRIARCH OF
# JERUSALEM (11 pages). Second file of 18 December (c1). Six stichera (four printed,
# two marked Twice), God is the Lord, a sessional hymn at each kathisma, Praises and
# the Great Doxology; no Polyeleos. Theotokia "of the forefeast" throughout.
# Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

def build():
    s = Src('12-18A')
    t, r = s.t, s.r
    s.mark(5, 82, 326)
    s.mark(116, 135, 163, 180, 199, 231, 249, 266)

    sites = [t(72, 75, 'a'), t(84, 87, 'b'), t(351, 354, 'c')]
    for x in sites:
        x.pop('repeat', None)
    assert same(*sites), 'troparion sites diverge'
    s.mark(350)
    troparion = t(72, 75, 'Troparion of the holy hierarch', sl=71, verified_sites=[
        {'locus': 'p2 end of Vespers', 'tone': 4},
        {'locus': 'p3 God is the Lord', 'tone': 4, 'repeat': 2},
        {'locus': 'p10 AT LITURGY', 'tone': 4}])
    assert same(t(219, 223, 'k1'), t(356, 360, 'k2')), 'kontakion sites diverge'
    s.mark(355)
    kontakion = t(219, 223, 'Kontakion of the holy hierarch', sl=218,
                  verified_sites=[{'locus': 'p6 after Ode VI', 'tone': 3}, {'locus': 'p10 AT LITURGY', 'tone': 3}])
    ikos = t(224, 230, 'Ikos', pre='Ikos: ')

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparion', 'troparion_closer'],
        # "6 Stichera of the holy hierarch, in Tone II:" four are printed, the first two Twice.
        'lic_rubric': r(6, 6, 'LIC rubric'),
        'lic': s.seq(8, [11, 16, 20, 25], 'LIC', sm=7, first={'tone': 2}),
        'lic_glory': t(27, 31, 'LIC Glory', sl=26),
        'lic_closer': t(33, 40, 'LIC Both now, of the forefeast', sl=32, type='of_the_feast', saint='forefeast'),
        # "On the Aposticha, these Stichera, in Tone VIII:"
        'aposticha_rubric': r(42, 42, 'Aposticha rubric'),
        'aposticha': [
            t(43, 46, 'Aposticha 1', label='plain', tone=8),
            t(47, 47, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(48, 51, 'Aposticha 2', label='plain'),
            t(52, 53, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(54, 56, 'Aposticha 3', label='plain'),
        ],
        'aposticha_glory': t(58, 64, 'Aposticha Glory', sl=57),
        'aposticha_closer': t(66, 70, 'Aposticha Both now, Theotokion of the forefeast', sl=65,
                              type='of_the_feast', saint='forefeast'),
        # Printed "Glory ..., Both now ..., Theotokion:" with no tone; it follows the Tone IV troparion.
        'troparion_closer': t(77, 80, 'Dismissal Theotokion', sl=76, type='theotokion', tone=4),
    }

    matins = {
        'order': ['god_is_lord_rubric', 'troparion', 'troparion_closer', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'sessional_ode3', 'kontakion', 'ikos',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer', 'great_doxology_rubric'],
        'god_is_lord_rubric': r(83, 83, 'God is the Lord rubric'),
        'troparion_closer': t(89, 92, 'God is the Lord Theotokion', sl=88, type='theotokion', tone=4),
        'sessional_1': [
            t(94, 97, 'Sessional 1', sl=93, label='plain'),
            t(99, 102, 'Sessional 1 Theotokion of the forefeast', sl=98, type='of_the_feast', saint='forefeast',
              label=['glory', 'both_now', 'theotokion']),
        ],
        'sessional_2': [
            t(104, 107, 'Sessional 2', sl=103, label='plain'),
            t(109, 113, 'Sessional 2 Theotokion of the forefeast', sl=108, type='of_the_feast', saint='forefeast',
              label=['glory', 'both_now', 'theotokion']),
        ],
        'canon_rubric': r(114, 115, 'Canon rubric'),
        'canons': [{
            'title': s.raw(114, 115),
            'tone': 6,
            'odes': {
                1: s.ode(1, (117, 119), [123, 125, 128, 131, 134]),
                3: s.ode(3, (136, 138), [140, 143, 145, 148, 151]),
                4: s.ode(4, (164, 165), [167, 170, 173, 176, 179]),
                5: s.ode(5, (181, 183), [185, 188, 191, 194, 198]),
                6: s.ode(6, (200, 202), [205, 208, 211, 214, 217]),
                7: s.ode(7, (232, 234), [238, 240, 243, 245, 248]),
                8: s.ode(8, (250, 252), [254, 257, 260, 262, 265]),
                9: s.ode(9, (267, 270), [273, 277, 280, 283, 286]),
            },
        }],
        'sessional_ode3': [
            t(153, 156, 'Ode III sessional', sl=152, label='plain'),
            t(159, 162, 'Ode III sessional Theotokion', sl=158, type='theotokion',
              label=['glory', 'both_now', 'theotokion']),
        ],
        'exapostilarion': t(288, 291, 'Exapostilarion', sl=287, label='plain'),
        'exapostilarion_closer': t(293, 296, 'Exapostilarion Theotokion', sl=292, type='theotokion'),
        # "On the Praises, 4 Stichera, in Tone I:" three are printed, the first Twice.
        'praises_rubric': r(297, 297, 'Praises rubric'),
        'praises': s.seq(298, [301, 305, 309], 'Praises', first={'tone': 1}),
        'praises_glory': t(312, 318, 'Praises Glory', sl=311),
        'praises_closer': t(320, 323, 'Praises Both now, Theotokion of the forefeast', sl=319,
                            type='of_the_feast', saint='forefeast'),
        'great_doxology_rubric': r(324, 324, 'Great Doxology. Troparion. Dismissal. First Hour.'),
    }
    assert same(vespers['troparion_closer'], matins['troparion_closer']), 'the two printings of the theotokion diverge'

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparion', 'kontakion',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(327, 327, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 328, 329), ('t', 330, 332), ('t', 333, 334), ('t', 335, 337),
                             ('t', 338, 340), ('t', 341, 343), ('t', 344, 346), ('theot', 347, 349)], 'Beatitude'),
        'prokeimenon': t(362, 363, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone I: '),
        'prokeimenon_verse': t(364, 364, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(365, 374, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§ 318 (HEB. 7: 26-8: 2)',
                             {'book': 'Hebrews', 'chapter': 7, 'verses': '7:26-8:2', 'pericope_number': 318}),
        'alleluia': t(375, 376, 'Alleluia', pre='Alleluia, in Tone II: '),
        'alleluia_verse': t(377, 377, 'Alleluia verse', pre='Verse: ', label='refrain'),
        # The pericope number is printed "§ II": Matthew §11 (5:14-19).
        'gospel': s.reading(378, 388, 'Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§ II (MT. 5: 14-19)',
                            {'book': 'Matthew', 'chapter': 5, 'verses': '14-19', 'pericope_number': 11}),
        'communion_verse': t(389, 390, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'saint',
        # Hand-entered: how the dismissal names the day's saint. From the title lines.
        'name': 'our father among the saints Modestus, Patriarch of Jerusalem',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'doxology',
        'fekula_section': '2D',
        'oca_primary': False,
        'source_file': s.file,
        'note': ('Second file of 18 December, a separate service (Bill, 15 Nov 2026, on the lettered files). Rank by '
                 'the encoding_rule_v2.md 1.1 waterfall, step 4: no Little Vespers and no Polyeleos; the page appoints '
                 '"Great Doxology" after the Praises: Doxology, Fekula 2D. ODS vol. III has no fixed 12-18 entry. Six '
                 'stichera at Lord I have cried (four printed, the first two marked Twice), a Glory, and "Both now, '
                 'of the forefeast"; the Theotokia at the aposticha, at both kathismata and on the Praises are all '
                 'labelled "of the forefeast" (18 December; the forefeast proper begins on the 20th). No lessons. God '
                 'is the Lord with the troparion Twice; a sessional hymn at each kathisma; "Both canons from the '
                 'Oktoechos, without martyria, and the canon of the holy hierarch, with 6 Troparia" (four and a '
                 'Theotokion are printed in each ode; no composer or acrostic is named); four stichera on the Praises '
                 '(three printed, the first Twice). At Liturgy the rubric appoints 8 Beatitude troparia, 4 from Ode '
                 'III and 4 from Ode VI; four, three and the Theotokion of Ode VI are printed. The Gospel pericope '
                 'number is printed "§ II".'),
        'troparion': troparion, 'kontakion': kontakion, 'ikos': ikos,
        'vespers': vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'vespers', 'matins', 'liturgy']
