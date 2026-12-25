# 12-25.pdf — THE NATIVITY, ACCORDING TO THE FLESH, OF OUR LORD GOD & SAVIOR JESUS CHRIST.
# A great feast of the Lord. The file prints: the VESPERS of the feast, which on a weekday
# is joined to the Liturgy of St. Basil (eight lessons, a troparion with verses after the
# third and the sixth, then prokeimenon, Epistle, Alleluia, Gospel and communion verse);
# GREAT COMPLINE with the Litiya and Aposticha; MATINS with two canons and an Ode IX of
# refrains for two choirs; and the LITURGY with three antiphons, an entry verse and "As
# many as have been baptized". No Little Vespers. ODS vol. III ods3-1225-any (pp. 95-98).
# Boundaries read off the extracted page, 25 Dec 2026.
from daily_lib import Src, same

def build():
    s = Src('12-25')
    t, r = s.t, s.r
    s.mark(331, 433, 838)
    s.mark(500, 531, 566, 600, 622, 660, 691, 727)
    c1_labels = [532, 567, 601, 623, 661, 692, 728]
    c2_labels = [585, 612, 636, 675, 711]
    for n in c1_labels:
        assert s.raw(n) == 'Canon I', (n, s.raw(n))
    for n in c2_labels:
        assert s.raw(n) == 'Canon II', (n, s.raw(n))
    # p16, Ode III: the second canon's label is printed with a full stop, "Canon II."
    assert s.raw(546) == 'Canon II.', s.raw(546)
    s.mark(546, *c1_labels, *c2_labels)
    s.mark(501, 502, 517)

    # TROPARION OF THE FEAST: six print sites. Five agree; the one after the dismissal of
    # the Vesperal Liturgy (p9) is ANOTHER WORDING ("Thy nativity ... hath shone forth ...
    # worshiped ... the Son of righteousness") and is stored at its own place as printed.
    sites = [t(344, 347, 'a'), t(427, 430, 'b'), t(435, 438, 'c'), t(880, 883, 'd'), t(897, 900, 'e')]
    for x in sites:
        x.pop('repeat', None)
    assert same(*sites), 'troparion sites diverge'
    troparion = t(435, 438, 'Troparion of the feast', sl=434)
    troparion.pop('repeat', None)
    troparion['verified_sites'] = [
        {'locus': 'p10 Great Compline', 'tone': 4},
        {'locus': 'p12 end of Great Compline', 'tone': 4, 'repeat': 3},
        {'locus': 'p13 God is the Lord', 'tone': 4, 'repeat': 3},
        {'locus': 'p25 Third Antiphon', 'tone': 4},
        {'locus': 'p25 after the entry verse', 'tone': 4}]
    p9_trop = t(317, 320, 'Troparion after the dismissal of the Liturgy', sl=316, label='plain')
    assert 'the Son of righteousness' in p9_trop['text'] and 'the Sun of Righteousness' in troparion['text']
    # KONTAKION: four sites. Three agree; the one on p9 reads "with a star the Magi do
    # journey" and "Who is pre-eternal God" and is stored at its own place as printed.
    assert same(t(351, 354, 'a'), t(650, 653, 'b'), t(902, 905, 'c')), 'kontakion sites diverge'
    kontakion = t(650, 653, 'Kontakion of the feast', sl=648, sm=649,
                  verified_sites=[{'locus': 'p10 Great Compline', 'tone': 3}, {'locus': 'p18 after Ode VI', 'tone': 3},
                                  {'locus': 'p25 AT LITURGY', 'tone': 3}])
    p9_kont = t(322, 325, 'Kontakion after the dismissal of the Liturgy', sl=321, label=['glory', 'both_now'])
    assert 'with a star the Magi do journey' in p9_kont['text'] and 'the Magi journey with a star' in kontakion['text']
    ikos = t(654, 659, 'Ikos', pre='Ikos: ')

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')
    def lead(a, b, d, pre, lab):
        return t(a, b, d, pre=pre, label=lab)

    REF1 = 'Heaven led to Thee the magi, who worshipped Thee with faith.'
    REF2 = 'Thou didst lead the magi to worship Thee.'
    for a in (124, 129, 134):
        assert s.raw(a).startswith(REF1[:40]), (a, s.raw(a))
    for a in (202, 206, 211):
        assert s.raw(a).startswith(REF2[:40]), (a, s.raw(a))
    trop1 = [
        rub(114, 115, 'After the third lesson: the reader chanteth this Troparion, in Tone VI'),
        plain(117, 119, 'Troparion after the third lesson', tone=6),
        verse(120, 123, 'Verse 1'), plain(124, 125, 'Refrain: the end of the Troparion'),
        verse(126, 128, 'Verse 2'), plain(129, 130, 'Refrain'),
        verse(131, 133, 'Verse 3'), plain(134, 135, 'Refrain'),
        lead(136, 137, 'Glory, with the refrain', 'Glory ..., ', 'glory'),
        lead(138, 139, 'Both now, with the refrain', 'Both now ..., ', 'both_now'),
        rub(140, 140, 'Then the reader chanteth the Troparion in its entirety'),
        plain(141, 143, 'The Troparion in its entirety', tone=6),
    ]
    assert same(trop1[1], trop1[11]), 'the troparion after the third lesson and its repeat diverge'
    trop2 = [
        rub(193, 193, 'After the sixth lesson: the reader chanteth this Troparion, in Tone VI'),
        plain(194, 198, 'Troparion after the sixth lesson', tone=6),
        verse(199, 201, 'Verse 1'), plain(202, 203, 'Refrain: the end of the Troparion'),
        verse(204, 205, 'Verse 2'), plain(206, 207, 'Refrain'),
        verse(208, 210, 'Verse 3'), plain(211, 212, 'Refrain'),
        lead(213, 214, 'Glory, with the refrain', 'Glory ..., ', 'glory'),
        lead(215, 216, 'Both now, with the refrain', 'Both now ..., ', 'both_now'),
        rub(217, 217, 'And the reader chanteth the Troparion again, in its entirety'),
        plain(218, 221, 'The Troparion in its entirety', tone=6),
    ]
    assert same(trop2[1], trop2[11]), 'the troparion after the sixth lesson and its repeat diverge'

    NOTE = ('No reference is printed in the Menaion. The reference is the one ODS vol. III appoints for this '
            'lesson (ods3-1225-any, p. 95); the printed body was not collated against it verse by verse.')
    def lesson(a, b, n, book, ch, vv):
        return s.reading_id(a, b, 'Lesson %d' % n, {'book': book, 'chapter': ch, 'verses': vv}, NOTE)

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_closer', 'entrance_rubric',
                  'great_prokeimenon_rubric', 'great_prokeimenon', 'readings_rubric', 'readings',
                  'readings_troparia_1', 'readings_resume_rubric', 'readings_2', 'readings_troparia_2',
                  'readings_3', 'liturgy_rubric', 'prokeimenon', 'prokeimenon_verse', 'epistle',
                  'alleluia', 'alleluia_verses', 'gospel', 'liturgy_closing_rubric', 'communion_verse',
                  'after_dismissal_rubric', 'after_dismissal', 'closing_rubric'],
        # The opening: the bells, "Blessed is the kingdom", Psalm 103, and the kathisma by
        # the day of the week.
        'rubric': r(5, 15, 'The beginning of Vespers; the kathisma'),
        # "On Lord I have cried, 8 Stichera, in Tone II": four printed, each Twice.
        'lic_rubric': r(16, 18, 'LIC rubric'),
        'lic': [
            t(19, 27, 'LIC 1', tone=2),
            t(28, 31, 'LIC 2', pre='The composition of Anatolius: ', composer='Anatolius'),
            t(32, 38, 'LIC 3'),
            t(40, 44, 'LIC 4'),
        ],
        # Printed "the composition or Cassia the Nun" ("or" for "of").
        'lic_closer': t(46, 52, 'LIC Glory, Both now', sl=45, type='of_the_feast', composer='Cassia the Nun'),
        'entrance_rubric': r(53, 53, 'Entrance with the Gospel. Prokeimenon of the day'),
        'great_prokeimenon_rubric': r(54, 55, 'If the Eve fall on a Friday: the Great Prokeimenon'),
        'great_prokeimenon': [
            t(56, 57, 'Great Prokeimenon', pre='Prokeimenon, in Tone VII: ', tone=7, label='plain'),
            verse(58, 59, 'Great Prokeimenon verse 1', pre='Verse I: '),
            verse(60, 61, 'Great Prokeimenon verse 2', pre='Verse II: '),
            verse(62, 63, 'Great Prokeimenon verse 3', pre='Verse III: '),
        ],
        'readings_rubric': r(64, 64, 'The readings, with their Troparia and verses'),
        'readings': [
            lesson(65, 87, 1, 'Genesis', 1, '1-13'),
            lesson(88, 101, 2, 'Numbers', 24, '2-3, 5-9, 17-18'),
            lesson(102, 113, 3, 'Micah', 4, '4:6-7, 5:2-4'),
        ],
        'readings_troparia_1': trop1,
        'readings_resume_rubric': r(144, 144, 'And we resume the readings'),
        'readings_2': [
            lesson(145, 163, 4, 'Isaiah', 11, '1-10'),
            lesson(164, 173, 5, 'Baruch', 3, '3:35-4:4'),
            lesson(174, 192, 6, 'Daniel', 2, '31-36, 44-45'),
        ],
        'readings_troparia_2': trop2,
        'readings_3': [
            lesson(222, 228, 7, 'Isaiah', 9, '6-7'),
            lesson(229, 250, 8, 'Isaiah', 7, '7:10-16, 8:1-4, 8-10'),
        ],
        'liturgy_rubric': r(251, 251, 'The Little Litany; the Trisagion'),
        'prokeimenon': t(252, 253, 'Prokeimenon', pre='Prokeimenon, in Tone I: ', tone=1),
        'prokeimenon_verse': verse(254, 255, 'Prokeimenon verse'),
        'epistle': s.reading(256, 276, 'Epistle', 'EPISTLE TO THE HEBREWS,', '§ 303 (HEB. 1: 1-12)',
                             {'book': 'Hebrews', 'chapter': 1, 'verses': '1-12', 'pericope_number': 303}),
        'alleluia': t(277, 278, 'Alleluia', pre='Alleluia, in Tone V: ', tone=5),
        'alleluia_verses': [verse(279, 279, 'Alleluia verse 1'), verse(280, 280, 'Alleluia verse 2')],
        'gospel': s.reading(281, 307, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§ 5 (LK. 2: 1-20)',
                            {'book': 'Luke', 'chapter': 2, 'verses': '1-20', 'pericope_number': 5}),
        'liturgy_closing_rubric': r(308, 309, 'The rest of the Liturgy of Saint Basil'),
        'communion_verse': t(310, 311, 'Communion Verse', pre='Communion Verse: '),
        'after_dismissal_rubric': r(313, 315, 'After the dismissal: the candle; Troparion and Kontakion'),
        'after_dismissal': [p9_trop, p9_kont],
        'closing_rubric': r(326, 329, 'The Many Years; the meal'),
    }

    compline = {
        'order': ['frame_rubric', 'troparion', 'kontakion_rubric', 'kontakion',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_glory', 'aposticha_closer',
                  'troparion_rubric', 'dismissal_troparion', 'closing_rubric'],
        'frame_rubric': r(332, 342, 'Great Compline: when it is served and how it begins'),
        'troparion': t(344, 347, 'Troparion of the feast at Great Compline', sl=343),
        'kontakion_rubric': r(348, 349, 'Instead of "Have mercy on us, O Lord", the Kontakion'),
        'kontakion': t(351, 354, 'Kontakion of the feast at Great Compline', sl=350),
        # "... chanting the Stichera of the Litiya, the composition of John the Monk, in Tone I:"
        'litiya_rubric': r(355, 357, 'After the Doxology, the Litiya'),
        'litiya': [
            plain(358, 364, 'Litiya 1', tone=1, composer='John the Monk'),
            plain(365, 369, 'Litiya 2'),
            plain(371, 375, 'Litiya 3'),
            plain(376, 380, 'Litiya 4'),
        ],
        'litiya_glory': t(382, 385, 'Litiya Glory', sl=381, composer='John the Monk'),
        'litiya_closer': t(387, 389, 'Litiya Both now', sl=386, type='of_the_feast', composer='Germanus'),
        'aposticha_rubric': r(390, 390, 'Aposticha rubric'),
        'aposticha': [
            plain(391, 394, 'Aposticha 1', tone=2),
            verse(395, 396, 'Aposticha verse 1'),
            t(397, 400, 'Aposticha 2', pre='In Tone III: ', tone=3, label='plain'),
            verse(401, 401, 'Aposticha verse 2'),
            t(402, 407, 'Aposticha 3', pre='The composition of Anatolius: ', composer='Anatolius', label='plain'),
        ],
        'aposticha_glory': t(410, 419, 'Aposticha Glory', sl=409, composer='John the Monk'),
        'aposticha_closer': t(421, 424, 'Aposticha Both now', sl=420, type='of_the_feast'),
        'troparion_rubric': r(425, 425, 'Now lettest Thou Thy servant; Trisagion through Our Father'),
        'dismissal_troparion': t(427, 430, 'Troparion of the feast, Thrice', sl=426),
        'closing_rubric': r(431, 431, 'Blessed be the name of the Lord; Psalm 33'),
    }

    mr, mt = s.split_inline(453, 455, 'magnification rubric', 'Magnification')

    # ODE IX. Refrains for two choirs; the rubrics stand where they are printed.
    MAG = 'Magnify, O my soul, the most pure Virgin Theotokos, who is more'
    for a in (725, 783, 948):
        assert s.raw(a) == 'Refrain: ' + MAG, (a, s.raw(a))
    ode9_c1 = {
        'preface': s.mix([('rub', 723, 723), ('rub', 724, 724), ('ref', 725, 726)], 'Ode 9 preface'),
        'irmos': t(729, 731, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 732, 733), ('ref', 734, 734), ('ref', 735, 735), ('t', 736, 738),
                        ('ref', 739, 739), ('ref', 740, 740), ('t', 741, 743),
                        ('ref', 744, 745), ('ref', 747, 748), ('t', 749, 751)], 'Ode 9 Canon I'),
    }
    ode9_c2 = {
        'preface': s.mix([('rub', 752, 752), ('ref', 753, 753)], 'Ode 9 Canon II preface'),
        'irmos': t(754, 757, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 758, 758), ('ref', 759, 759), ('rub', 760, 760)], 'Ode 9 Canon II') + [
            # The irmos named again by its first words, "Irmos: From fear it may be easier ...,"
            rub(761, 761, 'The Irmos again, by its first words'),
        ] + s.mix([('rub', 762, 762), ('ref', 763, 764), ('ref', 765, 765), ('ref', 766, 767), ('t', 768, 770),
                   ('ref', 771, 772)], 'Ode 9 Canon II') + [
            lead(773, 774, 'Instead of Glory', 'Instead of Glory ..., ', 'refrain'),
            lead(775, 776, 'Instead of Both now', 'Instead of Both now ..., ', 'refrain'),
            plain(777, 779, 'Ode 9 Canon II troparion 2'),
        ],
        'closing': s.mix([('rub', 780, 782), ('ref', 783, 784)], 'Ode 9 closing')
                   + [t(786, 789, 'Katavasia I', pre='Katavasia I: ', label='plain')]
                   + s.mix([('ref', 790, 790)], 'Ode 9 closing, Canon II'),
        'katavasia': t(791, 794, 'Katavasia II', pre='Katavasia II: '),
    }
    assert same(ode9_c2['closing'][2], ode9_c1['irmos']), 'Katavasia I differs from the irmos of Canon I'
    assert same(ode9_c2['katavasia'], ode9_c2['irmos']), 'Katavasia II differs from the irmos of Canon II'

    ode1_c2 = s.ode(1, (518, 521), [525, 528])
    ode1_c2['katavasia_rubric'] = r(529, 530, 'Katavasia: the first choir the Irmos of Canon I, the second that of Canon II')

    s.mark(795)
    assert s.raw(795) == 'Exapostilarion of the feast:', s.raw(795)

    matins = {
        'order': ['god_is_lord_rubric', 'troparion', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel',
                  'psalm50_rubric', 'psalm50_glory', 'psalm50_both_now', 'psalm50_verse_rubric',
                  'psalm50_sticheron', 'canon_rubric', 'canons', 'sessional_ode3', 'kontakion', 'ikos',
                  'exapostilarion', 'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'great_doxology_rubric', 'closing_rubric'],
        'god_is_lord_rubric': r(434, 434, 'God is the Lord rubric'),
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_1': [
            t(441, 444, 'Sessional 1', sl=439, sm=440, label='plain'),
            t(445, 445, 'Sessional 1 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(448, 451, 'Sessional 2', sl=446, sm=447, label='plain'),
            t(452, 452, 'Sessional 2 repeat device', device=False, label=['glory', 'both_now']),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(456, 456, 'Selected Psalm verse'),
        'megalynarion_verse': t(457, 457, 'Selected Psalm verse', pre='A: ', label='refrain'),
        'sessional_polyeleos': [
            t(460, 464, 'Polyeleos sessional', sl=458, sm=459, label='plain'),
            t(465, 465, 'Polyeleos sessional repeat device', device=False, label=['glory', 'both_now']),
        ],
        'anabathmoi_rubric': r(466, 466, 'Song of Ascents rubric'),
        'prokeimenon': t(467, 468, 'Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': verse(469, 470, 'Prokeimenon verse'),
        'gospel_rubric': r(471, 471, 'Let every breath'),
        'gospel': s.reading(473, 487, 'Matins Gospel', 'GOSPEL ACCORDING TO ST. MATTHEW,', '§ 2 (MT 1: 18-25)',
                            {'book': 'Matthew', 'chapter': 1, 'verses': '18-25', 'pericope_number': 2}),
        'psalm50_rubric': r(488, 488, 'After Psalm 50, instead of "Through the prayers"'),
        'psalm50_glory': t(489, 490, 'After Psalm 50, Glory', pre='Glory ..., ', label='glory'),
        'psalm50_both_now': t(491, 492, 'After Psalm 50, Both now', pre='Both now ..., ', label='both_now'),
        'psalm50_verse_rubric': r(493, 493, 'Have mercy on me O God'),
        'psalm50_sticheron': t(495, 497, 'After Psalm 50 sticheron', sl=494),
        'canon_rubric': r(498, 499, 'Canon rubric'),
        'canons': [
            {'title': s.raw(501, 502), 'composer': 'Cosmas of Maiuma', 'tone': 1,
             'acrostic': s.raw(501, 502).split('“')[1].split('”')[0],
             'odes': {
                 1: s.ode(1, (503, 505), [508, 512, 516]),
                 3: s.ode(3, (533, 536), [539, 542, 545]),
                 4: s.ode(4, (568, 572), [576, 580, 584]),
                 5: s.ode(5, (602, 605), [608, 611]),
                 6: s.ode(6, (624, 627), [632, 635]),
                 7: s.ode(7, (662, 667), [671, 674]),
                 8: s.ode(8, (693, 697), [701, 705, 710]),
                 9: ode9_c1,
             }},
            {'title': s.raw(517), 'composer': 'John of Damascus', 'tone': 1,
             'odes': {
                 1: ode1_c2,
                 3: s.ode(3, (547, 550), [555, 559]),
                 4: s.ode(4, (586, 589), [593, 596, 599]),
                 5: s.ode(5, (613, 615), [618, 621]),
                 6: s.ode(6, (637, 640), [643, 647]),
                 7: s.ode(7, (676, 679), [682, 686, 690]),
                 8: s.ode(8, (712, 715), [718, 722]),
                 9: ode9_c2,
             }},
        ],
        # Printed "Sessional Hymn of the feast"; ODS vol. III names the hymn at this place a hypakoe.
        'sessional_ode3': [
            t(561, 565, 'Ode III sessional', sl=560, label='plain'),
        ],
        # Printed "(Thrice)".
        'exapostilarion': t(796, 798, 'Exapostilarion', sourceLabel='Exapostilarion of the feast'),
        'praises_rubric': r(799, 799, 'Praises rubric'),
        'praises': s.seq(800, [804, 809, 814, 817], 'Praises', label='plain',
                         first={'tone': 4, 'composer': 'Andrew of Jerusalem'}),
        'praises_glory': t(819, 824, 'Praises Glory', sl=818, composer='Germanus'),
        'praises_closer': t(827, 831, 'Praises Both now', sl=826, type='of_the_feast', composer='John the Monk'),
        'great_doxology_rubric': r(832, 833, 'Great Doxology. Troparion of the feast. Litanies. Dismissal'),
        'closing_rubric': r(834, 836, 'The anointing; First Hour'),
    }

    # p22, Praises 2: the text layer runs two words together, "testingbut"; a second
    # extraction (pdftotext -layout) reads "testing but". Stored as extracted, flagged.
    pr2 = matins['praises'][1]
    assert 'subject to testingbut with faith' in pr2['text'], pr2['text'][-200:]
    pr2['provenance_note'] = ('The text layer of the PDF joins two words here, "testingbut"; a second extraction '
                              '(pdftotext -layout) reads "testing but". Stored as extracted; nothing retyped.')

    R1 = 'Refrain: Through the prayers of the Theotokos, O Savior, save us.'
    for a in (842, 845, 847, 850, 852):
        assert s.raw(a) == R1, (a, s.raw(a))
    for a in (856, 860, 864, 868):
        assert s.raw(a).startswith('Refrain: O Son of God Who wast born of the Virgin'), (a, s.raw(a))
    for a in (885, 888, 891):
        assert s.raw(a) == 'Choir: Repeat Troparion', (a, s.raw(a))
    s.mark(839, 853, 877)
    ant1 = [verse(840, 841, 'Antiphon 1 verse 1', pre='Verse I: '), *s.mix([('ref', 842, 842)], 'Antiphon 1'),
            verse(843, 844, 'Antiphon 1 verse 2', pre='Verse II: '), *s.mix([('ref', 845, 845)], 'Antiphon 1'),
            verse(846, 846, 'Antiphon 1 verse 3', pre='Verse III: '), *s.mix([('ref', 847, 847)], 'Antiphon 1'),
            verse(848, 849, 'Antiphon 1 verse 4', pre='Verse IV: '), *s.mix([('ref', 850, 850)], 'Antiphon 1'),
            rub(851, 851, 'Glory, Both now, Amen'), *s.mix([('ref', 852, 852)], 'Antiphon 1')]
    ant2 = [verse(854, 855, 'Antiphon 2 verse 1', pre='Verse I: '), *s.mix([('ref', 856, 857)], 'Antiphon 2'),
            verse(858, 859, 'Antiphon 2 verse 2', pre='Verse II: '), *s.mix([('ref', 860, 861)], 'Antiphon 2'),
            verse(862, 863, 'Antiphon 2 verse 3', pre='Verse III: '), *s.mix([('ref', 864, 865)], 'Antiphon 2'),
            verse(866, 867, 'Antiphon 2 verse 4', pre='Verse IV: '), *s.mix([('ref', 868, 869)], 'Antiphon 2'),
            rub(870, 870, 'Glory, Both now, Amen'), plain(871, 875, 'O only-begotten Son')]
    ant3 = [verse(878, 878, 'Antiphon 3 verse 1', pre='Reader: Verse I: '),
            plain(880, 883, 'Antiphon 3: the Troparion', sl=879),
            verse(884, 884, 'Antiphon 3 verse 2', pre='Verse II: '), rub(885, 885, 'Choir: Repeat Troparion'),
            verse(886, 887, 'Antiphon 3 verse 3', pre='Verse III: '), rub(888, 888, 'Choir: Repeat Troparion'),
            verse(889, 890, 'Antiphon 3 verse 4', pre='Verse IV: '), rub(891, 891, 'Choir: Repeat Troparion')]

    liturgy = {
        'order': ['antiphons', 'entrance_verse_rubric', 'entrance_verse', 'troparia_rubric', 'troparion',
                  'kontakion_rubric', 'kontakion', 'trisagion_replacement', 'trisagion_replacement_closing',
                  'prokeimenon', 'prokeimenon_verse', 'epistle', 'alleluia', 'alleluia_verse', 'gospel',
                  'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion', 'communion_verse',
                  'closing_rubric'],
        'antiphons': {'first': ant1, 'second': ant2, 'third': ant3},
        'entrance_verse_rubric': r(892, 892, 'Instead of "O come let us worship", the entry verse'),
        'entrance_verse': t(893, 895, 'Entry verse (Introit)', pre='Introit: '),
        'troparia_rubric': r(896, 896, 'And immediately the Troparion of the feast again'),
        'kontakion_rubric': r(901, 901, 'Glory, Both now, the Kontakion of the Feast'),
        # Printed "(Thrice)".
        'trisagion_replacement': t(906, 907, 'As many as have been baptized', pre='Instead of the Trisagion: '),
        'trisagion_replacement_closing': [
            lead(908, 908, 'Glory, Both now: Have put on Christ', 'Glory ..., Both now ..., Amen. ', ['glory', 'both_now']),
            plain(909, 909, 'As many as have been baptized, once more'),
        ],
        'prokeimenon': t(911, 912, 'Liturgy Prokeimenon', pre='The Prokeimenon, in the VIII Tone: ', tone=8),
        'prokeimenon_verse': verse(913, 914, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(915, 920, 'Epistle', 'EPISTLE TO THE GALATIANS,', '§ 209 (GAL. 4: 4-7)',
                             {'book': 'Galatians', 'chapter': 4, 'verses': '4-7', 'pericope_number': 209}),
        'alleluia': t(921, 922, 'Alleluia', pre='Alleluia, in Tone I: '),
        'alleluia_verse': verse(923, 924, 'Alleluia verse'),
        'gospel': s.reading(925, 945, 'Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§ 3 (MT. 2: 1-12)',
                            {'book': 'Matthew', 'chapter': 2, 'verses': '1-12', 'pericope_number': 3}),
        'megalynarion_rubric': r(947, 947, 'In place of "Meet it is"'),
        'megalynarion_refrain': t(948, 949, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        # Printed "Katavasia I:": the irmos of Ode IX of Canon I.
        'megalynarion': t(950, 953, 'Irmos of Ode IX of Canon I, at Liturgy', pre='Katavasia I: '),
        'communion_verse': t(954, 954, 'Communion Verse', pre='Communion Verse: '),
        'closing_rubric': r(955, 958, 'On this feast the faithful eat sumptuously'),
    }
    assert same(liturgy['megalynarion'], ode9_c1['irmos']), 'Liturgy irmos differs from Ode IX'
    assert same(liturgy['megalynarion_refrain'], ode9_c1['preface'][2]), 'Liturgy refrain differs from Ode IX'

    entry = {
        'kind': 'feast',
        'feast_ref': 'nativity_christ',
        'name': None,
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'great_feast',
        'fekula_section': '2F',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('GREAT FEAST OF THE LORD. The order of the day is ODS vol. III ods3-1225-any (pp. 95-98), which '
                 'states no rank; `great_feast` is the word for a feast of the Twelve. THE FILE PRINTS NO LITTLE '
                 'VESPERS. GREAT VESPERS here is the Vespers of the Eve: 8 stichera (four, each Twice), the '
                 'Entrance with the Gospel, a note that on a Friday the Great Prokeimenon replaces the day\'s, '
                 'eight lessons with a troparion, verses and refrains after the third and the sixth (stored as '
                 '`readings`, `readings_troparia_1`, `readings_2`, `readings_troparia_2`, `readings_3`), then the '
                 'prokeimenon, Epistle, Alleluia, Gospel and communion verse of the Liturgy of St. Basil joined to '
                 'it, and the troparion and kontakion chanted after the dismissal. The lessons print no references; '
                 'they are the ones ODS vol. III appoints (identified, not collated). The troparion and kontakion '
                 'printed after the dismissal (p9) are in ANOTHER WORDING than everywhere else in the file and are '
                 'stored there as printed (`after_dismissal`). GREAT COMPLINE (the vigil of the feast, when the Eve '
                 'is not a Saturday or Sunday) is stored in `compline`: troparion, kontakion, four Litiya stichera, '
                 'the Aposticha, and the troparion Thrice; no service of the tool uses it. MATINS: Polyeleos and a '
                 'Magnification; after Psalm 50 its own Glory and Both now; two canons, of Cosmas and of John of '
                 'Damascus, "the Irmos of each being chanted twice"; a double katavasia; a sessional hymn after Ode '
                 'III (ODS calls it a hypakoe); the kontakion and ikos after Ode VI; at Ode IX no Magnificat but '
                 'refrains for two choirs, stored in the odes where they are printed. LITURGY: three antiphons '
                 '(`antiphons`), an entry verse, "As many as have been baptized", and in place of "It is truly '
                 'meet" the first refrain with the irmos of Ode IX of CANON I, printed "Katavasia I" (ODS vol. III '
                 'names the irmos of Canon II there: Q-0024).'),
        'troparion': troparion, 'kontakion': kontakion, 'ikos': ikos,
        'great_vespers': great_vespers, 'compline': compline, 'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'great_vespers', 'compline', 'matins', 'liturgy']
