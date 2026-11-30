"""Collecte testée sans réseau : un faux client rejoue des réponses au format des API publiques."""
import pytest

from uemoa_data import collecter_banque_mondiale, collecter_fmi, indicateurs, libelle


class Reponse:
    def __init__(self, data):
        self._data = data

    def raise_for_status(self):
        pass

    def json(self):
        return self._data


class FauxClient:
    def __init__(self, reponses):
        self.reponses, self.urls = list(reponses), []

    def get(self, url):
        self.urls.append(url)
        return Reponse(self.reponses.pop(0))


def test_banque_mondiale_pagination_et_valeurs_absentes():
    page1 = [{"page": 1, "pages": 2}, [{"countryiso3code": "CIV", "date": "2023", "value": 6.5},
                                       {"countryiso3code": "SEN", "date": "2023", "value": None}]]
    page2 = [{"page": 2, "pages": 2}, [{"countryiso3code": "SEN", "date": "2022", "value": 3.8}]]
    c = FauxClient([page1, page2])
    out = collecter_banque_mondiale(c, indicateurs=["NY.GDP.MKTP.KD.ZG"], pays=["CIV", "SEN"], fin=2024)
    assert out == [("banque_mondiale", "NY.GDP.MKTP.KD.ZG", "CIV", 2023, 6.5, False),
                   ("banque_mondiale", "NY.GDP.MKTP.KD.ZG", "SEN", 2022, 3.8, False)]
    assert "page=2" in c.urls[1] and "date=2000:2024" in c.urls[0]


def test_fmi_marque_les_previsions_et_filtre_les_pays():
    data = {"values": {"PCPIPCH": {"CIV": {"2024": 3.5, "2026": 3.0, "1990": 9.0}, "FRA": {"2024": 2.0}}}}
    out = collecter_fmi(FauxClient([data]), indicateurs=["PCPIPCH"], pays=["CIV"], courant=2026)
    assert ("fmi", "PCPIPCH", "CIV", 2024, 3.5, False) in out
    assert ("fmi", "PCPIPCH", "CIV", 2026, 3.0, True) in out
    assert all(r[2] == "CIV" and r[3] >= 2000 for r in out)


def test_erreur_reseau_remontee_apres_essais(monkeypatch):
    import uemoa_data.collecte as col
    monkeypatch.setattr(col.time, "sleep", lambda s: None)

    class Panne:
        def get(self, url):
            raise ConnectionError("hors ligne")
    with pytest.raises(ConnectionError):
        collecter_banque_mondiale(Panne(), indicateurs=["SP.POP.TOTL"])


def test_catalogue():
    codes = {i["code"] for i in indicateurs()}
    assert len(codes) == 15 and "GGXWDG_NGDP" in codes
    assert libelle("FP.CPI.TOTL.ZG").startswith("Inflation")
