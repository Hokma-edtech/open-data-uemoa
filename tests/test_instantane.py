from uemoa_data import PAYS, charger_instantane


def test_instantane_coherent():
    df = charger_instantane()
    assert len(df) > 2000
    assert set(df["pays"]) <= {p[0] for p in PAYS}
    assert df["annee"].between(2000, 2026).all()
    # Population : toujours positive ; inflation ivoirienne : plage plausible sur la période
    assert (df[df.indicateur == "SP.POP.TOTL"].valeur > 0).all()
    civ = df[(df.indicateur == "FP.CPI.TOTL.ZG") & (df.pays == "CIV")].valeur
    assert civ.between(-5, 20).all()
