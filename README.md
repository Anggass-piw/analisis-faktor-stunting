# analisis-faktor-stunting

Analisis determinan stunting tingkat kabupaten/kota: regresi logistik, interpretasi SHAP, dan grafik laporan (odds ratio, kepentingan fitur, sebaran).

## Struktur Proyek

```
analisis-faktor-stunting/
├── .gitignore
├── requirements.txt
├── data/
│   ├── stunting_indicators.csv
├── notebooks/
│   ├── eda_determinan.ipynb
├── src/
│   ├── logistic_reg.py
│   ├── report_charts.py
│   ├── shap_analysis.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/logistic_reg.py
python src/shap_analysis.py
python src/report_charts.py
```

Notebook ada di `notebooks/eda_determinan.ipynb`; grafik di `stunting_charts.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
