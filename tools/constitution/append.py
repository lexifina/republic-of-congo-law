"""Recreate constitution/charte-de-l-unite-nationale/ (Charte de l'Unité nationale, 1991).

    python -X utf8 tools/constitution/append.py [--pdf charte.pdf] [--repo .]

The Charte de l'Unité nationale was adopted by the Conférence nationale souveraine and printed in the Journal
officiel de la République du Congo (September 1991). The Secrétariat général du Gouvernement publishes that
three-page scan at SOURCE. The scan has no text layer: it was read with Tesseract (fra) in two passes, one per
column, and every word on which the passes disagreed was settled against the page image. The resulting text is
kept below (one paragraph per line, as printed, original spelling kept; letters lost at the cut right edge of the
scan are given in [brackets]).

With --pdf (or with network access) the script checks the scan's sha256 against PDF_SHA256 before writing.
It writes the files only; the commit is made by hand as described in the folder's README.md.
"""
import argparse
import hashlib
import os
import sys
import urllib.request

SOURCE = "https://sgg.cg/textes-officiels/autres/1991/congo-charte-unite-nationale-29-05-1991.pdf"
PDF_SHA256 = "959657ff6e1979b9af851d8cc75921e1cf5ff757166cfb99b99e161b3571d08b"
FOLDER = "constitution/charte-de-l-unite-nationale"

FILES = {
    "preambule.md": """# PREAMBULE

La présente CHARTE DE L'UNITE NATIONALE consacre la volonté des groupes éthniques composant la population congolaise de vivre ensemble en tant que Nation Congolaise unie.

Le Tribalisme et le "Régionalisme" en tant que pratiques élaborées qui exploitent les diversités ethno-linguistiques a des fins politiques apparaissent comme obstacles à l'Unité Nationale.

Voilà pourquoi la Charte de l'Unité Nationale voudrait aider les Congolais à vivre fraternellement, dans un dépassement dialectique, leurs rapports sociaux et communautaires, leurs anciennes solidarités pertubées par la pratique néfaste de ce qu'il est convenu d'appeler Tribalisme. Cette Charte serait sans objet, sans portée, inéfficace si elle ne s'appuyait sur la connaissance des lignes de fait de notre histoire ancienne commune, et des traits culturels fondamentaux communs à l'ensemble des groupes culturels qui constituent le corps social de l'ETAT Congolais.

Les Congolais ont un fond commun de noms de personnes, qui, autant que la langue, laissent éclater le rapport de proche parenté liant toutes les communautés culturelles de l'ETAT Congolais. Or le nom de personne (anthroponyme) est la mémoire de l'histoire du groupe. Il en exprime la vision du monde.

L'histoire qui est la geste des Hommes et la réflexion des Hommes sur leur geste, peut aider, doit aider à retrouver et à réchauffer leurs solidarités anciennes. L'histoire doit nous aider à retrouver notre origine commune, notre racine commune, et finalement, l'âme, le principe spirituel qui sont le ciment essentiel de l'Unité Nationale.

La Conférence Nationale proclame la présente Charte de l'Unité Nationale comme idéal commun à atteindre par notre peuple afin que tous les individus et tous les organes de notre société se chargent par l'enseignement, l'éducation et la pratique sociale, d'en respecter les dispositions et d'en assurer progressivement la reconnaissance en ayant constamment à l'esprit, les dispositions qu'elle comporte.
""",
    "chapitre-01.md": """# CHAPITRE PREMIER

## DE L'UNITE NATIONALE

La Nation Congolaise est notre bien suprême. Elle est Une et Indivisible.

L'égalité en droit et en devoirs de tous les citoyens congolais est garantie par la Constitution de la République qui supprime les obstacles entravant l'épanouissement de la personne Humaine et empêchant la participation effective de tous à la vie politique, économique, sociale, spirituelle et culturelle.

Les communautés ethno-linguistiques qui composent la Nation Congolaise participent à la souveraineté nationale, à la consolidation de l'indépendance et à la sauvegarde de l'intégrité territoriale.

La dialectique entre la conscience d'appartenance à une communauté ethnique et le sentiment national ne sont pas antagonistes mais complémentaires tout en consacrant la primauté au sentiment national.

Le règlement des difficultés de cohabitation qui peuvent surgir entre groupes ethniques se fera sur la base des trois axes :

- L'élimination de toute tendance à l'hégémonie ;
- La protection des minorités ethniques ;
- La bonne gestion du patrimoine national.

L'Unité Nationale est une condition nécessaire pour que le Peuple Congolais puisse assumer sa mission historique, faire face aux défis du futur et s'assurer le succès sans risque de déviation, ni d'inertie.
""",
    "chapitre-02.md": """# CHAPITRE II

## DU TRIBALISME

Le tribalisme est l'ensemble de pratiques, de conduites et de comportements inspirés par l'attachement de l'individu à son groupe et la représentation qu'il s'en fait ; il est le fruit du sous-développement, de l'égocentrisme et de l'ignorance.

Cependant "la tribalité" exprime l'attachement de l'individu à son groupe ethnique. C'est donc la manifestation des valeurs culturelles d'une communauté ethnique déterminée.

Au plan politique, le tribalisme prend la forme d'une gestion du pouvoir par un groupe d'individus. C'est la recherche de l'hégémonie, la manipulation politique par des groupes de pression qui prennent des décisions en lieu et place des institutions légalement établies.

Au plan économique, le tribalisme retarde le développement de la nation.

Au plan social, le tribalisme suscite des complexes, sources d'inégalité, d'intolérance, d'injustice, de népotisme et de laxisme.

Au Plan Culturel, le tribalisme suppose la supériorité d'une culture ethnique sur les autres et la tendance à entretenir des velléités de domination d'un groupe sur les autres.
""",
    "chapitre-03.md": """# CHAPITRE III

## DU REGIONALISME

Le Régionalisme est un ensemble de pratiques, conduites et comportements exprimant l'appartenance à une même région aux fins d'en tirer un profit quelconque.

Au triple Plan Politique Economique et Socio-Culturel, le Régionalisme développe et multiplie sur un espace plus grand, les phénomènes du tribalisme.
""",
    "chapitre-04.md": """# CHAPITRE IV

## DE LA STRATEGIE DE LUTTE POUR RENFORCER L'UNITE NATIONALE

Dans le cadre du renforcement de l'Unité Nationale, les Pouvoirs Publics, les Groupements Politiques et Associations, les Confessions Religieuses et l'ensemble de la Communauté Nationale doivent contribuer :

- à la défense de la Souveraineté Nationale ;
- à la consolidation de l'Indépendance Nationale ;
- à la sauvegarde de l'Unité Nationale et de l'Intégrité Territoriale ;
- à la protection de la forme Républicaine et au caractère laïc de l'ETAT ;
- à la défense de la Démocratie ;
- à la protection des Libertés Publiques et Individuelles.

La lutte contre le tribalisme et le régionalisme doit avoir pour objectif principal, le renforcement de l'Unité Nationale.

L'ETAT doit opter pour une politique affirmée concernant la distribution des Postes Administratifs et la composition des Instances Nationales représentatives.

Le recours à des examens et concours constitue un élément de transparence pour enrayer le favoritisme.

Des dispositions institutionnelles doivent être prises en vue de lutter contre l'hégémonie d'une communauté ethnique sur les autres.

L'ETAT a le devoir d'assurer la protection et la défense des minorités ethniques.

Des mesures relatives à la solidarité nationale et à l'intégration régionale s'imposent.

La création d'une seconde chambre parlementaire où sont représentées les différentes régions du pays.

Une nouvelle Politique de décentralisation financiere s'impose notamment en matière de crédits d'investissement qui doivent être gérés par les Régions.

Les voies de communications sont un facteur actif d'échanges et de connaissances inter-ethniques.

Le brassage de la jeunesse doit être favorisé par le Service National Obligatoire, les internats scolaires et universitaires et les colonies de vacances inter-régions.

La Nation Congolaise doit tirer profit de notre diversité culturelle qui favorise l'éclosion de notre véritable culture nationale, à travers l'organisation des symposiums, festivals, colloques.

L'ETAT a le devoir d'assurer la promotion des Langues Nationales véhiculaires et de favoriser l'alphabétisation dans nos langues nationales.

L'ETAT doit lever l'hypothèque qui pèse sur les langues e[n] faisant obligation aux dirigeants de l' Administartion et de l[a] Politique de parler correctement les langues nationales.

La Présente Charte se propose de lancer et consolider un[e] dynamique de la Nation Congolaise, intégrant toutes le[s] valeurs unificatrices de la langue, de la culture et de l'Economie nationales pour bâtir un CONGO réellement uni, indivisible et souverain.

La Présente CHARTE DE L'UNITE NATIONALE engage tous les Individus et tous les organes de la Société Congolaise à e[n] assurer, par l'enseignement et l'éducation, la reconnaissance le respect et l'application.

La Présente CHARTE DE L'UNITE NATIONALE, adoptée pa[r] la Conférence Nationale sera publiée au Journal Officiel comme Loi de l'ETAT.
""",
    "signatures.md": """# Signatures

Fait à Brazzaville, le 29 juillet 1991

Pour la Conférence Nationale,
Le Président du Présidium,

Monseigneur Ernest KOMBO.-
""",
}


def check_pdf(path):
    if path:
        data = open(path, "rb").read()
    else:
        req = urllib.request.Request(SOURCE, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
    got = hashlib.sha256(data).hexdigest()
    if got != PDF_SHA256:
        sys.exit(f"source changed: sha256 {got}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--no-check", action="store_true")
    a = ap.parse_args()
    if not a.no_check:
        check_pdf(a.pdf)
    out = os.path.join(a.repo, FOLDER)
    os.makedirs(out, exist_ok=True)
    for name, text in FILES.items():
        with open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print(f"wrote {len(FILES)} files to {FOLDER}")


if __name__ == "__main__":
    main()
