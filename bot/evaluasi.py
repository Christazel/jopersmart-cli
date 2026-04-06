from __future__ import annotations

from datetime import datetime

from rich.table import Table

from utils.helper import Standar, ask_float, ask_int, console, log_event, save_history, success, warning


def _estimasi_fcr(jumlah_pakan_gram: float, bobot_ayam_gram: float) -> float:
    """Estimasi FCR sederhana.

    Catatan: Rumus lapangan bisa bervariasi. Di sini digunakan pendekatan umum:
    FCR = total pakan per ekor / bobot badan per ekor

    Karena input hanya bobot saat ini, ini adalah estimasi kasar.
    """
    if bobot_ayam_gram <= 0:
        return float("inf")
    return jumlah_pakan_gram / bobot_ayam_gram


def _persen_mortalitas(jumlah_hidup: int, jumlah_mati: int) -> float:
    total = jumlah_hidup + jumlah_mati
    if total <= 0:
        return 0.0
    return (jumlah_mati / total) * 100.0


def evaluasi(standar: Standar) -> None:
    """Mode evaluasi: input performa dan bandingkan dengan standar."""
    log_event("evaluasi: mulai")

    # Ambil input lapangan (ditangani dengan validasi dasar)
    umur = ask_int("Umur ayam (hari) [contoh: 60] :", min_value=1, max_value=200)
    bobot = ask_float("Bobot rata-rata per ekor (gram) [contoh: 1000] :", min_value=1)
    pakan = ask_float(
        "Pakan rata-rata per ekor (gram) [contoh: 4500] :",
        min_value=1,
    )
    hidup = ask_int("Jumlah ayam hidup (ekor) :", min_value=0)
    mati = ask_int("Jumlah ayam mati (ekor) :", min_value=0)

    # Hitung metrik performa
    fcr = _estimasi_fcr(pakan, bobot)
    mortalitas = _persen_mortalitas(hidup, mati)

    # Penilaian terhadap standar
    fcr_normal = standar.fcr_min <= fcr <= standar.fcr_max
    mortal_normal = mortalitas < standar.mortalitas_persen_max

    # Bobot ideal hanya punya patokan umur 60 hari; untuk umur lain tampilkan info.
    bobot_target_60 = standar.bobot_ideal_umur_60_hari_gram
    bobot_ok = True
    bobot_note = ""
    if umur == 60:
        # toleransi sederhana +/- 10%
        low = bobot_target_60 * 0.9
        high = bobot_target_60 * 1.1
        bobot_ok = low <= bobot <= high
        bobot_note = f"Target 60 hari: ±{bobot_target_60:.0f} g (toleransi 10%)"
    else:
        bobot_note = f"Patokan bobot tersedia khusus umur 60 hari: ±{bobot_target_60:.0f} g"

    status_normal = fcr_normal and mortal_normal and bobot_ok

    table = Table(title="Hasil Evaluasi Performa")
    table.add_column("Parameter", style="bold")
    table.add_column("Nilai")
    table.add_column("Standar")
    table.add_column("Status")

    table.add_row(
        "FCR (estimasi)",
        f"{fcr:.2f}",
        f"{standar.fcr_min}–{standar.fcr_max}",
        "NORMAL" if fcr_normal else "TIDAK NORMAL",
    )
    table.add_row(
        "Mortalitas",
        f"{mortalitas:.2f}%",
        f"< {standar.mortalitas_persen_max}%",
        "NORMAL" if mortal_normal else "TIDAK NORMAL",
    )
    table.add_row(
        "Bobot",
        f"{bobot:.0f} g (umur {umur} hari)",
        bobot_note,
        "NORMAL" if bobot_ok else "TIDAK NORMAL",
    )

    console.print(table)

    if status_normal:
        success("Status NORMAL. Pertahankan manajemen pemeliharaan.")
    else:
        # Jika tidak normal, tampilkan PERINGATAN + penyebab + solusi
        penyebab: list[str] = []
        solusi: list[str] = []

        if not fcr_normal:
            penyebab.append("FCR di luar rentang normal (efisiensi pakan buruk)")
            solusi.append("Optimalkan kualitas pakan, cek akses pakan/minum, dan minimalkan stress")

        if not mortal_normal:
            penyebab.append("Mortalitas melebihi standar")
            solusi.append("Perbaiki biosekuriti, sanitasi, ventilasi, dan evaluasi program vaksin")

        if umur == 60 and not bobot_ok:
            penyebab.append("Bobot umur 60 hari tidak sesuai target")
            solusi.append("Evaluasi kepadatan, kualitas pakan, dan manajemen suhu/ventilasi")

        warning(
            "Performa terdeteksi kurang baik.\n\n"
            "Penyebab (kemungkinan):\n- "
            + "\n- ".join(penyebab)
            + "\n\nSolusi (rekomendasi):\n- "
            + "\n- ".join(solusi)
        )

    record = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "umur_hari": umur,
        "bobot_gram": bobot,
        "pakan_gram": pakan,
        "ayam_hidup": hidup,
        "ayam_mati": mati,
        "fcr_estimasi": round(fcr, 4),
        "mortalitas_persen": round(mortalitas, 4),
        "status_normal": bool(status_normal),
    }

    path = save_history(record)
    if path is not None:
        console.print(f"Riwayat tersimpan: [bold]{path.name}[/bold]")

    log_event("evaluasi: selesai")
