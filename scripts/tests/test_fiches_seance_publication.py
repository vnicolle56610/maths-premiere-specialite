"""Une page physique peut porter un autre numéro de fiche ; ne pas les confondre."""
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import publier_fiches_seance as p


class FichesTest(unittest.TestCase):
    def lire(self, texte, classe="S06", nom="FICHES_SEANCE_N07_S06.pdf"):
        with patch.object(p.subprocess, "run", return_value=SimpleNamespace(stdout=texte)):
            return p.lire_pages(Path(nom), classe, 2026)

    def test_recueil_commencant_a_la_fiche_deux(self):
        texte = "Fiche de séance 2 / 7 – vendredi 4/12       Milieu d’un segment\nNom : ...\n2nde S06 – N07 Vecteurs\f"
        fiche = self.lire(texte)[0]
        self.assertEqual((fiche["page_pdf"], fiche["numero"]), (1, 2))
        self.assertEqual(fiche["date"], "2026-12-04")
        self.assertEqual(fiche["titre"], "Milieu d’un segment")

    def test_version_datee_actuelle(self):
        texte = "Fiche de séance 1 / 6 – lundi 4/01, 110 min       N09\nProduit\n1re spé 1S_A – N09 Dérivées\f"
        fiche = self.lire(texte, "1S_A", "FICHES_SEANCE_N09_1S_A.pdf")[0]
        self.assertEqual(fiche["date"], "2027-01-04")
        self.assertEqual(fiche["titre"], "Produit")

    def test_mauvaise_classe_ou_page_de_debordement_refusee(self):
        for texte in ["Fiche de séance 1 / 1 – lundi 14/12, 110 min       N09\nProduit\n1S_B N09\f",
                      "Suite d’une fiche débordante\n1S_A N09\f"]:
            with self.assertRaises(ValueError):
                self.lire(texte, "1S_A", "FICHES_SEANCE_N09_1S_A.pdf")


if __name__ == "__main__":
    unittest.main()
