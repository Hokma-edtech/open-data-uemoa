"""Données macroéconomiques publiques de l'UEMOA et de pays voisins (Banque mondiale, FMI).

Bibliothèque pédagogique de Hokma Académie : https://academie.hokma.ci
"""
from uemoa_data.catalogue import BANQUE_MONDIALE, FMI, PAYS, SOURCES, indicateurs, libelle
from uemoa_data.collecte import collecter_banque_mondiale, collecter_fmi
from uemoa_data.instantane import charger_instantane

__all__ = ["PAYS", "BANQUE_MONDIALE", "FMI", "SOURCES", "indicateurs", "libelle",
           "collecter_banque_mondiale", "collecter_fmi", "charger_instantane"]
__version__ = "0.1.0"
