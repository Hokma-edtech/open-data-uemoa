"""Collecte depuis les API publiques de la Banque mondiale et du FMI (aucune clé requise).

Chaque fonction renvoie des tuples (source, indicateur, pays, année, valeur, prévision). Le client HTTP est injecté :
les tests passent un faux client, l'usage réel un `httpx.Client`.
"""
from __future__ import annotations

import time
from datetime import date

from uemoa_data.catalogue import BANQUE_MONDIALE, FMI, PAYS

PREMIERE_ANNEE = 2000
AGENT = "uemoa-data/0.1 (+https://github.com/Hokma-edtech/open-data-uemoa)"


def _get(client, url: str, essais: int = 3):
    for essai in range(essais):
        try:
            r = client.get(url)
            r.raise_for_status()
            return r.json()
        except Exception:  # noqa: BLE001 — réseau, HTTP ou JSON : on réessaie puis on remonte l'erreur
            if essai == essais - 1:
                raise
            time.sleep(2 * (essai + 1))


def collecter_banque_mondiale(client, indicateurs=None, pays=None, fin: int | None = None) -> list[tuple]:
    codes = ";".join(pays or [p[0] for p in PAYS])
    fin = fin or date.today().year
    out = []
    for ind in indicateurs or [i[0] for i in BANQUE_MONDIALE]:
        page, pages = 1, 1
        while page <= pages:
            data = _get(client, f"https://api.worldbank.org/v2/country/{codes}/indicator/{ind}"
                                f"?format=json&date={PREMIERE_ANNEE}:{fin}&per_page=1000&page={page}")
            if not isinstance(data, list) or len(data) < 2 or data[1] is None:
                break
            pages = int(data[0].get("pages", 1))
            for row in data[1]:
                if row.get("value") is None or not row.get("countryiso3code"):
                    continue
                out.append(("banque_mondiale", ind, row["countryiso3code"], int(row["date"]), float(row["value"]), False))
            page += 1
    return out


def collecter_fmi(client, indicateurs=None, pays=None, courant: int | None = None) -> list[tuple]:
    """Les années à partir de l'année en cours sont marquées comme prévisions (prévision=True)."""
    voulus = set(pays or [p[0] for p in PAYS])
    courant = courant or date.today().year
    out = []
    for ind in indicateurs or [i[0] for i in FMI]:
        data = _get(client, f"https://www.imf.org/external/datamapper/api/v1/{ind}/{'/'.join(sorted(voulus))}")
        series = (data or {}).get("values", {}).get(ind, {})
        for iso, valeurs in series.items():
            if iso not in voulus:
                continue
            for an, v in (valeurs or {}).items():
                if v is None or not str(an).isdigit() or not PREMIERE_ANNEE <= int(an) <= courant + 5:
                    continue
                out.append(("fmi", ind, iso, int(an), float(v), int(an) >= courant))
    return out
