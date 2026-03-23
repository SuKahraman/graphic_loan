import pandas as pd

def load_excel(path):
    df = pd.read_excel(path, usecols="A,D", engine="openpyxl")
    df.columns = ["Tarih", "Kur"]
    df["Tarih"] = pd.to_datetime(df["Tarih"], format="%d.%m.%Y")
    df["Tarih"] = df["Tarih"].dt.normalize()
    return df


def get_kur(df, tarih):
    tarih = pd.to_datetime(tarih).normalize()
    sonuc = df[df["Tarih"] == tarih]

    if not sonuc.empty:
        return sonuc.iloc[0]["Kur"]
    return None