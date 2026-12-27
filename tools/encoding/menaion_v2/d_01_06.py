# 01-06.pdf — THE HOLY THEOPHANY OF OUR LORD, GOD & SAVIOR JESUS CHRIST. A great feast of
# the Lord. The file prints: the VESPERS of the feast, joined on a weekday to the Liturgy of
# St. Basil (thirteen lessons, a troparion with verses after the third and the sixth, then
# prokeimenon, Epistle, Alleluia, Gospel and communion verse); THE GREAT BLESSING OF WATERS
# in full; GREAT COMPLINE with the Litiya and Aposticha; MATINS with two canons and an Ode
# IX of refrains for two choirs; and the LITURGY with three antiphons, an entry verse and
# "As many as have been baptized". No Little Vespers. ODS vol. III ods3-0106-any (pp. 133-136).
# THE GREAT BLESSING OF WATERS is a part of its own, `blessing_of_waters` (ruled by Bill, 27
# Dec 2026): for the reading view; no service of the tool uses it.
# Boundaries read off the extracted page, 27 Dec 2026.
from daily_lib import Src, same

def build():
    s = Src('01-06')
    t, r = s.t, s.r
    s.mark(360, 699, 810, 1242)
    s.mark(886, 911, 941, 977, 1004, 1044, 1078, 1115)
    c1_labels = [912, 942, 1005, 1045, 1079]
    c2_labels = [923, 961, 990, 1017, 1062, 1097]
    for n in c1_labels:
        assert s.raw(n) == 'Canon I of the Feast', (n, s.raw(n))
    for n in c2_labels:
        assert s.raw(n) == 'Canon II of the Feast', (n, s.raw(n))
    # p27, Ode V: the first canon's label is printed "Canon of the Feast", without its number.
    assert s.raw(978) == 'Canon of the Feast', s.raw(978)
    s.mark(978, *c1_labels, *c2_labels)
    s.mark(883, 884, 899)

    def verse(a, b, d, pre='Verse: '):
        return t(a, b, d, pre=pre, label='refrain')
    def plain(a, b, d, **k):
        return t(a, b, d, label='plain', **k)
    def rub(a, b, d):
        return t(a, b, d, device=False, label='rubric')
    def lead(a, b, d, pre, lab):
        return t(a, b, d, pre=pre, label=lab)
    def say(a, b, d, pre=None):
        """A line a named speaker says, or a prayer of the rite: label `dialogue`, kept whole."""
        return t(a, b, d, pre=pre, device=False, label='dialogue')

    # TROPARION OF THE FEAST: seven print sites. Six agree ("When Thou, wast baptized", with
    # its comma); the one at the opening of Great Compline (p19) is ANOTHER WORDING ("in the
    # guise of a dove", "O Christ God") and is stored at its own place as printed.
    sites = [t(644, 648, 'a'), t(789, 793, 'b'), t(812, 816, 'c'), t(1235, 1239, 'd'), t(1279, 1283, 'e'), t(1295, 1299, 'f')]
    for x in sites:
        x.pop('repeat', None)
    assert same(*sites), 'troparion sites diverge'
    troparion = t(812, 816, 'Troparion of the feast', sl=811)
    troparion.pop('repeat', None)
    troparion['verified_sites'] = [
        {'locus': 'p17 the Great Blessing of Waters', 'tone': 1},
        {'locus': 'p21 end of Great Compline', 'tone': 1, 'repeat': 3},
        {'locus': 'p22 God is the Lord', 'tone': 1, 'repeat': 3},
        {'locus': 'p33 after the Great Doxology', 'tone': 1},
        {'locus': 'p35 Third Antiphon', 'tone': 1},
        {'locus': 'p35 after the entry verse', 'tone': 1}]
    p19_trop = t(709, 713, 'Troparion of the feast at Great Compline', tone=1)
    assert 'in the guise of a dove' in p19_trop['text'] and 'in the form of a dove' in troparion['text']
    # KONTAKION: three sites, each stored where it is printed (the pointing differs: Great
    # Compline and Matins print "** the Light unapproachable", the Liturgy prints no "**").
    kontakion = t(1032, 1034, 'Kontakion of the feast', sl=1031,
                  verified_sites=[{'locus': 'p28 after Ode VI', 'tone': 4}])
    p19_kont = t(716, 718, 'Kontakion of the feast at Great Compline', tone=4)
    lit_kont = t(1301, 1303, 'Kontakion of the feast at Liturgy', sl=1300)
    for k in (p19_kont, lit_kont):
        assert k['text'].startswith('Thou hast appeared today to the whole world') and kontakion['text'][:40] == k['text'][:40]
    ikos = t(1035, 1043, 'Ikos', pre='Ikos: ')

    REF1 = 'That Thou mightest enlighten those in darkness, ** O Lover of mankind, glory be'
    REF2 = 'For where should Thy light shine save upon those who sit in darkness? ** Glory'
    for a in (106, 111, 116):
        assert s.raw(a) == REF1, (a, s.raw(a))
    for a in (180, 184, 189):
        assert s.raw(a) == REF2, (a, s.raw(a))
    trop1 = [
        rub(99, 100, 'After the third lesson: the reader chanteth this Troparion, in Tone V'),
        plain(101, 102, 'Troparion after the third lesson', tone=5),
        verse(103, 105, 'Verse 1'), plain(106, 107, 'Refrain: the end of the Troparion'),
        verse(108, 110, 'Verse 2'), plain(111, 112, 'Refrain'),
        verse(113, 115, 'Verse 3'), plain(116, 117, 'Refrain'),
        rub(119, 119, 'Glory, Both now, and the reader chanteth the Troparion in its entirety'),
        plain(120, 121, 'The Troparion in its entirety', tone=5),
    ]
    assert same(trop1[1], trop1[9]), 'the troparion after the third lesson and its repeat diverge'
    trop2 = [
        rub(173, 173, 'After the sixth lesson: the reader chanteth this Troparion, in Tone VI'),
        plain(174, 176, 'Troparion after the sixth lesson', tone=6),
        verse(177, 179, 'Verse 1'), plain(180, 181, 'Refrain: the end of the Troparion'),
        verse(182, 183, 'Verse 2'), plain(184, 185, 'Refrain'),
        verse(186, 188, 'Verse 3'), plain(189, 190, 'Refrain'),
        rub(191, 191, 'Glory, Both now, and the reader chanteth the Troparion again, in its entirety'),
        plain(192, 194, 'The Troparion in its entirety', tone=6),
    ]
    assert same(trop2[1], trop2[9]), 'the troparion after the sixth lesson and its repeat diverge'

    NOTE = ('No reference is printed in the Menaion. The reference is the one ODS vol. III appoints for this '
            'lesson (ods3-0106-any, p. 133); the printed body was not collated against it verse by verse.')
    def lesson(a, b, n, book, ch, vv):
        return s.reading_id(a, b, 'Lesson %d' % n, {'book': book, 'chapter': ch, 'verses': vv}, NOTE)

    great_vespers = {
        'order': ['rubric', 'lic_rubric', 'lic', 'lic_closer', 'entrance_rubric', 'readings',
                  'readings_troparia_1', 'readings_resume_rubric', 'readings_2', 'readings_troparia_2',
                  'readings_3', 'liturgy_rubric', 'prokeimenon', 'prokeimenon_verse', 'epistle',
                  'alleluia', 'alleluia_verses', 'gospel_dialogue', 'gospel', 'gospel_response',
                  'liturgy_closing_rubric', 'communion_verse', 'closing_rubric'],
        # The opening: the bells, the usual psalm, the kathisma by the day of the week.
        'rubric': r(5, 11, 'The beginning of Vespers; the kathisma'),
        # "the 8 Stichera of the feast, the composition of John the Monk": four printed, each Twice.
        'lic_rubric': r(12, 14, 'LIC rubric'),
        'lic': [
            t(16, 19, 'LIC 1', sl=15, composer='John the Monk'),
            t(20, 24, 'LIC 2'),
            t(25, 29, 'LIC 3'),
            t(30, 34, 'LIC 4'),
        ],
        'lic_closer': t(36, 38, 'LIC Glory, Both now', sl=35, type='of_the_feast', composer='Byzantius'),
        'entrance_rubric': r(40, 40, 'Entrance with the Gospel. Prokeimenon of the day. And these readings'),
        'readings': [
            lesson(41, 62, 1, 'Genesis', 1, '1-13'),
            lesson(63, 82, 2, 'Exodus', 14, '15-18, 21-23, 27-29'),
            lesson(83, 98, 3, 'Exodus', 15, '15:22-16:1'),
        ],
        'readings_troparia_1': trop1,
        'readings_resume_rubric': r(122, 122, 'And we resume the readings'),
        'readings_2': [
            lesson(123, 136, 4, 'Joshua', 3, '7-8, 15-17'),
            lesson(137, 158, 5, '4 Kings', 2, '6-14'),
            lesson(159, 172, 6, '4 Kings', 5, '9-14'),
        ],
        'readings_troparia_2': trop2,
        'readings_3': [
            lesson(195, 204, 7, 'Isaiah', 1, '16-20'),
            lesson(205, 222, 8, 'Genesis', 32, '1-10'),
            lesson(223, 233, 9, 'Exodus', 2, '5-10'),
            lesson(234, 245, 10, 'Judges', 6, '36-40'),
            lesson(246, 265, 11, '3 Kings', 18, '30-39'),
            lesson(266, 273, 12, '4 Kings', 2, '19-22'),
            lesson(274, 290, 13, 'Isaiah', 49, '8-15'),
        ],
        'liturgy_rubric': r(291, 291, 'The small Litany; the Trisagion'),
        'prokeimenon': t(292, 293, 'Prokeimenon', pre='Prokeimenon, in Tone III: ', tone=3),
        'prokeimenon_verse': verse(294, 294, 'Prokeimenon verse'),
        'epistle': s.reading(295, 308, 'Epistle', 'EPISTLE TO THE CORINTHIANS,', '§ 143 (I COR. 9: 19-27)',
                             {'book': '1 Corinthians', 'chapter': 9, 'verses': '19-27', 'pericope_number': 143}),
        'alleluia': t(309, 310, 'Alleluia', pre='Alleluia, in Tone VI: ', tone=6),
        'alleluia_verses': [verse(311, 312, 'Alleluia verse')],
        # The dialogue before the Gospel is printed here, and the response after it.
        'gospel_dialogue': [
            say(313, 313, 'Wisdom, upright', pre='Deacon: '),
            say(314, 314, 'Peace be unto all', pre='Priest: '),
            say(315, 315, 'And to thy spirit', pre='People: '),
            say(316, 316, 'The reading is from the Holy Gospel', pre='Priest: '),
            say(317, 317, 'Glory to Thee, O Lord', pre='People: '),
        ],
        'gospel': s.reading(318, 349, 'Gospel', 'GOSPEL ACCORDING TO LUKE,', '§ 9 (LK. 3: 1-18)',
                            {'book': 'Luke', 'chapter': 3, 'verses': '1-18', 'pericope_number': 9}),
        'gospel_response': say(350, 350, 'Glory to Thee, O Lord, after the Gospel', pre='People: '),
        'liturgy_closing_rubric': r(351, 352, 'The Liturgy of Saint Basil; In thee all creation doth rejoice'),
        'communion_verse': t(353, 354, 'Communion Verse', pre='Communion Verse: '),
        'closing_rubric': r(355, 358, 'After the Prayer beyond the Ambo: to the font, for the Great Blessing of Water'),
    }

    # ── THE GREAT BLESSING OF WATERS (pp. 10-18) ──────────────────────────────
    WNOTE = ('No reference is printed in the Menaion, and ODS vol. III gives none for the rite (ods3-0106-any, '
             'p. 134, sends to the Menaion or the Euchologion). The reference is the common appointment of the '
             'rite, supplied by the encoder and NOT taken from a project source; the printed body was not '
             'collated against it.')
    def wl(a, b, d, book, ch, vv):
        return s.reading_id(a, b, d, {'book': book, 'chapter': ch, 'verses': vv}, WNOTE)
    # The Gospel of the rite opens as the Matins Gospel does (p23, Mark § 2, 1:9-11).
    assert s.raw(446).startswith('At that time, Jesus came from Nazareth of Galilee, and was baptized')
    # The litany: each petition and each response is one line of dialogue, in print order.
    def litany(a, b):
        out, i = [], a
        while i <= b:
            if s.lines[i - 1].startswith('===== PAGE'):
                i += 1; continue
            head = s.raw(i)
            pre = 'Priest/Deacon: ' if head.startswith('Priest/Deacon: ') else 'Choir: '
            assert head.startswith(pre), (i, head)
            j = i
            while j + 1 <= b and not s.lines[j].startswith('===== PAGE') and not s.raw(j + 1).startswith(('Priest/Deacon: ', 'Choir: ')):
                j += 1
            out.append(say(i, j, 'Litany, line %d' % i, pre=pre))
            i = j + 1
        return out
    rite = [rub(450, 450, 'The augmented Litany of Peace')] + litany(451, 546) + [
        rub(547, 547, 'While the petitions are intoned, the Priest readeth this prayer quietly'),
        say(548, 563, 'Prayer: O Lord Jesus Christ, the only-begotten Son'),
        say(564, 566, 'Secretly: For unto Thee is due', pre='Secretly: '),
        rub(567, 567, 'When the Deacon hath completed the litany, the Priest beginneth this prayer aloud'),
        say(568, 569, 'Great art Thou, O Lord', pre='Priest: '),
        say(570, 593, 'For Thou, by Thy will', pre='The Priest Continues: '),
        rub(594, 595, 'The Priest saith the following verse thrice, blessing the water'),
        say(596, 597, 'Wherefore do Thou, O King', pre='Priest: '),
        say(598, 610, 'And impart unto it the grace of redemption', pre='The Priest Continues: '),
        say(611, 612, 'Do Thou Thyself, O Master, sanctify', pre='Priest: '),
        say(613, 615, 'Grant also unto all who shall be sprinkled'),
        say(616, 621, 'O Lord, save our civil authorities'),
        say(622, 622, 'Amen', pre='Choir: '),
        say(623, 623, 'Peace be unto all', pre='Priest: '),
        say(625, 625, 'And to thy spirit', pre='Choir: '),
        say(626, 626, 'Bow your heads', pre='Deacon: '),
        say(627, 627, 'To thee, O Lord', pre='Choir: '),
        rub(628, 628, 'And the Priest, bowing his head, saith this prayer'),
        say(629, 634, 'Incline Thine ear, O Lord'),
        say(635, 638, 'For Thou art the sanctification', pre='Exclamation: '),
        say(639, 639, 'Amen', pre='Choir: '),
        rub(640, 642, 'The Priest plungeth the cross into the water, while this Troparion is chanted'),
        plain(644, 648, 'Troparion of the Feast at the blessing', sl=643),
        rub(649, 650, 'The Priest signeth the water a second and a third time'),
        rub(651, 657, 'The sprinkling; the Troparion is chanted many times'),
        plain(660, 666, 'Sticheron: O ye faithful, let us hymn', sl=659, tone=6),
        say(667, 667, 'Blessed be the name of the Lord'),
        rub(668, 668, 'Glory, Both now'),
        rub(669, 669, 'Note: This may be sung, or simply read'),
        # Psalm 33, printed in eleven verses.
        *[t(a, b, 'Psalm 33, verse group %d' % i, device=False, label='refrain')
          for i, (a, b) in enumerate([(670, 671), (672, 673), (674, 676), (677, 679), (680, 682), (683, 684),
                                      (685, 686), (687, 689), (690, 692), (693, 694), (695, 697)], 1)],
    ]
    blessing = {
        'order': ['rubric', 'troparia', 'troparia_closer', 'readings', 'prokeimenon_rubric', 'prokeimenon',
                  'prokeimenon_verse', 'epistle', 'alleluia', 'gospel', 'rite'],
        'rubric': r(361, 362, 'A table is prepared; the Choir singeth these Troparia'),
        'troparia': [
            plain(364, 366, 'Troparion 1: The voice of the Lord', sl=363),
            plain(367, 368, 'Troparion 2: Today the nature of the waters'),
            plain(369, 371, 'Troparion 3: Thou didst come to the river as a man'),
        ],
        # "Glory ..., Both now ..., in the same tone": Tone VIII.
        'troparia_closer': t(373, 378, 'Glory, Both now: O Lord Who knowest not sin', sl=372, type='in_the_same_melody', tone=8),
        'readings': [
            wl(379, 398, 'Lesson 1', 'Isaiah', 35, '1-10'),
            wl(400, 425, 'Lesson 2', 'Isaiah', 55, '1-13'),
            wl(426, 432, 'Lesson 3', 'Isaiah', 12, '3-6'),
        ],
        'prokeimenon_rubric': r(433, 433, 'The Prokeimenon in Tone III'),
        'prokeimenon': t(434, 434, 'Prokeimenon', pre='Prokeimenon: ', tone=3),
        'prokeimenon_verse': verse(435, 435, 'Prokeimenon verse'),
        'epistle': wl(437, 442, 'Epistle', '1 Corinthians', 10, '1-4'),
        'alleluia': t(443, 444, 'Alleluia', pre='Alleluia in Tone IV: ', tone=4),
        'gospel': wl(445, 449, 'Gospel', 'Mark', 1, '9-11'),
        'rite': rite,
    }

    compline = {
        'order': ['frame_rubric', 'troparion', 'kontakion_rubric', 'kontakion',
                  'litiya_rubric', 'litiya', 'litiya_glory', 'litiya_closer',
                  'aposticha_rubric', 'aposticha', 'aposticha_closer',
                  'troparion_rubric', 'dismissal_troparion', 'closing_rubric', 'psalm33'],
        # The rubric runs on into the label of the troparion ("... we chant the Troparion of
        # the feast, in Tone I:").
        'frame_rubric': r(700, 708, 'Great Compline: when it is served and how it begins'),
        'troparion': p19_trop,
        'kontakion_rubric': r(714, 715, 'Instead of "Have mercy on us, O Lord", the Kontakion, in Tone IV'),
        'kontakion': p19_kont,
        # "... these Stichera, the composition of Cosmas the monk:" then "In Tone IV:".
        'litiya_rubric': r(719, 720, 'After the Doxology, the Litiya'),
        'litiya': [
            plain(722, 727, 'Litiya 1', sl=721, composer='Cosmas the Monk'),
            plain(728, 731, 'Litiya 2'),
            plain(732, 737, 'Litiya 3'),
            plain(739, 743, 'Litiya 4'),
            plain(744, 748, 'Litiya 5'),
        ],
        'litiya_glory': t(750, 754, 'Litiya Glory', sl=749, composer='John the Monk'),
        'litiya_closer': t(756, 761, 'Litiya Both now', sl=755, type='of_the_feast', composer='Anatolius'),
        'aposticha_rubric': r(762, 762, 'Aposticha rubric'),
        'aposticha': [
            plain(763, 768, 'Aposticha 1', tone=2, composer='Anatolius'),
            verse(769, 769, 'Aposticha verse 1'),
            plain(770, 774, 'Aposticha 2'),
            verse(775, 776, 'Aposticha verse 2'),
            plain(778, 782, 'Aposticha 3'),
        ],
        'aposticha_closer': t(784, 786, 'Aposticha Glory, Both now', sl=783, type='of_the_feast', composer='Theophanes'),
        'troparion_rubric': r(787, 787, 'Now lettest Thou Thy servant; Trisagion through Our Father'),
        'dismissal_troparion': t(789, 793, 'Troparion of the feast, Thrice', sl=788),
        'closing_rubric': r(794, 795, 'The Blessing of the Loaves; Blessed be the name of the Lord; and Psalm 33'),
        # Psalm 33 is printed as far as "shall not be deprived of any good thing."
        'psalm33': [t(a, b, 'Psalm 33, verse group %d' % i, device=False, label='refrain')
                    for i, (a, b) in enumerate([(796, 797), (798, 799), (800, 802), (803, 805), (806, 808)], 1)],
    }

    mr, mt = s.split_inline(842, 844, 'magnification rubric', 'Magnification')

    # ODE IX. Refrains for two choirs; the rubrics stand where they are printed.
    MAG = 'Magnify, O my soul, the most pure Virgin Theotokos, who is more'
    for a in (1112, 1188, 1339):
        assert s.raw(a) == 'Refrain: ' + MAG, (a, s.raw(a))
    ode9_c1 = {
        'preface': s.mix([('rub', 1110, 1111), ('ref', 1112, 1113)], 'Ode 9 preface'),
        'irmos': t(1116, 1120, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 1121, 1121),
                        ('ref', 1122, 1122), ('t', 1123, 1125), ('ref', 1126, 1126), ('t', 1127, 1129),
                        ('ref', 1130, 1130), ('t', 1131, 1134), ('ref', 1135, 1136), ('t', 1137, 1140),
                        ('ref', 1141, 1141), ('t', 1142, 1145), ('ref', 1146, 1147), ('t', 1148, 1151)], 'Ode 9 Canon I'),
    }
    ode9_c2 = {
        'preface': s.mix([('rub', 1152, 1152), ('ref', 1154, 1154)], 'Ode 9 Canon II preface'),
        'irmos': t(1155, 1158, 'Ode 9 irmos', pre='Irmos: '),
        'items': s.mix([('rub', 1159, 1160),
                        ('ref', 1161, 1161), ('t', 1162, 1165), ('ref', 1166, 1166), ('t', 1167, 1170),
                        ('ref', 1171, 1171), ('t', 1172, 1175), ('ref', 1176, 1176), ('t', 1177, 1180),
                        ('ref', 1181, 1181), ('t', 1182, 1185)], 'Ode 9 Canon II'),
        'closing': s.mix([('rub', 1186, 1187), ('ref', 1188, 1189)], 'Ode 9 closing')
                   + [t(1191, 1195, 'Katavasia I', pre='Katavasia I: ', label='plain')]
                   + s.mix([('rub', 1196, 1196), ('ref', 1197, 1198)], 'Ode 9 closing, Canon II'),
        'katavasia': t(1199, 1202, 'Katavasia II', pre='Katavasia II: '),
        'katavasia_rubric': r(1203, 1203, 'And all make a prostration'),
    }
    assert same(ode9_c2['closing'][2], ode9_c1['irmos']), 'Katavasia I differs from the irmos of Canon I'
    # Katavasia II is printed "O most pure Bride" where the irmos of Canon II has "O all-pure
    # Bride": each is stored as printed.
    assert not same(ode9_c2['katavasia'], ode9_c2['irmos']) and 'O most pure Bride' in ode9_c2['katavasia']['text'] \
        and 'O all-pure Bride' in ode9_c2['irmos']['text']

    matins = {
        'order': ['troparion', 'sessional_1', 'sessional_2',
                  'megalynarion_rubric', 'megalynarion', 'megalynarion_verse_rubric', 'megalynarion_verse',
                  'megalynarion_closing_rubric', 'sessional_polyeleos', 'anabathmoi_rubric',
                  'prokeimenon', 'prokeimenon_verse', 'gospel_rubric', 'gospel',
                  'psalm50_rubric', 'psalm50_glory', 'psalm50_both_now', 'psalm50_verse_rubric',
                  'psalm50_sticheron', 'canon_rubric', 'canons', 'sessional_ode3', 'kontakion', 'ikos',
                  'exapostilarion', 'praises_rubric', 'praises', 'praises_glory', 'praises_closer',
                  'great_doxology_rubric', 'closing_rubric'],
        'sessional_1': [
            t(819, 822, 'Sessional 1', sl=817, sm=818, label='plain'),
            t(825, 828, 'Sessional 1, at Glory, Both now', sl=823, sm=824, label=['glory', 'both_now']),
        ],
        'sessional_2': [
            t(831, 834, 'Sessional 2', sl=829, sm=830, label='plain'),
            t(837, 841, 'Sessional 2, at Glory, Both now', sl=835, sm=836, label=['glory', 'both_now']),
        ],
        'megalynarion_rubric': mr, 'megalynarion': mt,
        'megalynarion_verse_rubric': r(845, 845, 'Selected Psalm verses'),
        'megalynarion_verse': t(846, 847, 'Selected Psalm verse', pre='A: ', label='refrain'),
        'megalynarion_closing_rubric': r(848, 848, 'Glory, Both now, Alleluia, glory to Thee, O God (Thrice)'),
        # "the foregoing is repeated" is a REFERENCE DEVICE (spec 2.8): stored as printed.
        'sessional_polyeleos': [
            t(852, 856, 'Polyeleos sessional', sl=850, sm=851, label='plain'),
            t(857, 857, 'Polyeleos sessional repeat device', device=False, label=['glory', 'both_now']),
        ],
        'anabathmoi_rubric': r(858, 858, 'Song of Ascents rubric'),
        'prokeimenon': t(859, 859, 'Prokeimenon', pre='Prokeimenon, in Tone IV: '),
        'prokeimenon_verse': verse(860, 861, 'Prokeimenon verse'),
        'gospel_rubric': r(862, 862, 'Let every breath'),
        'gospel': s.reading(863, 867, 'Matins Gospel', 'GOSPEL ACCORDING TO ST. MARK,', '§ 2 (MK. 1: 9-11)',
                            {'book': 'Mark', 'chapter': 1, 'verses': '9-11', 'pericope_number': 2}),
        'psalm50_rubric': r(868, 868, 'After Psalm 50'),
        'psalm50_glory': t(869, 869, 'After Psalm 50, Glory', pre='Glory ..., ', label='glory'),
        'psalm50_both_now': t(870, 871, 'After Psalm 50, Both now', pre='Both now ..., ', label='both_now'),
        'psalm50_verse_rubric': r(872, 872, 'Have mercy on us O God'),
        'psalm50_sticheron': t(874, 879, 'After Psalm 50 sticheron', sl=873),
        'canon_rubric': r(880, 882, 'Canon rubric'),
        'canons': [
            {'title': s.raw(883, 884), 'composer': 'Cosmas the Monk', 'tone': 2,
             'acrostic': s.raw(883, 884).split('“')[1].split('”')[0],
             'odes': {
                 1: s.ode(1, (887, 889), [892, 895, 898]),
                 3: s.ode(3, (913, 915), [918, 921]),
                 4: s.ode(4, (943, 947), [951, 955, 959]),
                 5: s.ode(5, (979, 982), [986, 989]),
                 6: s.ode(6, (1006, 1009), [1013, 1016]),
                 7: s.ode(7, (1046, 1049), [1053, 1057, 1061]),
                 8: s.ode(8, (1080, 1084), [1088, 1092, 1096]),
                 9: ode9_c1,
             }},
            {'title': s.raw(899), 'composer': 'John of Damascus', 'tone': 2,
             'odes': {
                 1: s.ode(1, (900, 902), [906, 910]),
                 3: s.ode(3, (924, 927), [931, 935]),
                 4: s.ode(4, (962, 965), [968, 972, 976]),
                 5: s.ode(5, (991, 994), [998, 1003]),
                 6: s.ode(6, (1018, 1022), [1026, 1030]),
                 7: s.ode(7, (1063, 1065), [1069, 1072, 1076]),
                 8: s.ode(8, (1098, 1101), [1105, 1109]),
                 9: ode9_c2,
             }},
        ],
        # Printed "Sessional Hymn, in Tone V"; ODS vol. III names the hymn at this place a hypakoe.
        'sessional_ode3': [
            t(937, 940, 'Ode III sessional', sl=936, label='plain'),
        ],
        # Printed "Exapostilarion: Spec. Mel.: ..." on one line, and "(Thrice)".
        'exapostilarion': t(1205, 1207, 'Exapostilarion', sourceLabel=s.raw(1204)),
        'praises_rubric': r(1208, 1208, 'Praises rubric'),
        'praises': s.seq(1209, [1210, 1212, 1215, 1221], 'Praises', label='plain',
                         first={'tone': 1, 'composer': 'Patriarch Germanus'}),
        'praises_glory': t(1223, 1226, 'Praises Glory', sl=1222, composer='Anatolius'),
        'praises_closer': t(1229, 1233, 'Praises Both now', sl=1228, type='of_the_feast', composer='Anatolius'),
        'great_doxology_rubric': r(1234, 1234, 'Great Doxology. Troparion of the feast, in Tone I'),
        'closing_rubric': r(1240, 1240, 'Litanies. Dismissal. First Hour'),
    }
    s.mark(1204)

    R1 = 'Refrain: Through the prayers of the Theotokos, O Savior, save us!'
    for a in (1246, 1248, 1250, 1253, 1255):
        assert s.raw(a) == R1, (a, s.raw(a))
    for a in (1258, 1261, 1264, 1267):
        assert s.raw(a).startswith('Refrain: O Son of God Who wast baptized in the Jordan'), (a, s.raw(a))
    for a in (1286, 1289, 1292):
        assert s.raw(a) == 'When Thou wast baptized in the Jordan, O Lord ...', (a, s.raw(a))
    assert (s.raw(1243), s.raw(1256), s.raw(1276)) == ('ANTIPHON I', 'ANTIPHON II', 'ANTIPHON III')
    s.mark(1243, 1256, 1276)
    ant1 = [verse(1244, 1245, 'Antiphon 1 verse 1'), *s.mix([('ref', 1246, 1246)], 'Antiphon 1'),
            verse(1247, 1247, 'Antiphon 1 verse 2'), *s.mix([('ref', 1248, 1248)], 'Antiphon 1'),
            verse(1249, 1249, 'Antiphon 1 verse 3'), *s.mix([('ref', 1250, 1250)], 'Antiphon 1'),
            verse(1251, 1252, 'Antiphon 1 verse 4'), *s.mix([('ref', 1253, 1253)], 'Antiphon 1'),
            rub(1254, 1254, 'Glory, Both now'), *s.mix([('ref', 1255, 1255)], 'Antiphon 1')]
    ant2 = [verse(1257, 1257, 'Antiphon 2 verse 1'), *s.mix([('ref', 1258, 1259)], 'Antiphon 2'),
            verse(1260, 1260, 'Antiphon 2 verse 2'), *s.mix([('ref', 1261, 1262)], 'Antiphon 2'),
            verse(1263, 1263, 'Antiphon 2 verse 3'), *s.mix([('ref', 1264, 1265)], 'Antiphon 2'),
            verse(1266, 1266, 'Antiphon 2 verse 4'), *s.mix([('ref', 1267, 1268)], 'Antiphon 2'),
            rub(1269, 1269, 'Glory, Both now, Amen'), plain(1270, 1274, 'O only-begotten Son')]
    # The troparion is printed whole after the first verse, with no label; after each other
    # verse it is named by its first words.
    ant3 = [verse(1277, 1278, 'Antiphon 3 verse 1'),
            plain(1279, 1283, 'Antiphon 3: the Troparion'),
            verse(1284, 1285, 'Antiphon 3 verse 2'), rub(1286, 1286, 'The Troparion, by its first words'),
            verse(1287, 1288, 'Antiphon 3 verse 3'), rub(1289, 1289, 'The Troparion, by its first words'),
            verse(1290, 1291, 'Antiphon 3 verse 4'), rub(1292, 1292, 'The Troparion, by its first words')]

    liturgy = {
        'order': ['antiphons', 'entrance_verse', 'troparion', 'kontakion', 'trisagion_replacement',
                  'trisagion_replacement_closing', 'prokeimenon', 'prokeimenon_verse', 'epistle',
                  'alleluia', 'alleluia_verse', 'gospel', 'megalynarion_rubric', 'megalynarion_refrain',
                  'megalynarion', 'communion_verse', 'closing_rubric'],
        'antiphons': {'first': ant1, 'second': ant2, 'third': ant3},
        'entrance_verse': t(1293, 1294, 'Entry verse (Introit)', pre='Introit: '),
        # The troparion follows the entry verse at once, with no rubric; the kontakion's label
        # is "Glory ..., Both now ..., Kontakion of the feast, in Tone IV:".
        'kontakion': lit_kont,
        # Printed "(Thrice)".
        'trisagion_replacement': t(1304, 1305, 'As many as have been baptized', pre='Instead of the Trisagion: '),
        'trisagion_replacement_closing': [
            lead(1306, 1306, 'Glory, Both now: Have put on Christ', 'Glory..., Both now ..., Amen. ', ['glory', 'both_now']),
            plain(1307, 1307, 'As many as have been baptized, once more'),
        ],
        'prokeimenon': t(1308, 1309, 'Liturgy Prokeimenon', pre='Prokeimenon, in Tone IV: ', tone=4),
        'prokeimenon_verse': verse(1310, 1312, 'Liturgy Prokeimenon verse'),
        'epistle': s.reading(1313, 1324, 'Epistle', 'EPISTLE TO TITUS,', '§ 302 (TIT. 2:11-14; 3: 4-7)',
                             {'book': 'Titus', 'chapter': 2, 'verses': '2:11-14; 3:4-7', 'pericope_number': 302}),
        'alleluia': t(1325, 1326, 'Alleluia', pre='Alleluia, in Tone IV: ', tone=4),
        'alleluia_verse': verse(1327, 1328, 'Alleluia verse'),
        'gospel': s.reading(1329, 1337, 'Gospel', 'GOSPEL ACCORDING TO MATTHEW,', '§ 6 (MT. 3: 13-17)',
                            {'book': 'Matthew', 'chapter': 3, 'verses': '13-17', 'pericope_number': 6}),
        'megalynarion_rubric': r(1338, 1338, 'Instead of "It is truly meet": the Refrain and Irmos of Ode IX'),
        'megalynarion_refrain': t(1339, 1340, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        # Printed "Irmos:": the irmos of Ode IX of Canon I.
        'megalynarion': t(1341, 1345, 'Irmos of Ode IX of Canon I, at Liturgy', pre='Irmos: '),
        'communion_verse': t(1346, 1347, 'Communion Verse', pre='Communion Verse: '),
        'closing_rubric': r(1348, 1349, 'At the festal meal'),
    }
    assert same(liturgy['megalynarion'], ode9_c1['irmos']), 'Liturgy irmos differs from Ode IX'
    assert same(liturgy['megalynarion_refrain'], ode9_c1['preface'][1]), 'Liturgy refrain differs from Ode IX'

    entry = {
        'kind': 'feast',
        'feast_ref': 'theophany',
        'name': None,
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': 'great_feast',
        'fekula_section': '2F',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('GREAT FEAST OF THE LORD. The order of the day is ODS vol. III ods3-0106-any (pp. 133-136), which '
                 'states no rank; `great_feast` is the word for a feast of the Twelve. THE FILE PRINTS NO LITTLE '
                 'VESPERS. GREAT VESPERS here is the Vespers of the Eve: 8 stichera (four, each Twice), the '
                 'Entrance with the Gospel, thirteen lessons with a troparion, verses and refrains after the third '
                 'and the sixth (`readings`, `readings_troparia_1`, `readings_2`, `readings_troparia_2`, '
                 '`readings_3`), then the prokeimenon, Epistle, Alleluia, Gospel (with the dialogue printed before '
                 'and after it) and communion verse of the Liturgy of St. Basil joined to it. The lessons print no '
                 'references; they are the ones ODS vol. III appoints (identified, not collated). THE GREAT '
                 'BLESSING OF WATERS (pp. 10-18) is a part of its own, `blessing_of_waters` (ruled by Bill, 27 Dec '
                 '2026): troparia, three lessons, prokeimenon, Epistle, Alleluia, Gospel, then `rite`, one list in '
                 'print order of the litany, the prayers, the troparion, the sticheron and Psalm 33, each line a '
                 'speaker says labelled `dialogue` with the speaker as its printed label. Its lessons print no '
                 'references and ODS gives none: the references there are the encoder\'s, on the worklist, NOT from '
                 'a project source. No service of the tool uses the rite. GREAT COMPLINE is stored in `compline`: '
                 'troparion, kontakion, five Litiya stichera, the Aposticha, the troparion Thrice, and Psalm 33 as '
                 'far as it is printed; no service of the tool uses it. The troparion at the opening of Great '
                 'Compline (p19) is in ANOTHER WORDING than the six other sites and is stored there as printed; the '
                 'six print "When Thou, wast baptized", with a comma. MATINS: Polyeleos and a Magnification; after '
                 'Psalm 50 its own Glory and Both now; two canons, of Cosmas and of John of Damascus, in Tone II; a '
                 'double katavasia; a sessional hymn after Ode III (ODS calls it a hypakoe); the kontakion and ikos '
                 'after Ode VI; at Ode IX no Magnificat but refrains for two choirs, stored in the odes where they '
                 'are printed; Katavasia II reads "O most pure Bride" where the irmos has "O all-pure Bride". '
                 'LITURGY: three antiphons (`antiphons`), an entry verse, "As many as have been baptized", and in '
                 'place of "It is truly meet" the first refrain with the irmos of Ode IX of CANON I (ODS vol. III '
                 'names the irmos of Canon II there, as at the Nativity: Q-0024).'),
        'troparion': troparion, 'kontakion': kontakion, 'ikos': ikos,
        'great_vespers': great_vespers, 'blessing_of_waters': blessing, 'compline': compline,
        'matins': matins, 'liturgy': liturgy,
    }
    return s, entry, ['identity', 'great_vespers', 'blessing_of_waters', 'compline', 'matins', 'liturgy']
