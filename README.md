# analisis-faktor-stunting

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Kesehatan-10B981?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Analisis determinan stunting tingkat kabupaten/kota: regresi logistik, interpretasi SHAP, dan grafik laporan (odds ratio, kepentingan fitur, sebaran).

![Preview analisis-faktor-stunting](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
