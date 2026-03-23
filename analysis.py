def calculate_tl(borclar, tarih, kur_dfs):
    toplam = 0

    for birim, tutar in borclar:
        df = kur_dfs.get(birim)
        if df is None:
            continue

        kur = df[df["Tarih"] == tarih]["Kur"]
        if not kur.empty:
            toplam += kur.iloc[0] * tutar

    return toplam