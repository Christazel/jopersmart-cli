# Smart Farm CLI Bot - Ayam Joper

Smart CLI Bot untuk evaluasi manajemen pemeliharaan ayam Joper.

Bot interaktif berbasis terminal untuk membantu evaluasi manajemen pemeliharaan ayam Joper dengan pendekatan rule-based (if-else), menggunakan standar performa yang disimpan di `data/standar.json`.

## Menjalankan

1) Buat virtualenv (opsional tapi disarankan)

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

2) Install dependency

```bash
pip install -r requirements.txt
```

3) Jalankan

```bash
python main.py
```

## Struktur

- `main.py` — menu utama CLI
- `bot/` — fitur konsultasi, evaluasi, diagnosa
- `utils/` — helper input/output, loader JSON, logging, history
- `data/standar.json` — standar performa & pedoman

## Catatan

Rekomendasi bersifat umum dan perlu disesuaikan dengan kondisi kandang, wilayah, dan saran dokter hewan.
