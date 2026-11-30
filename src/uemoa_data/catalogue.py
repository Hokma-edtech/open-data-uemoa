"""Pays et indicateurs suivis. Codes ISO 3166-1 alpha-3 ; codes d'indicateurs des fournisseurs."""

PAYS = [
    ("CIV", "Côte d'Ivoire", "UEMOA"), ("SEN", "Sénégal", "UEMOA"), ("BEN", "Bénin", "UEMOA"),
    ("BFA", "Burkina Faso", "UEMOA"), ("MLI", "Mali", "UEMOA"), ("NER", "Niger", "UEMOA"),
    ("TGO", "Togo", "UEMOA"), ("GNB", "Guinée-Bissau", "UEMOA"),
    ("GHA", "Ghana", "CEDEAO hors UEMOA"), ("NGA", "Nigeria", "CEDEAO hors UEMOA"), ("CMR", "Cameroun", "CEMAC"),
]

# code, libellé, unité
BANQUE_MONDIALE = [
    ("NY.GDP.MKTP.KD.ZG", "Croissance du PIB réel", "% par an"),
    ("NY.GDP.MKTP.CD", "PIB", "dollars courants"),
    ("NY.GDP.PCAP.CD", "PIB par habitant", "dollars courants"),
    ("FP.CPI.TOTL.ZG", "Inflation (prix à la consommation)", "% par an"),
    ("SP.POP.TOTL", "Population", "habitants"),
    ("SL.UEM.TOTL.ZS", "Chômage (estimation OIT)", "% de la population active"),
    ("NE.EXP.GNFS.ZS", "Exportations de biens et services", "% du PIB"),
    ("BX.TRF.PWKR.DT.GD.ZS", "Transferts de fonds des migrants reçus", "% du PIB"),
    ("BX.KLT.DINV.WD.GD.ZS", "Investissements directs étrangers, entrées nettes", "% du PIB"),
    ("EG.ELC.ACCS.ZS", "Accès à l'électricité", "% de la population"),
]
FMI = [
    ("NGDP_RPCH", "Croissance du PIB réel (FMI)", "% par an"),
    ("PCPIPCH", "Inflation, moyenne annuelle (FMI)", "% par an"),
    ("GGXWDG_NGDP", "Dette publique brute (FMI)", "% du PIB"),
    ("GGXCNL_NGDP", "Solde budgétaire global (FMI)", "% du PIB"),
    ("BCA_NGDPD", "Solde du compte courant (FMI)", "% du PIB"),
]
SOURCES = {
    "banque_mondiale": "Banque mondiale, Indicateurs du développement dans le monde (CC BY 4.0)",
    "fmi": "FMI, DataMapper — Perspectives de l'économie mondiale",
}


def indicateurs() -> list[dict]:
    return ([{"code": c, "libelle": l, "unite": u, "source": "banque_mondiale"} for c, l, u in BANQUE_MONDIALE]
            + [{"code": c, "libelle": l, "unite": u, "source": "fmi"} for c, l, u in FMI])


def libelle(code: str) -> str:
    return next((f"{l} ({u})" for c, l, u in BANQUE_MONDIALE + FMI if c == code), code)
