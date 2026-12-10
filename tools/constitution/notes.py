"""Write constitution/notes.json: the UN human-rights treaties the Republic of the Congo has ratified.

    python -X utf8 tools/constitution/notes.py        # stdlib only

The Preamble declares an integral part of the Constitution the principles of "tous les textes nationaux et
internationaux pertinents dûment ratifiés, relatifs aux droits humains", without naming them. The texts it names
(UN Charter, Universal Declaration, African Charter, the 1991 charters) are held in international/ and elsewhere;
for the open-ended rest this records, under "ratified", the United Nations human-rights treaties, protocols and
procedures the Republic of the Congo has signed and ratified or acceded to, as the treaty bodies' ratification
status page of the Office of the High Commissioner for Human Rights gives them (OHCHR). Their texts are not held.
"""
import html
import json
import re
import urllib.request
from pathlib import Path

OHCHR = 'https://tbinternet.ohchr.org/_layouts/15/TreatyBodyExternal/Treaty.aspx?CountryID=39&Lang=EN'


def ratified():
    req = urllib.request.Request(OHCHR, headers={'User-Agent': 'Mozilla/5.0'})
    page = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
    out = []
    for row in re.findall(r'<tr[^>]*>(.*?)</tr>', page, re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
             for x in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]
        if len(c) > 6 and c[0] == 'Congo' and re.search(r'\d{4}', c[6]):
            out.append({"treaty": c[3], "abbreviation": c[4],
                        "signature": c[5] if re.search(r'\d{4}', c[5]) else None,
                        "ratification_or_accession": c[6], "source": OHCHR})
    assert out, 'no rows read'
    return out


def main():
    out = Path('constitution') / 'notes.json'
    data = {"status": [], "notes": [], "ratified": ratified()}
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(out, len(data['ratified']), 'ratified instruments')


if __name__ == '__main__':
    main()
