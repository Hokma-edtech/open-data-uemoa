<div align="center">

# open-data-uemoa

**Données macroéconomiques publiques de l'UEMOA et notebooks pédagogiques reproductibles**
*Open macroeconomic data for the West African Economic and Monetary Union, with reproducible teaching notebooks*

[![Tests](https://github.com/Hokma-edtech/open-data-uemoa/actions/workflows/ci.yml/badge.svg)](https://github.com/Hokma-edtech/open-data-uemoa/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Hokma-edtech/open-data-uemoa/actions/workflows/codeql.yml/badge.svg)](https://github.com/Hokma-edtech/open-data-uemoa/actions/workflows/codeql.yml)
[![Licence code : MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Données : CC BY 4.0](https://img.shields.io/badge/donn%C3%A9es-CC%20BY%204.0-lightgrey)](data/LICENCE-DONNEES.md)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)

</div>

## En bref

| | |
|---|---|
| Pays | 8 pays de l'UEMOA, plus Ghana, Nigeria et Cameroun pour comparaison |
| Indicateurs | 10 de la Banque mondiale (croissance, PIB, inflation, population, chômage, exportations, transferts, IDE, électricité), 5 du FMI (dont dette publique et solde budgétaire, avec prévisions marquées) |
| Hors ligne | Instantané versionné de la Banque mondiale (25 novembre 2026, 2 803 observations) |
| En ligne | Collecte à jour depuis les API publiques, sans clé |
| Pédagogie | Notebooks exécutés à chaque modification par l'intégration continue |

## Installation

```bash
git clone https://github.com/Hokma-edtech/open-data-uemoa.git
cd open-data-uemoa
pip install -e ".[notebooks]"
jupyter lab notebooks/
```

## Utilisation

```python
from uemoa_data import charger_instantane, libelle

df = charger_instantane()                       # DataFrame : indicateur, pays, annee, valeur
civ = df[(df.pays == "CIV") & (df.indicateur == "FP.CPI.TOTL.ZG")]
print(libelle("FP.CPI.TOTL.ZG"), civ.tail(3), sep="\n")
```

Données à jour :

```python
import httpx
from uemoa_data import collecter_banque_mondiale, collecter_fmi

with httpx.Client(timeout=30) as client:
    lignes = collecter_banque_mondiale(client, indicateurs=["NY.GDP.MKTP.KD.ZG"], pays=["CIV", "SEN"])
    dette = collecter_fmi(client, indicateurs=["GGXWDG_NGDP"])   # années futures marquées prévision=True
```

## Notebooks

| Notebook | Question | Notions |
|---|---|---|
| [01 — Croissance et inflation](notebooks/01_croissance_inflation_uemoa.ipynb) | Quels pays ont respecté le critère d'inflation de 3 % ? | Filtrer, pivoter, moyennes par période, lire une série |
| [02 — Transferts et IDE](notebooks/02_transferts_et_ide.ipynb) | Quel flux financier pèse le plus ? | Moyenne simple ou pondérée, jointures |

Chaque notebook se termine par des exercices.

## Architecture

```mermaid
flowchart LR
    WB[API Banque mondiale] -->|collecter_banque_mondiale| L[(tuples normalisés)]
    IMF[API FMI DataMapper] -->|collecter_fmi| L
    S[data/ instantané CSV] -->|charger_instantane| D[DataFrame pandas]
    L --> D
    D --> N[Notebooks pédagogiques]
    N -->|exécutés en CI| T[GitHub Actions]
```

## Lien avec Hokma Académie

Ces notebooks reprennent la démarche du parcours
[Analyser l'économie ouest-africaine avec de vraies données](https://academie.hokma.ci/parcours/donnees-reelles-economie-ouest-africaine) :
sur la plateforme, les exercices sont corrigés automatiquement et le parcours mène à un certificat de compétences
vérifiable. Leçons gratuites : https://academie.hokma.ci/ressources

## Sources et licences

- Code : MIT (voir [`LICENSE`](LICENSE)).
- Données Banque mondiale : CC BY 4.0, attribution obligatoire (voir [`data/LICENCE-DONNEES.md`](data/LICENCE-DONNEES.md)).
- Données FMI : non redistribuées, téléchargées à la demande selon les conditions du FMI.

## Contribuer, sécurité, citation

[`CONTRIBUTING.md`](CONTRIBUTING.md) · [`SECURITY.md`](SECURITY.md) · [`CITATION.cff`](CITATION.cff) · [`CHANGELOG.md`](CHANGELOG.md)

---

<sub>Maintenu par <a href="https://academie.hokma.ci">Hokma Académie</a>, Abidjan. English summary: a small Python
library and two tested notebooks to explore World Bank and IMF indicators for WAEMU countries.</sub>
