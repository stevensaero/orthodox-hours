# 01-01A.pdf — AKATHIST HYMN TO OUR FATHER AMONG THE SAINTS BASIL THE GREAT, ARCHBISHOP OF
# CAESAREA IN CAPPADOCIA. A FILE FOR THE READING VIEW ONLY (encoding_rule_v2.md 1.9; ruled by
# Bill 26 and 27 Dec 2026): an entry of kind `office`, its whole text in the part `office`.
# Thirteen kontakia and twelve ikoi, Ikos I and Kontakion I printed again at the end, then
# three prayers. EACH SALUTATION ("Rejoice, ...") IS ITS OWN LINE (Bill, 27 Dec 2026).
# Boundaries are found from the printed headings and the word that opens each salutation.
import re
from daily_lib import Src

def build():
    s = Src('01-01A')
    t = s.t
    last = len(s.lines)
    is_page = lambda n: s.lines[n - 1].startswith('===== PAGE')
    HEAD = re.compile(r'^(KONTAKION|IKOS) [IVX]+$')

    # The headings, in print order.
    heads = [n for n in range(5, 398) if not is_page(n) and HEAD.match(s.raw(n))]
    assert [s.raw(n) for n in heads[:4]] == ['KONTAKION I', 'IKOS I', 'KONTAKION II', 'IKOS II'], heads[:4]
    assert len(heads) == 27 and s.raw(heads[-2]) == 'IKOS I' and s.raw(heads[-1]) == 'KONTAKION I', len(heads)
    assert s.raw(368).startswith('This Kontakion is chanted thrice') and s.raw(398) == 'PRAYERS TO THE HOLY HIERARCH BASIL THE GREAT'
    s.mark(398)

    def stanza(h, end):
        """The lines of one kontakion or ikos, from its heading to `end`: the body first, then
        each salutation; a line that does not open with "Rejoice," continues the item above."""
        rows = [n for n in range(h + 1, end + 1) if not is_page(n)]
        groups, cur = [], [rows[0]]
        for n in rows[1:]:
            if s.raw(n).startswith('Rejoice,'):
                groups.append(cur); cur = [n]
            else:
                cur.append(n)
        groups.append(cur)
        out, name = [], s.raw(h).title().replace('Ii', 'II').replace('Iii', 'III')
        for i, g in enumerate(groups):
            # A group broken by a page is given in its two runs; none is, in this file.
            assert all(not is_page(n) for n in range(g[0], g[-1] + 1)), ('a page falls inside an item', g)
            if i == 0 and not s.raw(g[0]).startswith('Rejoice,'):
                out.append(t(g[0], g[-1], '%s (%d)' % (s.raw(h), h), sl=h, device=False, label='plain'))
            else:
                out.append(t(g[0], g[-1], '%s, salutation at line %d' % (s.raw(h), g[0]), device=False, label='refrain'))
        return out

    akathist = []
    for i, h in enumerate(heads):
        end = (heads[i + 1] - 1) if i + 1 < len(heads) else 397
        if s.raw(h) == 'KONTAKION XIII':
            end = 367
        akathist += stanza(h, end)
        if s.raw(h) == 'KONTAKION XIII':
            akathist.append(t(368, 368, 'Rubric: this Kontakion thrice; Ikos I and Kontakion I repeated', device=False, label='rubric'))

    prayers = []
    ph = [n for n in range(399, last + 1) if not is_page(n) and re.match(r'^PRAYER [IVX]+\.$', s.raw(n))]
    assert [s.raw(n) for n in ph] == ['PRAYER I.', 'PRAYER II.', 'PRAYER III.'], ph
    for i, h in enumerate(ph):
        end = (ph[i + 1] - 1) if i + 1 < len(ph) else last
        while is_page(end) or not s.raw(end).strip():
            end -= 1
        prayers.append(t(h + 1, end, s.raw(h), sl=h, device=False, label='dialogue'))

    entry = {
        'kind': 'office',
        'name': None,
        'title': s.node(s.raw(3, 4), 3, 'title', sourceLabel=s.raw(2)),
        'rank': None,
        'fekula_section': None,
        'oca_primary': False,
        'source_file': s.file,
        'note': ('THE AKATHIST TO ST. BASIL THE GREAT: a file for the reading view only (encoding_rule_v2.md 1.9; '
                 'ruled by Bill, 26 and 27 Dec 2026). It is none of the tool\'s services: no rank, no Fekula '
                 'section, and the Hours tool never offers it. Thirteen kontakia and twelve ikoi in print order, '
                 'each salutation ("Rejoice, ...") stored as a line of its own; after Kontakion XIII the rubric '
                 '"This Kontakion is chanted thrice; whereupon Ikos I and Kontakion I are repeated", and Ikos I and '
                 'Kontakion I printed again; then three prayers to the hierarch, stored with the label `dialogue`.'),
        'office': {'order': ['akathist', 'prayers'], 'akathist': akathist, 'prayers': prayers},
    }
    return s, entry, ['identity', 'office']
