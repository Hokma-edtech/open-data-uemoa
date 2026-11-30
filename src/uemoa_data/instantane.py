"""Instantané versionné des données de la Banque mondiale, pour travailler hors ligne et de façon reproductible."""
from __future__ import annotations

import csv
from pathlib import Path

INSTANTANE = Path(__file__).resolve().parents[2] / "data" / "banque_mondiale_wdi_2026-11-25.csv"


def charger_instantane(chemin: str | Path = INSTANTANE):
    """Renvoie un DataFrame pandas (indicateur, pays, annee, valeur) si pandas est installé, sinon une liste de dict."""
    with open(chemin, newline="", encoding="utf-8") as f:
        lignes = [{"indicateur": r["indicateur"], "pays": r["pays"], "annee": int(r["annee"]), "valeur": float(r["valeur"])}
                  for r in csv.DictReader(f)]
    try:
        import pandas as pd
    except ImportError:
        return lignes
    return pd.DataFrame(lignes)
