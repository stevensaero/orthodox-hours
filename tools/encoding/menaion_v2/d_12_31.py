# 12-31.pdf — APODOSIS OF THE NATIVITY OF CHRIST (3 pages). The file prints a rubric
# ("we chant everything as set forth on the Feast", with its exceptions) and the
# Liturgy; the commemoration of the Venerable Melania "is transferred to December
# 30th, because of the Apodosis". Boundaries read off the extracted page, 24 Dec 2026.
from daily_lib import Src

FE = 'feast'

def build():
    s = Src('12-31')
    t, r = s.t, s.r
    s.mark(13)
    # The troparion and kontakion of the feast are printed once, at Liturgy: the entry's own.
    # Tagged `saint='feast'`: that tag is how the resolvers know a feast's hymn.
    troparion = t(31, 34, 'Troparion of the feast', sl=30, saint=FE)
    kontakion = t(36, 39, 'Kontakion of the feast', sl=35, saint=FE)

    liturgy = {
        'order': ['beatitudes_rubric', 'beatitudes', 'troparion', 'kontakion', 'prokeimena', 'epistles',
                  'alleluias', 'gospels', 'megalynarion_rubric', 'megalynarion_refrain', 'megalynarion',
                  'communion_verses'],
        # "6 Troparia, from ODE IX of both canons of the feast": five are printed, the fourth Twice.
        'beatitudes_rubric': r(14, 14, 'Beatitudes rubric'),
        'beatitudes': s.mix([('t', 15, 17), ('t', 18, 20), ('t', 21, 23), ('t', 24, 26), ('t', 27, 29)], 'Beatitude'),
        'prokeimena': [
            t(41, 42, 'Prokeimenon', pre='The Prokeimenon, in the VIII Tone: ', tone=8, saint=FE),
            t(43, 44, 'Prokeimenon verse', pre='Verse: ', label='refrain', saint=FE),
        ],
        'epistles': [s.reading(45, 59, 'Epistle', 'EPISTLE TO THE HEBREWS', '(8:7-13)',
                               {'book': 'Hebrews', 'chapter': 8, 'verses': '7-13'})],
        'alleluias': [
            t(60, 61, 'Alleluia', pre='Alleluia, in Tone I: ', saint=FE),
            t(62, 63, 'Alleluia verse', pre='Verse: ', label='refrain', saint=FE),
        ],
        'gospels': [s.reading(64, 79, 'Gospel', 'GOSPEL ACCORDING TO ST. MARK', '(8:11-21)',
                              {'book': 'Mark', 'chapter': 8, 'verses': '11-21'})],
        'megalynarion_rubric': r(81, 81, 'In place of Meet it is'),
        'megalynarion_refrain': t(82, 83, 'Refrain before the festal Irmos', pre='Refrain: ', label='refrain'),
        # Printed "Katavasia:": the irmos of Ode IX of the first canon of the feast.
        'megalynarion': t(84, 87, 'Irmos of Ode IX of the feast, at Liturgy', pre='Katavasia: '),
        'communion_verses': [
            t(88, 89, 'Communion Verse of the Feast', pre='Communion Verse of the Feast: ', label='of_the_feast', saint=FE),
        ],
    }

    entry = {
        'kind': 'apodosis',
        'feast_ref': 'nativity_christ',
        # Hand-entered: no saint is kept; the page transfers the Venerable Melania to 30 December.
        'name': None,
        'title': s.node(s.raw(3), 3, 'title', sourceLabel=s.raw(2)),
        'preface_rubric': r(4, 12, 'Melania transferred; the apodosis rubric'),
        'rank': 'doxology',
        'fekula_section': '2G3',
        'oca_primary': True,
        'source_file': s.file,
        'note': ('THE APODOSIS OF THE NATIVITY. The file prints no Vespers and no Matins: its rubric says "except for '
                 'the Litiya, the Readings, and the Antiphons, we chant everything as set forth on the Feast of the '
                 'Nativity", with 6 stichera at Lord I have cried, the aposticha "from Great Compline", and Matins '
                 'without the Gospel, the Magnification and the Polyeleos; "the service structure for when the '
                 'apodosis falls on a weekend can be found in the Typicon". THE TOOL HAS NOTHING TO SERVE FOR VESPERS '
                 'OR THE HOURS FROM THIS FILE ALONE: the hymns are those of 12-25, which the tool does not hold yet, and the rule that '
                 'draws them from the feast is not built. The commemoration of the Venerable Melania "is transferred '
                 'to December 30th". Section: Fekula 2G3 (the apodosis of a feast of the Lord), and `doxology` as the '
                 '25 November apodosis was ranked; ODS vol. III has an order for 31 December only as a Sunday '
                 '(ods3-1231-sun, pp. 108-110), not entered. At Liturgy: the rubric appoints 6 Beatitude troparia from '
                 'Ode IX of both canons of the feast (five are printed, the fourth marked Twice); the troparion and '
                 'kontakion of the feast; a prokeimenon, Epistle, Alleluia and Gospel; "In place of Meet it is" a '
                 'refrain and the irmos, printed "Katavasia"; the communion verse of the feast.'),
        'troparion': troparion, 'kontakion': kontakion,
        'liturgy': liturgy,
    }
    return s, entry, ['identity', 'liturgy']
