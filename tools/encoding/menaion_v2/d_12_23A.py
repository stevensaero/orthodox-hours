# 12-23A.pdf — COMMEMORATION OF SAINT NAHUM, EQUAL OF THE APOSTLES & WONDER-WORKER OF
# OKHRID. A lettered file: a separate service of 23 December (Bill's ruling, 15 Nov 2026).
# The title does not name the forefeast; the service is in the forefeast throughout. Items
# tagged `saint`. Little Vespers; Great Vespers with three lessons, a Litiya and the
# blessing of the loaves; Polyeleos with a Magnification; THREE canons (the forefeast's
# and two of the venerable one), interleaved in print, stored whole; Great Doxology.
# Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src, same

FE, NA = 'forefeast', 'Nahum of Okhrid'

def build():
    s = Src('12-23A')
    t, r = s.t, s.r
    s.mark(5, 74, 258, 868)
    s.mark(342, 396, 482, 531, 575, 628, 671, 733)
    fe_labels = [397, 483, 532, 576, 629, 672, 734]
    c1_labels = [410, 496, 545, 587, 640, 693, 751]
    c2_labels = [428, 514, 559, 602, 659, 709, 772]
    for n in fe_labels:
        assert s.raw(n) == 'Canon of the forefeast', (n, s.raw(n))
    for n in c1_labels:
        assert s.raw(n) == 'Canon I of the venerable one', (n, s.raw(n))
    for n in c2_labels:
        assert s.raw(n) == 'Canon II of the venerable one', (n, s.raw(n))
    s.mark(*fe_labels, *c1_labels, *c2_labels)
    s.mark(343, 344, 357, 358, 376, 377)
    # p1: the Spec. Mel. line of the Little Vespers aposticha ends ' ,' for ':'. Read by hand.
    assert s.raw(33) == 'Spec. Mel.: “O all-praised martyrs ...” ,', s.raw(33)
    s.mark(33)
    SM33 = 'O all-praised martyrs ...'

    na_sites = [t(63, 66, 'a'), t(247, 250, 'b'), t(266, 269, 'c'), t(856, 859, 'd'), t(899, 902, 'e')]
    fe_sites = [t(68, 72, 'a'), t(252, 256, 'b'), t(260, 264, 'c'), t(861, 865, 'd'), t(893, 897, 'e')]
    for x in na_sites + fe_sites:
        x.pop('repeat', None)
    assert same(*na_sites), 'troparion of the venerable one: sites diverge'
    assert same(*fe_sites), 'troparion of the forefeast: sites diverge'
    assert same(t(618, 621, 'a'), t(905, 908, 'b')), 'kontakion of the venerable one: sites diverge'

    little_vespers = {
        'order': ['lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'aposticha_rubric', 'aposticha',
                  'aposticha_glory', 'aposticha_closer', 'troparia'],
        # "4 Stichera of the holy hierarch, in Tone I:" three printed, the first Twice.
        'lic_rubric': r(6, 6, 'Little Vespers LIC rubric'),
        'lic': s.seq(8, [11, 15, 19], 'Little Vespers LIC', sm=7, first={'tone': 1}, saint=NA),
        'lic_glory': t(21, 25, 'Little Vespers LIC Glory', sl=20, saint=NA),
        'lic_closer': t(27, 31, 'Little Vespers LIC Both now, of the forefeast', sl=26, type='of_the_feast', saint=FE),
        'aposticha_rubric': r(32, 32, 'Little Vespers Aposticha rubric'),
        'aposticha': [
            t(34, 37, 'Little Vespers Aposticha 1', spec_mel=SM33, label='plain', tone=1, saint=FE),
            t(38, 39, 'Little Vespers Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(41, 44, 'Little Vespers Aposticha 2', spec_mel=SM33, label='plain', saint=FE),
            t(45, 46, 'Little Vespers Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(47, 50, 'Little Vespers Aposticha 3', spec_mel=SM33, label='plain', saint=FE),
        ],
        'aposticha_glory': t(52, 55, 'Little Vespers Aposticha Glory', sl=51, saint=NA),
        # "in the same tone": Tone IV.
        'aposticha_closer': t(57, 61, 'Little Vespers Aposticha Both now', sl=56, type='of_the_feast', saint=FE, tone=4),
        'troparia': [
            t(63, 66, 'Troparion of the holy hierarch', sl=62, label='plain', saint=NA),
            # "in the same tone": Tone IV.
            t(68, 72, 'Troparion of the forefeast', sl=67, label=['glory', 'both_now', 'of_the_feast'], saint=FE, tone=4),
        ],
    }

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_glory', 'lic_closer', 'entrance_rubric', 'readings',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer',
                  'troparion_rubric', 'troparia'],
        'rubric': r(75, 75, 'Blessed is the man'),
        # "8 Stichera: 3 of the forefeast, in Tone IV:" then "And 5 Stichera of the venerable
        # one, in Tone II:" (three printed, the first two Twice).
        'lic_rubric': r(76, 76, 'LIC rubric'),
        'lic': s.seq(78, [81, 86, 90], 'LIC', sm=77, label='plain', first={'tone': 4}, saint=FE) + [
            t(93, 98, 'LIC 4', sl=91, sm=92, saint=NA),
            t(99, 103, 'LIC 5', sm=92, saint=NA),
            t(104, 107, 'LIC 6', sm=92, label='plain', saint=NA),
        ],
        'lic_glory': t(109, 111, 'LIC Glory', sl=108, saint=NA),
        'lic_closer': t(114, 119, 'LIC Both now', sl=113, type='of_the_feast', saint=FE),
        'entrance_rubric': r(120, 120, 'Entrance. Prokeimenon of the day. Three lessons'),
        'readings': [
            s.reading_id(121, 133, 'Lesson 1', {'book': 'Wisdom of Solomon', 'chapter': 3, 'verses': '1-9'},
                'No reference printed. Opens "The souls of the righteous are in the hand of God", closes "for His '
                'elect": Wisdom 3:1-9. Identified by first and last words; confirm against the page.'),
            s.reading_id(134, 150, 'Lesson 2', {'book': 'Wisdom of Solomon', 'chapter': 5, 'verses': '5:15-6:3'},
                'No reference printed. Opens "The righteous live for evermore", closes "the Most High": Wisdom '
                '5:15-6:3. Identified by first and last words; confirm against the page.'),
            s.reading_id(152, 163, 'Lesson 3', {'book': 'Wisdom of Solomon', 'chapter': 4, 'verses': '7-15'},
                'No reference printed. Opens "Though the righteous be prevented with death", closes "unto His chosen": '
                'Wisdom 4:7-15. Identified by first and last words; confirm against the page.'),
        ],
        # "At Litiya, the Sticheron of the temple, and these Stichera:" seven, in three tones.
        'litiya_rubric': r(164, 164, 'Litiya rubric'),
        'litiya': [
            t(165, 168, 'Litiya 1', pre='The composition of Parthenius of Leucium, in Tone II: ', tone=2,
              composer='Parthenius of Leucium', label='plain', saint=NA),
            t(169, 172, 'Litiya 2', label='plain', saint=NA),
            t(173, 177, 'Litiya 3', pre='In Tone IV: ', tone=4, label='plain', saint=NA),
            t(178, 181, 'Litiya 4', label='plain', saint=NA),
            t(182, 186, 'Litiya 5', label='plain', saint=NA),
            t(187, 190, 'Litiya 6', pre='In Tone VI: ', tone=6, label='plain', saint=NA),
            t(192, 196, 'Litiya 7', label='plain', saint=NA),
        ],
        'litiya_glory': t(198, 202, 'Litiya Glory', sl=197, saint=NA),
        # "in the same tone": Tone V.
        'litiya_closer': t(204, 208, 'Litiya Both now, of the forefeast', sl=203, type='of_the_feast', saint=FE, tone=5),
        'aposticha_rubric': r(209, 209, 'Aposticha rubric'),
        'aposticha': [
            t(211, 216, 'Aposticha 1', sm=210, label='plain', tone=5, saint=NA),
            t(217, 217, 'Aposticha verse 1', pre='Verse: ', label='refrain'),
            t(218, 223, 'Aposticha 2', sm=210, label='plain', saint=NA),
            t(224, 224, 'Aposticha verse 2', pre='Verse: ', label='refrain'),
            t(225, 230, 'Aposticha 3', sm=210, label='plain', saint=NA),
        ],
        'aposticha_glory': t(233, 239, 'Aposticha Glory', sl=232, saint=NA),
        # "in the same tone": Tone VIII.
        'aposticha_closer': t(241, 245, 'Aposticha Both now, of the forefeast', sl=240, type='of_the_feast', saint=FE, tone=8),
        # "After the Blessing of the loaves, the Troparion of the venerable one, in Tone IV:"
        # is the rubric and the label of the first troparion.
        'troparion_rubric': r(246, 246, 'After the blessing of the loaves'),
        'troparia': [
            t(247, 250, 'Troparion of the venerable one', saint=NA, tone=4, sourceLabel=s.raw(246).rstrip(':')),
            # "in the same tone": Tone IV. Printed "(Once)".
            t(252, 256, 'Troparion of the forefeast', sl=251, label='of_the_feast', saint=FE, tone=4),
        ],
    }

    mr, mt = s.split_inline(299, 301, 'magnification rubric', 'Magnification')
    canon_fe = {'title': s.raw(343, 344), 'composer': 'Joseph', 'tone': 6, 'acrostic': 'the (Greek) alphabet',
                'odes': {
                    1: s.ode(1, (345, 348), [351, 353, 356]),
                    3: s.ode(3, (398, 400), [403, 406, 409]),
                    4: s.ode(4, (484, 486), [488, 491, 495]),
                    5: s.ode(5, (533, 536), [538, 541, 544]),
                    6: s.ode(6, (577, 579), [581, 584, 586]),
                    7: s.ode(7, (630, 632), [635, 637, 639]),
                    8: s.ode(8, (673, 677), [682, 687, 692]),
                    9: s.ode(9, (735, 738), [742, 746, 750]),
                }}
    canon1 = {'title': s.raw(357, 358), 'tone': 1,
              'acrostic': 'I, Constantine, archpastor of Bulgaria, do praise Nahum, the latter acquisition of God',
              'odes': {
                  1: s.ode(1, (359, 361), [363, 366, 368, 371, 374]),
                  3: s.ode(3, (411, 413), [418, 421, 424, 427]),
                  4: s.ode(4, (497, 500), [503, 506, 509, 513]),
                  5: s.ode(5, (546, 548), [551, 554, 556, 558]),
                  6: s.ode(6, (588, 590), [593, 595, 598, 601]),
                  7: s.ode(7, (641, 644), [648, 652, 655, 658]),
                  8: s.ode(8, (694, 696), [699, 702, 705, 708]),
                  9: s.ode(9, (752, 755), [758, 761, 765, 768, 771]),
              }}
    canon2 = {'title': s.raw(376, 377), 'tone': 4,
              'odes': {
                  1: s.ode(1, (378, 380), [383, 386, 389, 392, 395]),
                  3: s.ode(3, (429, 431), [433, 436, 439, 442, 445]),
                  4: s.ode(4, (515, 517), [520, 523, 526, 529]),
                  5: s.ode(5, (560, 562), [565, 568, 572, 574]),
                  6: s.ode(6, (603, 605), [607, 610, 612, 615]),
                  7: s.ode(7, (660, 661), [664, 667, 670]),
                  8: s.ode(8, (710, 713), [716, 720, 723, 728, 732]),
                  9: s.ode(9, (773, 776), [779, 783, 787, 791, 795]),
              }}

    # p23: the rubric after the Praises is printed "Greed Doxology".
    assert s.raw(854) == 'Greed Doxology. Troparia:', s.raw(854)
    matins = {
        'order': ['god_is_lord_rubric', 'troparia', 'troparia_closing_rubric', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel', 'psalm50_sticheron',
                  'canon_rubric', 'canons', 'kontakia_ode3', 'sessional_ode3', 'kontakia_ode6',
                  'exapostilarion', 'exapostilarion_glory', 'exapostilarion_closer',
                  'praises_rubric', 'praises', 'praises_glory', 'praises_closer', 'great_doxology_rubric',
                  'dismissal_troparia', 'closing_rubric'],
        'god_is_lord_rubric': r(259, 259, 'God is the Lord rubric'),
        'troparia': [
            t(260, 264, 'Troparion of the forefeast at God is the Lord', label='of_the_feast', saint=FE, tone=4,
              sourceLabel=s.raw(259).rstrip(':')),
            t(266, 269, 'Troparion of the venerable one at God is the Lord', sl=265, label='glory', saint=NA),
        ],
        'troparia_closing_rubric': r(270, 270, 'Both now, that of the forefeast (Once)'),
        'sessional_1': [
            t(273, 276, 'Sessional 1', sl=271, sm=272, label='plain', saint=NA),
            # "in the same tone": Tone III.
            t(279, 282, 'Sessional 1, of the forefeast', sl=277, sm=278, type='of_the_feast', saint=FE, tone=3,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'sessional_2': [
            t(285, 288, 'Sessional 2', sl=283, sm=284, label='plain', saint=NA),
            t(291, 297, 'Sessional 2, of the forefeast', sl=289, sm=290, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(302, 302, 'Selected Psalm verse'),
        'megalynarion_verse': t(303, 304, 'Selected Psalm verse', pre='A: ', label='refrain'),
        'megalynarion_closing_rubric': r(305, 305, 'after the selected verses'),
        'sessional_polyeleos': [
            t(308, 312, 'Polyeleos sessional', sl=306, sm=307, label='plain', saint=NA),
            t(315, 321, 'Polyeleos sessional, of the forefeast', sl=313, sm=314, type='of_the_feast', saint=FE,
              label=['glory', 'both_now', 'of_the_feast']),
        ],
        'anabathmoi_rubric': r(322, 322, 'Song of Ascents rubric'),
        'prokeimenon': t(323, 324, 'Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': t(325, 326, 'Prokeimenon verse', pre='Verse: ', label='refrain'),
        'gospel_rubric': r(327, 327, 'Let every breath'),
        'gospel': s.reading(328, 334, 'Matins Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§ 43 (MT. 11: 27-30)',
                            {'book': 'Matthew', 'chapter': 11, 'verses': '27-30', 'pericope_number': 43}),
        'psalm50_sticheron': t(337, 339, 'After Psalm 50 sticheron', sl=336, saint=NA),
        'canon_rubric': r(340, 341, 'Canon rubric'),
        'canons': [canon_fe, canon1, canon2],
        'kontakia_ode3': [
            t(448, 451, 'Kontakion of the forefeast (after Ode III)', sl=446, sm=447, label='plain', saint=FE),
            t(453, 458, 'Ikos of the forefeast', pre='Ikos: ', label='plain', saint=FE),
        ],
        'sessional_ode3': [
            t(461, 467, 'Ode III sessional', sl=459, sm=460, label='plain', saint=NA),
            t(470, 475, 'Ode III sessional, another, at Glory', sl=468, sm=469, label='glory', saint=NA),
            t(478, 481, 'Ode III sessional, of the forefeast', sl=476, sm=477, type='of_the_feast', saint=FE,
              label=['both_now', 'of_the_feast']),
        ],
        'kontakia_ode6': [
            t(618, 621, 'Kontakion of the venerable one (after Ode VI)', sl=616, sm=617, label='plain', saint=NA),
            t(622, 627, 'Ikos of the venerable one', pre='Ikos: ', label='plain', saint=NA),
        ],
        'exapostilarion': t(798, 800, 'Exapostilarion of the venerable one', sl=796, sm=797, label='plain', saint=NA),
        'exapostilarion_glory': t(803, 804, 'Another Exapostilarion, at Glory', sl=802, saint=NA),
        'exapostilarion_closer': t(806, 808, 'Exapostilarion of the forefeast, at Both now', sl=805,
                                   type='of_the_feast', saint=FE),
        # "6 Stichera: 3 of the forefeast, in Tone VI:" then "And 3 Stichera of the venerable
        # one, in Tone I:".
        'praises_rubric': r(809, 809, 'Praises rubric'),
        'praises': s.seq(811, [816, 820, 825], 'Praises (forefeast)', sm=810, label='plain',
                         first={'tone': 6}, saint=FE)
                   + s.seq(828, [831, 835, 839], 'Praises (venerable one)', sl=826, sm=827, label='plain',
                           first={'tone': 1}, saint=NA),
        'praises_glory': t(842, 846, 'Praises Glory', sl=841, saint=NA),
        'praises_closer': t(848, 853, 'Praises Both now', sl=847, type='of_the_feast', saint=FE),
        'great_doxology_rubric': r(854, 854, 'Great Doxology. Troparia'),
        'dismissal_troparia': [
            t(856, 859, 'Troparion of the venerable one, after the Doxology', sl=855, label='plain', saint=NA),
            t(861, 865, 'Troparion of the forefeast, after the Doxology', sl=860,
              label=['glory', 'both_now', 'of_the_feast'], saint=FE),
        ],
        'closing_rubric': r(866, 866, 'Litanies. Dismissal. First Hour'),
    }

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparia', 'kontakia',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'communion_verse'],
        'beatitudes_rubric': r(869, 870, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 871, 874), ('t', 875, 877), ('t', 878, 880), ('t', 881, 883), ('t', 884, 885),
                             ('t', 886, 888), ('theot', 889, 891)], 'Beatitude'),
        'troparia': [
            t(893, 897, 'Troparion of the forefeast at Liturgy', sl=892, label='plain', saint=FE),
            t(899, 902, 'Troparion of the venerable one at Liturgy', sl=898, label='plain', saint=NA),
        ],
        'kontakia': [
            t(905, 908, 'Kontakion of the venerable one at Liturgy', sl=904, label='plain', saint=NA),
            t(910, 912, 'Kontakion of the forefeast at Liturgy', sl=909, label='plain', saint=FE),
        ],
        'prokeimenon': t(913, 914, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone VII: '),
        'prokeimenon_verse': t(915, 916, 'Liturgy Prokeimenon verse', pre='Verse: ', label='refrain'),
        'epistle': s.reading(917, 926, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§ 335 (HEB. 13: 17-21)',
                             {'book': 'Hebrews', 'chapter': 13, 'verses': '17-21', 'pericope_number': 335}),
        'alleluia': t(927, 928, 'Alleluia', pre='Alleluia, in Tone VI: '),
        'alleluia_verse': t(929, 929, 'Alleluia verse', pre='Verse: ', label='refrain'),
        'gospel': s.reading(930, 942, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§ 24 (LK. 6: 17-23)',
                            {'book': 'Luke', 'chapter': 6, 'verses': '17-23', 'pericope_number': 24}),
        'communion_verse': t(943, 944, 'Communion Verse', pre='Communion Verse: '),
    }

    entry = {
        'kind': 'forefeast',
        'feast_ref': 'nativity_christ',
        'name': 'our venerable father Nahum, Equal of the Apostles, Wonder-worker of Okhrid',
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'vigil',
        'fekula_section': '2G2',
        'oca_primary': False,
        'source_file': s.file,
        'note': ('A SEPARATE SERVICE OF 23 DECEMBER (lettered file; Bill\'s ruling of 15 Nov 2026): St. Nahum of '
                 'Okhrid, in the forefeast of the Nativity. 12-23 is the forefeast with the ten Martyrs of Crete, '
                 'which is first. The title names St. Nahum alone, but every part has the forefeast: stored '
                 '`kind: forefeast`. Rank by the encoding_rule_v2.md 1.1 waterfall, step 2: a LITTLE VESPERS is '
                 'printed, so Vigil; in the forefeast, Fekula 2G2. ODS vol. III has no fixed 12-23 entry (its 20 to '
                 '23 December entries are the movable Sunday before the Nativity; not read). The headings call him '
                 '"the holy hierarch" at Little Vespers and "the venerable one" after. Lord I have cried: 8, 3 of '
                 'the forefeast and 5 of the venerable one (three printed, two marked Twice); three lessons from the '
                 'Wisdom of Solomon with no references printed (identified, not settled); seven Litiya stichera in '
                 'Tones II, IV and VI. Matins: Polyeleos and a Magnification; three canons, the forefeast\'s by '
                 'Joseph in Tone VI "with 6 Troparia, including the irmos" and two of the venerable one "with a '
                 'total of 8", the second "connected to the foregoing canon", its acrostic a continuation; Ode VII '
                 'of Canon II prints no Theotokion; the kontakion and ikos of the forefeast after Ode III, of the '
                 'venerable one after Ode VI; 3 + 3 stichera on the Praises; the rubric after them is printed '
                 '"Greed Doxology"; the troparia for the end of Matins are printed, then "Litanies. Dismissal. First '
                 'Hour". No Compline is printed in this file.'),
        'little_vespers': little_vespers, 'great_vespers': great_vespers, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'little_vespers', 'great_vespers', 'matins', 'liturgy']
