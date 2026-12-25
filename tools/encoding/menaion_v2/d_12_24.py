# 12-24.pdf — FOREFEAST OF THE NATIVITY OF CHRIST; COMMEMORATION OF THE HOLY
# VENERABLE-MARTYR EUGENIA (the Eve of the Nativity). ONE printed service: one entry,
# items tagged `saint`. Vespers, Compline (a full canon of the forefeast, Tone VI) and
# Matins are printed; NO Liturgy is printed in this file (on a weekday the Liturgy of the
# Eve is joined to the Vespers of the feast, file 12-25; the Royal Hours are file 12-24A,
# left out by ruling). Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

FE, EU = 'forefeast', 'Eugenia'

def build():
    s = Src('12-24')
    t, r = s.t, s.r
    s.mark(5, 80, 217)
    s.mark(83, 98, 111, 125, 142, 167, 181, 200)   # the ODE headings of Compline
    s.mark(239, 276, 321, 353, 383, 418, 450, 484)
    fe_labels = [277, 354, 384, 419, 451, 485]
    eu_labels = [288, 337, 366, 394, 432, 464, 500]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    # p9, Ode IV: the label is printed with a comma, "Canon of the forefeast,".
    assert s.raw(322) == 'Canon of the forefeast,', s.raw(322)
    for n in eu_labels:
        assert s.raw(n) == 'Canon of the holy martyr', (n, s.raw(n))
    s.mark(322, *fe_labels, *eu_labels)
    s.mark(81, 82, 240, 241, 255, 256)

    fe_sites = [t(74, 78, 'a'), t(219, 223, 'b')]
    for x in fe_sites:
        x.pop('repeat', None)
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(164, 166, 'a'), t(409, 411, 'b')), 'kontakion of the forefeast: sites diverge'

    vespers = {
        'order': ['lic_rubric', 'lic', 'lic_closer', 'aposticha_rubric', 'aposticha', 'aposticha_closer', 'troparia'],
        'lic_rubric': r(6, 6, 'LIC rubric'),
        'lic': s.seq(8, [14, 20, 26], 'LIC', sm=7, label='plain', first={'tone': 5}, saint=FE)
               + s.seq(29, [32, 37, 42], 'LIC (martyr)', sl=27, sm=28, label='plain', first={'tone': 8}, saint=EU),
        'lic_closer': t(44, 48, 'LIC Glory, Both now, of the forefeast', sl=43, type='of_the_feast', saint=FE,
                        label=['glory', 'both_now', 'of_the_feast']),
        'aposticha_rubric': r(49, 49, 'Aposticha rubric'),
        'aposticha': [
            t(51, 54, 'Aposticha 1', sm=50, label='plain', tone=1, saint=FE),
            t(55, 56, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(57, 60, 'Aposticha 2', sm=50, label='plain', saint=FE),
            t(61, 62, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(63, 66, 'Aposticha 3', sm=50, label='plain', saint=FE),
        ],
        'aposticha_closer': t(68, 72, 'Aposticha Glory, Both now', sl=67, type='of_the_feast', saint=FE,
                              label=['glory', 'both_now', 'of_the_feast']),
        # Only the troparion of the forefeast is printed; none of the martyr.
        'troparia': [
            t(74, 78, 'Troparion of the forefeast', sl=73, label='of_the_feast', saint=FE),
        ],
    }

    def plain(a, b, d):
        return t(a, b, d, label='plain')
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')
    def code(n, irmos, ends, extra=()):
        items, a = [], irmos[1] + 1
        for i, b in enumerate(ends, 1):
            while s.lines[a - 1].startswith('===== PAGE'):
                a += 1
            items.append(plain(a, b, 'Compline Ode %d troparion %d' % (n, i)))
            a = b + 1
        return {'irmos': t(irmos[0], irmos[1], 'Compline Ode %d irmos' % n, pre='Irmos: '), 'items': items + list(extra)}
    ccanon = {
        'title': s.raw(81, 82), 'acrostic': 'I hymn today the great Sabbath', 'tone': 6,
        'odes': {
            1: code(1, (84, 87), [90, 93, 96], extra=[rub(97, 97, 'Then both choirs together chant the Irmos again')]),
            3: code(3, (99, 101), [104, 107, 110]),
            4: code(4, (112, 114), [117, 121, 124]),
            5: code(5, (126, 129), [133, 137, 141]),
            6: code(6, (143, 147), [151, 155, 160]),
            7: code(7, (168, 170), [173, 176, 180]),
            8: code(8, (182, 186), [190, 194, 199]),
            9: code(9, (201, 204), [207, 211, 215]),
        }}
    assert 'I hymn today the great Sabbath' in s.raw(81, 82)
    compline = {
        # The title lines also carry the rubric "with 6 Troparia, each Irmos being chanted
        # twice"; they are stored whole as the canon's title.
        'order': ['canon', 'kontakion_rubric', 'kontakion'],
        'canon': ccanon,
        # After Ode VI.
        'kontakion_rubric': r(161, 161, 'Lord, have mercy! (Thrice) Glory, Both now'),
        'kontakion': t(164, 166, 'Kontakion of the forefeast at Compline', sl=162, sm=163, saint=FE),
    }

    canon_fe = {'title': s.raw(240, 241), 'composer': 'Joseph', 'tone': 2, 'acrostic': 'the (Greek) alphabet',
                'odes': {
                    1: s.ode(1, (242, 244), [247, 250, 253]),
                    3: s.ode(3, (278, 279), [281, 284, 287]),
                    4: s.ode(4, (323, 325), [327, 330, 333, 336]),
                    5: s.ode(5, (355, 357), [360, 363, 365]),
                    6: s.ode(6, (385, 386), [388, 390, 393]),
                    7: s.ode(7, (420, 422), [425, 428, 431]),
                    8: s.ode(8, (452, 454), [457, 460, 463]),
                    9: s.ode(9, (486, 488), [491, 495, 499]),
                }}
    canon_eu = {'title': s.raw(255, 256), 'composer': 'Theophanes', 'tone': 2,
                'acrostic': 'In songs I eminently hymn the great glory of Eugenia',
                'odes': {
                    1: s.ode(1, (257, 259), [262, 265, 268, 271, 275]),
                    3: s.ode(3, (289, 292), [296, 299, 302, 305]),
                    4: s.ode(4, (338, 340), [342, 344, 346, 349, 352]),
                    5: s.ode(5, (367, 369), [373, 376, 379, 382]),
                    6: s.ode(6, (395, 396), [398, 400, 402, 405]),
                    7: s.ode(7, (433, 435), [439, 442, 445, 449]),
                    8: s.ode(8, (465, 467), [470, 473, 476, 479, 482]),
                    9: s.ode(9, (501, 503), [506, 509, 512, 515, 519]),
                }}
    assert 'In songs I eminently hymn the' in s.raw(255, 256)

    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'sessional_1', 'sessional_2',
                  'canon_rubric', 'canons', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer'],
        'god_is_lord_rubric': r(218, 218, 'God is the Lord rubric'),
        # Printed "(Thrice)".
        'troparia': [
            t(219, 223, 'Troparion of the forefeast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(218).rstrip(':')),
        ],
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(226, 229, 'Sessional 1', sl=224, sm=225, label='plain', saint=FE),
            t(230, 230, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(232, 235, 'Sessional 2', sl=231, label='plain', saint=FE),
            t(236, 236, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'canon_rubric': r(237, 238, 'Canon rubric'),
        'canons': [canon_fe, canon_eu],
        # After Ode III only sessional hymns; the one kontakion, of the forefeast, after Ode VI.
        'sessional_ode3': [
            t(308, 313, 'Ode III sessional', sl=306, sm=307, label='plain', saint=EU),
            t(315, 320, 'Ode III sessional, of the forefeast', sl=314, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(409, 411, 'Kontakion of the forefeast (after Ode VI)', sl=407, sm=408, label='plain', saint=FE),
            t(412, 417, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'exapostilarion': t(523, 527, 'Exapostilarion of the forefeast', sl=521, sm=522, label='plain', saint=FE),
        'exapostilarion_closer': t(529, 533, 'Another Exapostilarion', sl=528, type='of_the_feast', saint=FE,
                                   label=['glory', 'both_now', 'of_the_feast']),
        'praises_rubric': r(534, 534, 'Praises rubric'),
        'praises': s.seq(536, [539, 544, 549, 553], 'Praises', sm=535, label='plain', first={'tone': 4}, saint=FE),
        # "in the same melody": Tone IV.
        'praises_glory': t(555, 558, 'Praises Glory', sl=554, saint=FE, tone=4),
        'praises_closer': t(562, 566, 'Praises Both now', sl=560, sm=561, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(567, 567, 'Matins Aposticha rubric'),
        'aposticha': [
            t(569, 570, 'Matins Aposticha 1', sm=568, label='plain', tone=2, saint=FE),
            t(571, 572, 'Matins Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(573, 574, 'Matins Aposticha 2', sm=568, label='plain', saint=FE),
            t(575, 576, 'Matins Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(577, 578, 'Matins Aposticha 3', sm=568, label='plain', saint=FE),
        ],
        # "in the same melody": Tone II.
        'aposticha_closer': t(580, 581, 'Matins Aposticha Glory, Both now', sl=579, type='of_the_feast', saint=FE,
                              tone=2, label=['glory', 'both_now', 'of_the_feast']),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        'name': 'the holy Venerable-martyr Eugenia',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'six_stichera',
        'fekula_section': '2G1',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE EVE OF THE NATIVITY: the forefeast with the Venerable-martyr Eugenia. One entry, items tagged '
                 'with `saint`. ODS vol. III has three entries for 24 December (ods3-1224-mon-fri p83, -sat p85, '
                 '-sun p81); none states a rank. Rank word by the 1.1 waterfall and Bill\'s ruling of 14 Nov 2026 (3 '
                 '+ 3 stichera, no doxology: `six_stichera`), section 2G1; the ORDER of the day is vol. III\'s, not '
                 'the general rule\'s. This file prints Vespers, Compline and Matins and NO Liturgy: on a weekday the '
                 'Liturgy of the Eve is joined to the Vespers of the feast (file 12-25), and the Royal Hours (file '
                 '12-24A) are left out of the capture by Bill\'s ruling of 24 Dec 2026. The troparion of the '
                 'forefeast here is the Eve\'s own, "Once Mary", and no troparion or kontakion of the martyr is '
                 'printed. AT COMPLINE a full canon of the forefeast in Tone VI (acrostic "I hymn today the great '
                 'Sabbath"), "with 6 Troparia, each Irmos being chanted twice", the kontakion of the forefeast '
                 'after Ode VI; stored in `compline`; no service of the tool uses Compline. Matins: God is the '
                 'Lord, the troparion "(Thrice)"; each Psalter sessional followed by "the foregoing is repeated"; '
                 'two canons in Tone II, the forefeast\'s by Joseph "with 8 Troparia" and the martyr\'s by '
                 'Theophanes "with 4", on the same irmoi; the kontakion and ikos of the forefeast after Ode VI; '
                 'stichera on the Praises and an aposticha.'),
        'vespers': vespers, 'compline': compline, 'matins': matins,
    }
    return s, entry, ['identity', 'vespers', 'compline', 'matins']
