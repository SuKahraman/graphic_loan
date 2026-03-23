from datetime import datetime
import matplotlib.pyplot as plt

from db import get_borclar
from exchange import load_excel
from analysis import calculate_tl

DB_PATH = "database/loans.db"

kur_paths = {
    "dolar": "data/usd.xlsx",
    "euro": "data/euro.xlsx",
    "altın": "data/gold.xlsx",
    "tl": "data/tl.xlsx"
}

# Excel'leri yükle (1 kere!)
kur_dfs = {k: load_excel(v) for k, v in kur_paths.items()}

borclar = get_borclar(DB_PATH)

tarih_listesi = [
    datetime(2025, 3, 10),
    datetime(2025, 3, 20),
    datetime(2025, 3, 28),
]

tl_values = []

for t in tarih_listesi:
    tl = calculate_tl(borclar, t, kur_dfs)
    tl_values.append(tl)

# Grafik
plt.plot(tarih_listesi, tl_values)
plt.title("Borçların TL karşılığı")
plt.show()