# -*- coding: utf-8 -*-
"""Essais de l'extracteur de veille_plf.py sur des formules du compte rendu officiel (05/11/2026 ; Senat, 19/11/2026).
Une formule connue s'integre ; une formule inconnue autour d'un article suivi devient un ticket, jamais une entree ;
un article d'un autre texte (hors troncon du projet de loi de finances) ne compte pas. Au Senat, la page se lit par sa
structure (intitule du point, mention d'article, navigation) ; une formule inconnue BLOQUE la seance ; une page publiee
par morceaux n'est pas lue (30/11/2026)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import veille_plf as V  # noqa: E402

TETE = "2. Projet de loi de finances pour 2027 Seconde partie (suite) "
FIN = " 3. Ordre du jour de la prochaine séance Prochaine séance, demain, à neuf heures : Suite de la discussion de la seconde partie du projet de loi de finances pour 2027. La séance est levée."


def essai(corps, suivis={84, 34}):
    return V.extraire("Sommaire " + TETE + "Ordre du jour de la prochaine séance " + TETE + corps + FIN, set(suivis), 2027)


# ---------------------------------------------------------------- Senat : page du compte rendu integral, balisage reel
def page(*points):
    """points : (intitule, [paragraphes HTML]). Meme balisage que la page du Senat (titre_S1, mention_article, navigation,
    parentheses coupees en <span>)."""
    h = ['<html><body><h1 class="page-title">Séance du 25 novembre 2026</h1><!-- START : cri --><div id="cri">']
    for k, (titre, pars) in enumerate(points):
        h.append('<p>%d</p><div align=\'right\'><a class=\'link\' href=\'/dossierleg/%s.html\'><img alt="x"></a></div>'
                 % (k + 1, "pjlf2027" if "Loi de finances pour 2027" in titre else "pjl26-autre"))
        h.append('<p class="titre_S1" id="par_%d">%s</p>' % (k, titre))
        h += pars
    h.append("</div><!-- END cri --></body></html>")
    return "\n".join(h)


def art(n, dossier="pjlf2027"):
    return ['<p class="mention_article">Article&#160;%s</p>' % n,
            "<div align='right'><a class='link' href='/dossierleg/%s.html'><img alt=\"x\"></a></div>" % dossier]


PAR = '<p><span class="info_entre_parentheses">(L</span><span class="info_entre_parentheses">&#8217;</span>' \
      '<span class="info_entre_parentheses">article %s est adopt</span>&#233;.)</p>'


def sen(html_, suivis={34, 35, 36, 37, 84}, amdts=None):
    return V.extraire_senat(V.lignes_senat(html_), set(suivis), 2027, amdts or {})


def main():
    echecs = []

    def ok(cond, nom):
        if not cond:
            echecs.append(nom)

    r = essai("Je mets aux voix les amendements de suppression. (L’article 84 est supprimé.)")
    ok([(a["article"], a["statut"]) for a in r["articles"]] == [(84, "supprime")], "suppression")
    ok(r["articles"][0]["citation"] == "(L’article 84 est supprimé.)", "citation verbatim")
    r = essai("(L’article 84, amendé, est adopté.)")
    ok([(a["article"], a["statut"]) for a in r["articles"]] == [(84, "adopte_modifie")], "adopte modifie")
    r = essai("(L’article 84 n’est pas adopté.)")
    ok([(a["article"], a["statut"]) for a in r["articles"]] == [(84, "non_adopte")], "non adopte")
    r = essai("(L’article 84 est réservé.)")
    ok(r["articles"] == [] and r["inconnus"] == ["(L’article 84 est réservé.)"], "formule inconnue -> ticket")
    r = essai("(L’article 12 est adopté.)")
    ok(r["articles"] == [] and r["inconnus"] == [], "article non suivi ignore")
    r = V.extraire("1. Projet de loi de financement de la sécurité sociale (L’article 84 est supprimé.)" + FIN, {84}, 2027)
    ok(r["articles"] == [], "autre texte ignore")
    r = essai("(L’ensemble de la première partie du projet de loi de finances pour 2027 est adopté.)")
    ok(r["premiere"] and r["premiere"]["statut"] == "adoptee", "premiere partie adoptee")
    r = essai("L’ensemble de la première partie du projet de loi de finances pour 2027 n’est pas adopté.")
    ok(r["premiere"] and r["premiere"]["statut"] == "rejetee", "premiere partie rejetee -> ticket")
    ok(essai("x")["prochaine"].startswith("Prochaine séance, demain"), "ordre du jour suivant")
    # 19/11/2026 : « ainsi rédigé » dans la parenthese d'un amendement, a l'Assemblee : ticket, plus jamais un silence.
    r = essai("(L’amendement no 12 est adopté ; en conséquence, l’article 34 est ainsi rédigé.)")
    ok(r["articles"] == [] and r["inconnus"] == ["en conséquence, l’article 34 est ainsi rédigé"], "AN ainsi redige -> ticket")
    r = essai("(L’amendement no 12 est adopté ; en conséquence, l’article 34 bis est supprimé.)")
    ok(r["inconnus"] == [], "AN article 34 bis n'est pas le 34")

    # ------------------------------------------------------------ Senat
    LF = "Loi de finances pour 2027"
    h = page((LF, ["<p>Suite de la discussion d&#8217;un projet de loi</p>"]
              + art(37) + ["<p>Mme la présidente. Je mets aux voix l&#8217;amendement n&#176;&#160;I-48.</p>",
                           '<p><span class="info_entre_parentheses">(L&#8217;amendement est adopté.)</span></p>',
                           "<p>Mme la présidente. Je mets aux voix l&#8217;article&#160;37, modifié.</p>", PAR % "&#160;37"]
              + art(35) + ["<p>Je mets aux voix les amendements identiques n<sup>os</sup>&#160;I-46 et I-725.</p>",
                           '<p><span class="info_entre_parentheses">(Les amendements sont adoptés.)</span></p>',
                           "<p>Mme la présidente. En conséquence, l&#8217;article&#160;35 est supprimé.</p>"]
              + art(36) + ["<p>Mme la présidente. En conséquence, l&#8217;article&#160;36 est ainsi rédigé.</p>"]
              + art(34) + ["<p>Je mets aux voix l&#8217;article&#160;34.</p><p>J&#8217;ai été saisie d&#8217;une demande de "
                           "scrutin public émanant du groupe Les Républicains.</p><p>Le scrutin est ouvert.</p>"
                           '<p><span class="info_entre_parentheses">(Le scrutin a lieu.)</span></p><p>Voici le résultat du '
                           "scrutin n°&#160;64&#160;:</p><p>Pour l&#8217;adoption</p><p>194</p><p>Le Sénat a adopté.</p>",
                           "<p>En conséquence, l&#8217;article&#160;34 bis est supprimé.</p>"]),
             ("Financement de la sécurité sociale pour 2027", art(35, "plfss2027") + ["<p>Je mets aux voix l&#8217;article&#160;35.</p>",
                                                                                 PAR % "&#160;35"]),
             ("Loi de finances de fin de gestion pour 2026", ["<p>En conséquence, l&#8217;article&#160;37 est supprimé.</p>"]))
    r = sen(h, amdts={"I-48": 37, "I-46": 35})
    ok([(a["article"], a["statut"]) for a in r["articles"]] == [(37, "adopte_modifie"), (35, "supprime"), (36, "redige"),
                                                                 (34, "adopte")], "Senat : quatre formules dans l'ordre")
    ok(r["articles"][0]["citation"] == "Je mets aux voix l’article 37, modifié. (L’article 37 est adopté.)", "Senat : citation (span recolles)")
    ok(sorted((a["amendement"], a["sort"]) for a in r["amendements"]) == [("I-46", "adopte"), ("I-48", "adopte")], "Senat : sort des amendements")
    ok(r["bloquants"] == [], "Senat : autres textes ignores, 34 bis n'est pas le 34 (%s)" % r["bloquants"])
    ok(r["ouverture"] == "Loi de finances pour 2027 Suite de la discussion d’un projet de loi", "Senat : intitule du point")
    r = sen(page((LF, art(84) + ["<p>Mme la présidente. Je mets aux voix l&#8217;article&#160;84.</p>",
                                 '<p><span class="info_entre_parentheses">(L&#8217;article&#160;84 est rétabli.)</span></p>'])))
    ok(r["articles"] == [] and r["bloquants"], "Senat : formule inconnue -> seance bloquee, aucune entree")
    r = sen(page((LF, art(84) + ["<p>Mme la présidente. L&#8217;article&#160;84 est réservé jusqu&#8217;après l&#8217;article 87.</p>"])))
    ok(r["articles"] == [] and r["bloquants"] == [], "Senat : reserve = ni resultat ni blocage")
    r = sen(page(("Mises au point au sujet de votes", art(37)), (LF, [])))
    ok(any("hors du point" in b for b in r["bloquants"]), "Senat : article du dossier hors du point -> blocage")
    r = sen(page((LF, ["<p>Je mets aux voix, modifié, l&#8217;ensemble de la première partie du projet de loi de finances pour"
                       " 2027.</p><p>Voici le résultat du scrutin n°&#160;81&#160;:</p><p>Le Sénat a adopté.</p>"])))
    ok(r["premiere"] and r["premiere"]["statut"] == "adoptee" and not r["bloquants"], "Senat : premiere partie adoptee")
    r = sen(page((LF, ["<p>Le Sénat va maintenant procéder au vote sur l&#8217;ensemble du projet de loi de finances pour 2027, "
                       "modifié.</p>"])))
    ok(any("ensemble" in b for b in r["bloquants"]), "Senat : vote sur l'ensemble -> blocage")
    x = V.transmission("Première lecture au Sénat Texte n° 155 (2026-2027) transmis au Sénat le 19 novembre 2026 Travaux")
    ok(x == {"numero": 155, "session": "2026-2027", "citation": "Texte n° 155 (2026-2027) transmis au Sénat le 19 novembre 2026",
             "date": "2026-11-19"}, "Senat : transmission")
    csv_ = ("sep=\nNature \tNuméro \tSubdivision \tAlinéa\tAuteur \tAu nom de \tDate de dépôt \tDispositif \tObjet \tSort \t"
            "Date de saisie du sort \tUrl amendement \tFiche Sénateur\n"
            "Amt\tII-12\tArticle 84\t\tM. X\tcommission des finances\t2026-11-20\t<p>Supprimer cet article.</p>\tO\t\t\t"
            "//www.senat.fr/amendements/2026-2027/155/Amdt_II-12.html\t\n"
            "Amt\tII-13\tArticle 84\t\tM. X\tcommission des finances\t2026-11-20\t<p>Alinéa 2</p>\tO\t\t\t//u\t\n"
            "Amt\tII-14\tArticle 84\t\tM. Y\t\t2026-11-20\t<p>Supprimer cet article.</p>\tO\t\t\t//u\t\n").encode("cp1252")
    j = V.amendements_commission(csv_, {84})
    ok([(a["amendement"], a["suppression"]) for a in j] == [("II-12", True), ("II-13", False)]
       and j[0]["url"].startswith("https://www.senat.fr/"), "Senat : amendements de la commission (Ameli)")
    idx = ('<li><a class=\'link\' href="s20261120/st20261120000.html">\nvendredi 20 novembre 2026 (séance n°&nbsp;23) </a>'
           "<ul class='list-links'>\n<li><a href='s20261120/s20261120_mono.html'>une page</a>&nbsp;version Provisoire\n</li>\n</ul>")
    L = V.seances_senat(idx)
    ok(L == [{"date": "2026-11-20", "numero": 23, "provisoire": True,
              "url": "https://www.senat.fr/seances/s202611/s20261120/s20261120_mono.html"}], "Senat : index du mois")
    lst = [{"date": "2026-11-18", "numero": 21}, {"date": "2026-11-19", "numero": 22}, {"date": "2026-11-23", "numero": 24}]
    ok(V.frontiere(lst, {"SENAT-2026-11-19", "SENAT-2026-11-23"}, "2026-11-19") == "2026-11-19", "Senat : trou dans la numerotation")
    lst[2]["numero"] = 23
    ok(V.frontiere(lst, {"SENAT-2026-11-19", "SENAT-2026-11-23"}, "2026-11-19") == "2026-11-23", "Senat : frontiere sans trou")
    ok(V.frontiere(lst, {"SENAT-2026-11-23"}, "2026-11-19") is None, "Senat : seance non lue")
    # 17/12/2026 : numero en double dans l'index (n° 31 au 4/11 et au 28/11) : la frontiere n'avancait plus.
    lst = [{"date": "2026-11-26", "numero": 29}, {"date": "2026-11-27", "numero": 30}, {"date": "2026-11-28", "numero": 31},
           {"date": "2026-11-04", "numero": 31}, {"date": "2026-11-29", "numero": 32}]
    ok(V.frontiere(lst, {"SENAT-2026-11-27", "SENAT-2026-11-28", "SENAT-2026-11-29"}, "2026-11-27") == "2026-11-29",
       "Senat : numero en double dans l'index -> la frontiere avance")
    # 30/11/2026 : page publiee par morceaux (seance du 28/11 : « (À suivre) », sans intitule de point ni navigation).
    ok(V.incomplet([("P", "Sommaire"), ("ART", "Article 35"), ("P", "(À suivre)")]), "Senat : morceau « (À suivre) » -> incomplet")
    ok(V.incomplet([("P", "(La séance est levée à minuit.)")]), "Senat : page sans signature -> incomplet")
    ok(not V.incomplet([("P", "(La séance est levée à minuit.)"), ("P", "Pour le Directeur des comptes rendus du Sénat,"),
                        ("P", "le Chef de publication")]), "Senat : page signee -> complete")
    r = sen('<html><body><!-- START : cri --><div id="cri"><p>Sommaire</p><p class="mention_article">Article&#160;35</p>'
            "<p>M. le président. En conséquence, l&#8217;article&#160;35 est supprimé.</p><p>(À suivre)</p></div>"
            "<!-- END cri --></body></html>")
    ok(r["articles"] == [] and any("hors de tout point" in b for b in r["bloquants"]), "Senat : article suivi sans intitule -> blocage")

    # ------------------------------------------------ Non-regression « C renforce » (30/11/2026) : publier ce qui change
    # Le vrai passer_tout (Assemblee et Senat) sur le vrai registre des faits, reseau simule : index du mois (seances du
    # 26 au 28/11/2026), page de la seance du 28/11, jeu des amendements vide, aucune seance de l'Assemblee.
    import copy
    import datetime as dt_
    import json
    # Registre FIGE au 30/11/2026 (derniere evolution au 26/11, frontiere au 27/11) : les essais ne dependent pas du registre
    # courant, qui avance avec la veille (verification contradictoire du 30/11, n. 13 : sur le registre reel, l'essai 3
    # echouait des le premier fait posterieur au 28/11, et la veille s'arretait a son premier pas).
    reg = json.loads((Path(__file__).parent / "temoins" / "plf_votes_2026-11-30.json").read_text(encoding="utf-8"))
    ok(35 in V.suivis(reg), "C renforce : l'article 35 est suivi (premisse des essais)")
    idx = "".join(('<li><a class=\'link\' href="s202611%02d/st202611%02d000.html">\n%d novembre 2026 (séance n°&nbsp;%d) </a>'
                   "<ul class='list-links'>\n<li><a href='s202611%02d/s202611%02d_mono.html'>une page</a></li>\n</ul>")
                  % (j, j, j, n, j, j) for j, n in ((26, 28), (27, 29), (28, 30)))
    signe = ["<p>(La séance est levée à vingt-trois heures.)</p>", "<p>Pour le Directeur des comptes rendus du Sénat,</p>",
             "<p>le Chef de publication</p>"]

    def seance(*points, fin=signe):
        h = page(*points).replace("Séance du 25 novembre 2026", "Séance du 28 novembre 2026")
        return h.replace("</div><!-- END cri -->", "\n".join(fin) + "</div><!-- END cri -->")

    def veille(html_, autres=None, index=None):
        """(fait, registre des faits apres, registre technique apres, tickets) ; le registre d'origine n'est jamais touche.
        autres : pages d'autres seances {nom de fichier : html} ; index : index du mois a la place de idx."""
        pages = dict(autres or {}, s20261128_mono=html_)

        def lire(url):
            if url.endswith("/s202611.html"):
                return (index or idx).encode("utf-8")
            for nom, h in pages.items():
                if url.endswith("/%s.html" % nom):
                    return h.encode("utf-8")
            if url.endswith(".csv"):
                return ("sep=\nNature \tNuméro \tSubdivision \tAlinéa\tAuteur \tAu nom de \tDate de dépôt \tDispositif \tObjet \t"
                        "Sort \tDate de saisie du sort \tUrl amendement \tFiche Sénateur\n").encode("cp1252")
            if url == V.LISTE:
                return b""
            raise OSError("adresse non simulee : %s" % url)
        v, t = copy.deepcopy(reg), {"frontiere": "2026-11-27", "seances_lues": ["SENAT-2026-11-26", "SENAT-2026-11-27"]}
        reel, V.lire_url = V.lire_url, lire
        try:
            fait, tick = V.passer_tout(v, t, False, dt_.date(2026, 11, 29))
        finally:
            V.lire_url = reel
        return fait, v, t, tick

    vote35 = art(35) + ["<p>Mme la présidente. Je mets aux voix l&#8217;article&#160;35.</p>", PAR % "&#160;35"]
    # 1. Verification sans fait nouveau : seance lue (article non suivi), registre des faits identique, rien a publier.
    fait, v, t, _ = veille(seance((LF, art(12) + ["<p>Je mets aux voix l&#8217;article&#160;12.</p>", PAR % "&#160;12"])))
    ok(not fait and v == reg and t["frontiere"] == "2026-11-28" and "SENAT-2026-11-28" in t["seances_lues"],
       "C renforce : verification sans fait -> registre des faits identique, lecture consignee au registre technique")
    # 2. Source incomplete (publiee par morceaux) : ni fait, ni lecture ; rien ne bouge.
    fait, v, t, _ = veille(seance((LF, vote35), fin=["<p>(À suivre)</p>"]))
    ok(not fait and v == reg and t == {"frontiere": "2026-11-27", "seances_lues": ["SENAT-2026-11-26", "SENAT-2026-11-27"]},
       "C renforce : source incomplete -> etat et lecture inchanges")
    # 3. Fait confirme : vote integre avec sa citation, derniere evolution au jour de la seance, publication.
    fait, v, t, _ = veille(seance((LF, vote35)))
    nouveaux = [a for a in v["articles"] if a["seance"] == "SENAT-2026-11-28"]
    ok(fait and [(a["article"], a["statut"]) for a in nouveaux] == [(35, "adopte")] and v["etat_au"] == "2026-11-28"
       and v["etat_au"] == V.date_evolution(v) and t["frontiere"] == "2026-11-28",
       "C renforce : fait confirme -> registre des faits change, derniere evolution integree au 28/11")

    # ------------------------------------------------ Releve des tournures (30/11/2026, G1-3 et G1-5)
    r = essai("En application de l’article 49, alinéa 3, de la Constitution, le projet de loi de finances pour 2027 est "
              "considéré comme adopté.")
    ok(r["ensemble"] and r["articles"] == [], "AN : « considere comme adopte » -> vote sur l'ensemble (ticket), aucune entree")
    # Vote d'article a l'Assemblee apres le rejet du texte : le vrai passer_an, liste et seance simulees -> ticket seul.
    listees, reel = V.seances_listees, V.lire_url
    V.seances_listees = lambda page, ed: [("2026-12-15", "seance/temoin", 1)]
    V.lire_url = lambda url: (b"" if url == V.LISTE else ("Sommaire " + TETE + "Ordre du jour de la prochaine séance " + TETE +
                                                         "(L’article 35 est supprimé.)" + FIN).encode("utf-8"))
    try:
        v, t, tick = copy.deepcopy(reg), {"frontiere": "2026-11-27", "seances_lues": []}, []
        fait = V.passer_an(v, t, False, tick)
    finally:
        V.seances_listees, V.lire_url = listees, reel
    ok(not fait and v == reg and any("apres le rejet du texte" in x for x in tick),
       "AN : vote d'article apres le rejet -> ticket, registre des faits identique")

    # ------------------------------------------------ Verification contradictoire du 30/11/2026
    # n. 9 : premiere partie votee a l'Assemblee apres le rejet du texte (nouvelle lecture) -> ticket, aucune entree.
    V.seances_listees = lambda page, ed: [("2026-12-15", "seance/temoin", 1)]
    V.lire_url = lambda url: (b"" if url == V.LISTE else ("Sommaire " + TETE + "Ordre du jour de la prochaine séance " + TETE +
                                                         "(La première partie du projet de loi de finances pour 2027 est adoptée.)"
                                                         + FIN).encode("utf-8"))
    try:
        v, t, tick = copy.deepcopy(reg), {"frontiere": "2026-11-27", "seances_lues": []}, []
        fait = V.passer_an(v, t, False, tick)
    finally:
        V.seances_listees, V.lire_url = listees, reel
    ok(not fait and v == reg and any("Premiere partie votee" in x for x in tick),
       "AN : premiere partie votee apres le rejet -> ticket, registre des faits identique")
    # n. 1 : seance bloquee (formule inconnue) le 28, seance lisible le 29 : la lecture s'arrete avant la seance bloquee ;
    # rien du 29 n'entre (sinon un vote ancien, rattrape plus tard, s'inscrirait apres le plus recent), frontiere inchangee.
    idx2 = idx + ('<li><a class=\'link\' href="s20261129/st20261129000.html">\n29 novembre 2026 (séance n°&nbsp;31) </a>'
                  "<ul class='list-links'>\n<li><a href='s20261129/s20261129_mono.html'>une page</a></li>\n</ul>")
    bloquee = seance((LF, art(84) + ["<p>Mme la présidente. Je mets aux voix l&#8217;article&#160;84.</p>",
                                     '<p><span class="info_entre_parentheses">(L&#8217;article&#160;84 est rétabli.)</span></p>']))
    lisible = seance((LF, vote35)).replace("Séance du 28 novembre 2026", "Séance du 29 novembre 2026")
    fait, v, t, tick = veille(bloquee, autres={"s20261129_mono": lisible}, index=idx2)
    ok(not fait and v == reg and t["frontiere"] == "2026-11-27"
       and not {"SENAT-2026-11-28", "SENAT-2026-11-29"} & set(t["seances_lues"])
       and any("SENAT-2026-11-28" in str(x) for x in tick),
       "Senat : seance bloquee -> la lecture s'arrete avant elle, rien de la seance suivante n'entre")
    # n. 2 : la formule « En conséquence, l'article 84 est supprimé » citée par un orateur n'est pas une décision.
    r = sen(page((LF, art(84) + ["<p>Mme Christine Durand. Hier, le président a dit : « En conséquence, l&#8217;article&#160;84 "
                                 "est supprimé ». Je le regrette.</p>"])))
    ok(r["articles"] == [] and r["bloquants"], "Senat : formule citee par un orateur -> aucune entree, seance bloquee")
    r = sen(page((LF, art(84) + ["<p>Mme la présidente. Je mets aux voix les amendements identiques.</p>",
                                 "<p>(Les amendements sont adoptés.)</p>",
                                 "<p>Mme la présidente. En conséquence, l&#8217;article&#160;84 est supprimé.</p>"])))
    ok([(a["article"], a["statut"]) for a in r["articles"]] == [(84, "supprime")], "Senat : la presidence annonce la suppression")
    # n. 22 : vote groupe d'une plage d'articles qui contient un article suivi -> seance bloquee.
    r = sen(page((LF, ["<p>Mme la présidente. Je mets aux voix les articles 80 à 90.</p>",
                       '<p><span class="info_entre_parentheses">(Les articles 80 à 90 sont adoptés.)</span></p>'])))
    ok(r["articles"] == [] and any("80 à 90" in x for x in r["bloquants"]), "Senat : plage d'articles contenant un article suivi -> blocage")
    # n. 6 : vote des credits de la mission « Relations avec les collectivites territoriales » -> a relire (ticket), sans blocage.
    r = sen(page((LF, ["<p>Mme la présidente. Je mets aux voix les crédits de la mission « Relations avec les collectivités "
                       "territoriales », figurant à l&#8217;état B.</p>", "<p>(Ces crédits sont adoptés.)</p>"])))
    ok(r.get("a_relire") and not r["bloquants"], "Senat : credits de la mission RCT mis aux voix -> a relire, sans blocage")
    # n. 8 : amendement adopte apres modification au scrutin public -> « adopte_modifie », jamais « adopte ».
    s_ = ("Je mets aux voix l’amendement n° I-48, modifié. J’ai été saisie d’une demande de scrutin public. Voici le résultat "
          "du scrutin n° 81 : Nombre de votants 340 Pour l’adoption 200 Le Sénat a adopté.")
    ok([x[1] for x in V.sort_amendement(s_, "I-48")] == ["adopte_modifie"], "Senat : amendement modifie adopte au scrutin public")
    # Panne de reseau passagere (02/12/2026 : deux passages arretes par « Network is unreachable » vers senat.fr, le suivant
    # passait) : lire_url retente deux fois ; une reponse HTTP d'erreur (404 : mois sans seance) n'est jamais retentee.
    import io
    import urllib.error
    import urllib.request
    appels, vraie, attente = [], urllib.request.urlopen, V.time.sleep

    def faux(req, timeout=None):
        appels.append(req.full_url)
        if len(appels) < 3:
            raise urllib.error.URLError(OSError(101, "Network is unreachable"))
        return io.BytesIO(b"page")
    urllib.request.urlopen, V.time.sleep = faux, (lambda s: None)
    try:
        lu = V.lire_url("https://www.senat.fr/essai.html")
        appels.clear()
        urllib.request.urlopen = lambda req, timeout=None: (appels.append(1), (_ for _ in ()).throw(
            urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, None)))[1]
        try:
            V.lire_url("https://www.senat.fr/absent.html")
            http_relu = "aucune erreur"
        except urllib.error.HTTPError:
            http_relu = "%d appel(s)" % len(appels)
    finally:
        urllib.request.urlopen, V.time.sleep = vraie, attente
    ok(lu == b"page" and http_relu == "1 appel(s)", "lire_url : panne passagere retentee, 404 jamais retente (%s)" % http_relu)
    # 17/12/2026 : senat.fr injoignable de certaines machines de GitHub. L'Assemblee se lit seule, le Senat n'est pas appele ;
    # chaque chambre a sa frontiere (constat n° 11) : celle du Senat ne bouge pas, meme quand il n'est plus saisi.
    demandees = []
    V.seances_listees = lambda page, ed: [("2026-12-15", "seance/temoin", 1)]
    V.lire_url = lambda url: (demandees.append(url), b"" if url == V.LISTE else ("Sommaire " + TETE + FIN).encode("utf-8"))[1]
    try:
        v, t = copy.deepcopy(reg), {"frontiere": "2026-11-27", "seances_lues": []}
        v["etapes"].append({"etape": "senat_ensemble", "seance": "x"})
        avant = copy.deepcopy(v)
        fait, tick = V.passer_tout(v, t, False, dt_.date(2026, 12, 16), senat=False)
    finally:
        V.seances_listees, V.lire_url = listees, reel
    ok(not fait and v == avant and not tick
       and t == {"frontiere": "2026-11-27", "frontiere_an": "2026-12-15", "seances_lues": ["AN-2026-12-15-1"]}
       and not any("senat.fr" in u for u in demandees), "Senat injoignable : Assemblee lue seule, frontiere inchangee")
    # Seance provisoire du 15/12 sautee, seance du 16/12 lue : la frontiere de l'Assemblee reste au 15, sinon la seance
    # provisoire ne serait jamais relue.
    V.seances_listees = lambda page, ed: [("2026-12-15", "seance/prov", 2), ("2026-12-16", "seance/def", 1)]
    V.lire_url = lambda url: b"" if url == V.LISTE else (("version provisoire " if url.endswith("prov") else "") + TETE + FIN).encode("utf-8")
    try:
        t = {"frontiere": "2026-12-08", "frontiere_an": "2026-12-14", "seances_lues": []}
        V.passer_an(copy.deepcopy(reg), t, False, [])
    finally:
        V.seances_listees, V.lire_url = listees, reel
    ok(t["frontiere_an"] == "2026-12-15" and t["frontiere"] == "2026-12-08" and t["seances_lues"] == ["AN-2026-12-16-1"],
       "AN : une seance provisoire retient la frontiere de l'Assemblee, celle du Senat ne bouge pas (%s)" % t)
    # joindre_senat : panne qui dure -> motif des deux adresses (l'IPv6 seule masquait l'expiration de l'IPv4) ; panne
    # passagere -> joignable au troisieme essai.
    appels, vraie, attente = [], V.socket.create_connection, V.time.sleep

    def connexion(adresse, timeout=None, all_errors=False):
        appels.append(adresse)
        if len(appels) < reussite:
            raise ExceptionGroup("create_connection failed", [OSError(101, "Network is unreachable"), TimeoutError("timed out")])
        return io.BytesIO()
    V.socket.create_connection, V.time.sleep = connexion, (lambda s: None)
    try:
        reussite = 9
        dure, n_dure = V.joindre_senat(), len(appels)
        appels.clear()
        reussite = 3
        passagere = V.joindre_senat()
    finally:
        V.socket.create_connection, V.time.sleep = vraie, attente
    ok(n_dure == 3 and "timed out" in (dure or "") and "unreachable" in dure and passagere is None,
       "joindre_senat : panne qui dure -> motif complet ; panne passagere -> joignable (%s)" % dure)
    print("Veille PLF : %d essai(s) en echec%s" % (len(echecs), (" : " + ", ".join(echecs)) if echecs else ". OK"))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
