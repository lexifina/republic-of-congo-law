# Charte de l'Unité nationale (1991)

Reference text named by the Constitution (Préambule de la Constitution du 25 octobre 2015, `constitution/preambule.md`:
« Déclare partie intégrante de la présente Constitution, les principes fondamentaux proclamés et garantis par :
[...] - la Charte de l'Unité nationale et la Charte des droits et des libertés du 29 mai 1991 »). It is held here
because the Constitution incorporates its principles.

- Instrument: Charte de l'Unité nationale, adopted by the Conférence nationale souveraine (Brazzaville, 1991) and
  published in the Journal officiel de la République du Congo, September 1991, "comme Loi de l'ETAT".
- Date: the Constitution and the Secrétariat général du Gouvernement date it 29 May 1991 (its adoption); the printed
  text closes "Fait à Brazzaville, le 29 juillet 1991". The commit is dated on 29 May 1991.
- Text: the Journal officiel scan published by the Secrétariat général du Gouvernement,
  <https://sgg.cg/textes-officiels/autres/1991/congo-charte-unite-nationale-29-05-1991.pdf>, retrieved 2026-12-10;
  sha256 `959657ff6e1979b9af851d8cc75921e1cf5ff757166cfb99b99e161b3571d08b`.
- Files: `preambule.md`, `chapitre-01.md` to `chapitre-04.md` (the Charte has chapters, not articles; one paragraph
  per line), `signatures.md`. Spelling is kept as printed. Letters lost at the cut right edge of the scan are
  supplied in [brackets].
- Method: the scan has no text layer; it was read column by column with OCR in two passes, and every word on which
  the passes disagreed was checked against the page image.
- Not held: the Charte des droits et des libertés of 1991, also named by the Preamble; no official copy of it was
  found online.
- Reproduce: `python -X utf8 tools/constitution/append.py --repo .`
