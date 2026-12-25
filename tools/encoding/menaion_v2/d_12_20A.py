# 12-20A.pdf — THE 20th DAY OF DECEMBER AND THE 19th DAY OF OCTOBER: COMMEMORATION OF
# OUR HOLY AND RIGHTEOUS FATHER JOHN OF KRONSTADT (20 pages). Second file of 20
# December (c1). The service as printed is "celebrated on the 20th December in
# conjunction with the Forefeast of the Nativity": items are tagged `saint` (the
# forefeast, or the righteous one). Little Vespers; Great Vespers with three lessons,
# a Litiya; Polyeleos with a Magnification; two canons (the forefeast's and the
# saint's), interleaved in print, stored whole; Great Doxology. Boundaries read off
# the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, JO = 'forefeast', 'John of Kronstadt'

def build():
    s = Src('12-20A')
    t, r = s.t, s.r
    s.mark(11, 76, 281, 699)
    # The ODE I heading is printed doubled: "OODDEE II".
    assert s.raw(348) == 'OODDEE II', s.raw(348)
    s.mark(348, 380, 435, 467, 493, 534, 567, 600)
    fe_labels = [349, 381, 436, 468, 494, 535, 568, 601]
    jo_labels = [363, 394, 452, 480, 506, 550, 581, 614]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    for n in jo_labels:
        assert s.raw(n) == 'Canon of the righteous one', (n, s.raw(n))
    s.mark(*fe_labels, *jo_labels)

    assert same(t(56, 63, 'a'), t(259, 266, 'b'), t(726, 733, 'c')), 'troparion of the righteous one: sites diverge'
    assert same(t(65, 67, 'a'), t(268, 270, 'b'), t(735, 737, 'c')), 'alternate troparion: sites diverge'
    assert same(t(69, 73, 'a'), t(275, 279, 'b'), t(720, 724, 'c')), 'troparion of the forefeast: sites diverge'
    assert same(t(523, 526, 'a'), t(740, 743, 'b')), 'kontakion of the righteous one: sites diverge'
    assert same(t(411, 413, 'a'), t(745, 747, 'b')), 'kontakion of the forefeast: sites diverge'

    ALT = 'Or this Troparion, in Tone IV'
    little_vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia', 'troparion_alternate_rubric',
                  'troparion_alternate', 'closing_rubric'],
        # "4 Stichera of the righteous one, in Tone II:" three are printed, the first Twice.
        'lic_rubric': r(12, 12, 'Little Vespers LIC rubric'),
        'lic': s.seq(13, [16, 20, 24], 'Little Vespers LIC', first={'tone': 2}, saint=JO),
        'lic_glory': t(26, 28, 'Little Vespers LIC Glory', sl=25, saint=JO),
        'lic_closer': t(30, 31, 'Little Vespers LIC Both now, of the forefeast', sl=29, type='of_the_feast', saint=FE),
        # "On the Aposticha, these Stichera of the righteous one, in Tone IV:"
        'aposticha_rubric': r(32, 32, 'Little Vespers Aposticha rubric'),
        'aposticha': [
            t(33, 35, 'Little Vespers Aposticha 1', label='plain', tone=4, saint=JO),
            t(36, 37, 'Little Vespers Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(38, 40, 'Little Vespers Aposticha 2', label='plain', saint=JO),
            t(42, 42, 'Little Vespers Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(43, 45, 'Little Vespers Aposticha 3', label='plain', saint=JO),
        ],
        'aposticha_glory': t(47, 49, 'Little Vespers Aposticha Glory', sl=46, saint=JO),
        'aposticha_closer': t(51, 54, 'Little Vespers Aposticha Both now, of the forefeast', sl=50,
                              type='of_the_feast', saint=FE),
        'troparia': [
            t(56, 63, 'Troparion of the righteous one', sl=55, label='plain', saint=JO),
            t(69, 73, 'Troparion of the forefeast', sl=68, label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
        'troparion_alternate_rubric': r(64, 64, 'Or this Troparion rubric'),
        'troparion_alternate': t(65, 67, 'Or this Troparion', sourceLabel=ALT, tone=4, saint=JO),
        'closing_rubric': r(74, 74, 'Litany and Dismissal'),
    }

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'readings',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer',
                  'troparia', 'troparion_alternate_rubric', 'troparion_alternate',
                  'virgin_theotokos_rubric', 'no_vigil_rubric'],
        'rubric': r(77, 77, 'Blessed is the man'),
        # The rubric gives two counts: with St. Ignatius, 10 (3 of the forefeast, 3 of the
        # hierarch, 4 of the righteous one); without him, 8 (3 and 5). Three of the
        # forefeast and five of the righteous one are printed.
        'lic_rubric': r(78, 82, 'LIC rubric'),
        'lic': s.seq(84, [89, 96, 102], 'LIC', sl=83, label='plain', first={'tone': 1}, saint=FE) + [
            t(105, 110, 'LIC 4', sl=103, sm=104, label='plain', saint=JO),
            t(111, 116, 'LIC 5', sm=104, label='plain', saint=JO),
            t(118, 124, 'LIC 6', sm=104, label='plain', saint=JO),
            t(125, 130, 'LIC 7', sm=104, label='plain', saint=JO),
            t(131, 136, 'LIC 8', sm=104, label='plain', saint=JO),
        ],
        'lic_glory': t(138, 148, 'LIC Glory', sl=137, saint=JO),
        'lic_closer': t(150, 154, 'LIC Both now, of the forefeast', sl=149, type='of_the_feast', saint=FE),
        'entrance_rubric': r(155, 155, 'Entrance. Prokeimenon of the day. Three Lessons'),
        'readings': [
            s.reading(157, 169, 'Lesson 1', 'THE READING FROM THE WISDOM OF SOLOMON', '(3, 1-9).',
                      {'book': 'Wisdom of Solomon', 'chapter': 3, 'verses': '1-9'}),
            s.reading_id(170, 186, 'Lesson 2', {'book': 'Wisdom of Solomon', 'chapter': 5, 'verses': '5:15-6:3'},
                'No reference printed. Opens "The righteous live for evermore", closes "sovereignty from the Most '
                'High": Wisdom 5:15-6:3. Identified by first and last words; confirm against the page.'),
            s.reading_id(187, 199, 'Lesson 3', {'book': 'Wisdom of Solomon', 'chapter': 4, 'verses': '7-15'},
                'No reference printed. Opens "Though the righteous be prevented with death", closes "unto His chosen": '
                'Wisdom 4:7-15. Identified by first and last words; confirm against the page.'),
        ],
        # "At the Litiya, the Sticheron of the temple, and these of the righteous one, in Tone II:"
        # the three are the Little Vespers stichera again.
        'litiya_rubric': r(200, 200, 'Litiya rubric'),
        'litiya': s.seq(201, [204, 208, 212], 'Litiya', label='plain', first={'tone': 2}, saint=JO),
        'litiya_glory': t(214, 219, 'Litiya Glory', sl=213, saint=JO),
        'litiya_closer': t(221, 224, 'Litiya Both now, of the forefeast', sl=220, type='of_the_feast', saint=FE),
        # "On the Aposticha: Stichera of the forefeast, in Tone II:"
        'aposticha_rubric': r(225, 225, 'Aposticha rubric'),
        'aposticha': [
            t(226, 230, 'Aposticha 1', label='plain', tone=2, saint=FE),
            t(231, 232, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(234, 236, 'Aposticha 2', label='plain', saint=FE),
            t(237, 238, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(239, 242, 'Aposticha 3', pre='The composition of Andrew Pyrrhus: ', composer='Andrew Pyrrhus',
              label='plain', saint=FE),
        ],
        'aposticha_glory': t(244, 249, 'Aposticha Glory', sl=243, saint=JO),
        'aposticha_closer': t(251, 257, 'Aposticha Both now, of the forefeast', sl=250, type='of_the_feast', saint=FE),
        'troparia': [
            t(259, 266, 'Troparion of the righteous one', sl=258, label='plain', saint=JO),
            t(275, 279, 'Troparion of the forefeast (no vigil)', sl=274, label=['glory', 'both_now', 'of_the_feast'],
              saint=FE),
        ],
        'troparion_alternate_rubric': r(267, 267, 'Or this Troparion rubric'),
        'troparion_alternate': t(268, 270, 'Or this Troparion', sourceLabel=ALT, tone=4, saint=JO),
        'virgin_theotokos_rubric': r(271, 271, 'If there be a vigil: Twice, and Virgin Theotokos rejoice'),
        'no_vigil_rubric': r(273, 273, 'If there be not a vigil'),
    }
    mr, mt = s.split_inline(302, 304, 'magnification rubric', 'Magnification')
    canon_fe = {'title': s.raw(349), 'tone': 1,   # no tone is printed here; 12-20.pdf gives this canon as Tone I
                'odes': {
                    1: s.ode(1, (350, 352), [355, 358, 362]),
                    3: s.ode(3, (382, 384), [387, 390, 393]),
                    4: s.ode(4, (437, 440), [443, 447, 451]),
                    5: s.ode(5, (469, 471), [474, 476, 479]),
                    6: s.ode(6, (495, 497), [499, 502, 505]),
                    7: s.ode(7, (536, 539), [542, 545, 548]),
                    8: s.ode(8, (569, 571), [574, 577, 580]),
                    9: s.ode(9, (602, 604), [607, 610, 613]),
                }}
    canon_jo = {'title': s.raw(363), 'tone': 4,
                'acrostic': 'My life is in Christ, to Whom I chant throughout all ages',
                'odes': {
                    1: s.ode(1, (364, 366), [369, 372, 375, 378]),
                    3: s.ode(3, (395, 396), [399, 401, 405, 408]),
                    4: s.ode(4, (453, 455), [458, 460, 463, 466]),
                    5: s.ode(5, (481, 482), [484, 486, 489, 492]),
                    6: s.ode(6, (507, 509), [513, 515, 518, 521]),
                    7: s.ode(7, (551, 553), [556, 559, 562, 566]),
                    8: s.ode(8, (582, 584), [587, 590, 595, 599]),
                    9: s.ode(9, (615, 617), [620, 623, 626, 631]),
                }}
    # The katavasia is named once, after Ode I, and not printed.
    canon_jo['odes'][1]['katavasia_rubric'] = r(379, 379, 'Katavasia: Christ is born')

    matins = {
        'order': ['sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel', 'psalm50_sticheron',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer', 'great_doxology_rubric'],
        'sessional_1': [
            t(283, 286, 'Sessional 1', sl=282, label='plain', saint=JO),
            t(288, 291, 'Sessional 1, of the forefeast', sl=287, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'sessional_2': [
            t(293, 296, 'Sessional 2', sl=292, label='plain', saint=JO),
            # Printed "Glory ..., Both now ..., in Tone IV:" with no type; its matter is the forefeast.
            t(298, 301, 'Sessional 2, at Glory, Both now', sl=297, label=['glory', 'both_now'], saint=FE),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(305, 305, 'Selected Psalm'),
        'megalynarion_verse': t(306, 307, 'Selected Psalm verse', pre='A: ', label='refrain'),
        'megalynarion_closing_rubric': r(308, 308, 'after the selected verses'),
        'sessional_polyeleos': [
            t(310, 313, 'Polyeleos sessional', sl=309, label='plain', saint=JO),
            t(315, 318, 'Polyeleos sessional, of the forefeast', sl=314, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'anabathmoi_rubric': r(319, 319, 'Song of Ascents rubric'),
        'prokeimenon': t(321, 322, 'Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': t(323, 324, 'Prokeimenon verse', pre='Verse: ', label='refrain'),
        'gospel_rubric': r(325, 325, 'Let every breath'),
        'gospel': s.reading(326, 337, 'Matins Gospel', 'THE GOSPEL ACCORDING TO ST. LUKE', '(6:17-23)',
                            {'book': 'Luke', 'chapter': 6, 'verses': '17-23'}),
        'psalm50_sticheron': t(339, 344, 'After Psalm 50 sticheron', sl=338, saint=JO),
        'canon_rubric': r(345, 347, 'Canon rubric'),
        'canons': [canon_fe, canon_jo],
        # After Ode III the kontakion and ikos of the forefeast, then the sessional hymns;
        # after Ode VI the kontakion and ikos of the righteous one.
        'kontakia_ode3': [
            t(411, 413, 'Kontakion of the forefeast (after Ode III)', sl=409, sm=410, label='plain', saint=FE),
            t(414, 419, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(421, 424, 'Ode III sessional', sl=420, label='plain', saint=JO),
            t(426, 433, 'Ode III sessional, of the forefeast', sl=425, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(523, 526, 'Kontakion of the righteous one (after Ode VI)', sl=522, label='plain', saint=JO),
            t(527, 533, 'Ikos of the righteous one', pre='Ikos: ', label='plain', saint=JO),
        ],
        'exapostilarion': t(633, 636, 'Exapostilarion of the righteous one', sl=632, label='plain', saint=JO),
        'exapostilarion_closer': t(638, 640, 'Exapostilarion of the forefeast', sl=637, type='of_the_feast', saint=FE),
        # "We chant 8 Stichera: the following 4 of the forefeast, and 4 of the righteous one,
        # with the additional stichoi as given ..."
        'praises_rubric': r(641, 643, 'Praises rubric'),
        'praises': s.seq(646, [649, 653, 657, 661], 'Praises (forefeast)', sl=644, label='plain',
                         first={'tone': 6, 'composer': 'Romanus the Melodist'}, saint=FE) + [
            t(664, 668, 'Praises 5', sl=662, sm=663, saint=JO),
            t(670, 671, 'Praises verse 1', pre='Verse: ', label='refrain'),
            t(672, 676, 'Praises 6', sm=663, label='plain', saint=JO),
            t(677, 677, 'Praises verse 2', pre='Verse: ', label='refrain'),
            t(678, 681, 'Praises 7', sm=663, label='plain', saint=JO),
        ],
        'praises_glory': t(683, 688, 'Praises Glory', sl=682, saint=JO),
        'praises_closer': t(690, 696, 'Praises Both now, of the forefeast', sl=689, type='of_the_feast', saint=FE),
        'great_doxology_rubric': r(697, 697, 'Great Doxology and Dismissal'),
    }
    s.mark(645)

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'troparion_alternate_rubric', 'troparion_alternate',
                  'kontakia', 'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(700, 701, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 702, 704), ('t', 705, 707), ('t', 708, 710), ('t', 711, 712), ('t', 713, 715),
                             ('theot', 716, 718)], 'Beatitude'),
        'troparia': [
            t(720, 724, 'Troparion of the forefeast at Liturgy', sl=719, label='plain', saint=FE),
            t(726, 733, 'Troparion of the righteous one at Liturgy', sl=725, label='plain', saint=JO),
        ],
        'troparion_alternate_rubric': r(734, 734, 'Or this Troparion rubric (Liturgy)'),
        'troparion_alternate': t(735, 737, 'Or this Troparion (Liturgy)', sourceLabel=ALT, tone=4, saint=JO),
        'kontakia': [
            t(740, 743, 'Kontakion of the righteous one at Liturgy', sl=739, label='plain', saint=JO),
            t(745, 747, 'Kontakion of the forefeast at Liturgy', sl=744, label='plain', saint=FE),
        ],
        # Printed "Prokeimenon:" with no tone.
        'prokeimenon': t(748, 749, 'Liturgy Prokeimenon', pre='Prokeimenon: '),
        'prokeimenon_verse': t(750, 750, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(751, 757, 'Epistle', 'THE FIRST EPISTLE GENERAL OF JOHN', '(4:7-11)',
                             {'book': '1 John', 'chapter': 4, 'verses': '7-11'}),
        'alleluia': t(758, 759, 'Alleluia', pre='Alleluia, in Tone IV: '),
        'alleluia_verse': t(760, 761, 'Alleluia verse', pre='Verse: ', label='refrain'),
        'gospel': s.reading(762, 771, 'Gospel', 'THE GOSPEL ACCORDING TO ST. LUKE', '(6:31-36)',
                            {'book': 'Luke', 'chapter': 6, 'verses': '31-36'}),
        'communion_verse': t(772, 773, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        # Hand-entered: how the dismissal names the day's saint. From the title lines.
        'name': 'our holy and righteous father John of Kronstadt',
        'title': s.node(s.raw(3, 5), 3, 'title', sourceLabel=s.raw(2)),
        'preface_rubric': r(6, 10, 'Note on the service as here given'),
        'rank': 'vigil',
        'fekula_section': '2G2',
        'oca_primary': False,
        'source_file': s.file,
        'note': ('Second file of 20 December, a separate service (Bill, 15 Nov 2026, on the lettered files); the page '
                 'is headed for 20 December "and the 19th day of the month of October" as well. Its own note (p1): '
                 'the service as given "is based on its being celebrated on the 20th December in conjunction with the '
                 'Forefeast of the Nativity"; for the other combinations, "with St. Ignatius in December" or on a '
                 'Sunday, "the Typicon should be consulted"; and the translation "does not agree with the OCA Service '
                 'for St. John", though it does for the forefeast. Rank by the encoding_rule_v2.md 1.1 waterfall, '
                 'step 2: a LITTLE VESPERS is printed, so Vigil; in the forefeast, Fekula 2G2. ODS vol. III has no '
                 'fixed 12-20 entry for him (its 20 to 23 December entries are the movable Sunday before the '
                 'Nativity; not read). Which service of the day a parish keeps is Q-0002. Lord I have cried: the '
                 'rubric gives two counts, 10 with St. Ignatius and 8 without; three stichera of the forefeast and '
                 'five of the righteous one are printed. Three lessons (the first with its reference, the others '
                 'identified). The Litiya stichera are the Little Vespers stichera again. TWO troparia of the saint '
                 '("Or this Troparion"), and the troparion of the forefeast. Matins: no God is the Lord rubric; two '
                 'canons, the forefeast\'s "with 6 Troparia, including the Irmos" (two and a Theotokion printed; no '
                 'tone is printed here, 12-20.pdf gives it as Tone I) and the righteous one\'s "with 8"; the '
                 'kontakion and ikos of the forefeast after Ode III, of the righteous one after Ode VI; on the '
                 'Praises four stichera of the forefeast by Romanus and three of the righteous one (the first Twice) '
                 'with two verses; Great Doxology. The ODE I heading is printed doubled. At Liturgy the rubric '
                 'appoints 8 Beatitude troparia; two of the forefeast, each Twice, and three with a Theotokion from '
                 'Ode VI of the saint\'s canon are printed; the prokeimenon is printed without a tone.'),
        'little_vespers': little_vespers, 'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'little_vespers', 'great_vespers', 'matins', 'liturgy']
