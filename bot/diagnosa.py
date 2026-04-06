from __future__ import annotations

from rich.markdown import Markdown

from utils.helper import Standar, ask_float, ask_yes_no, console, log_event, warning


def diagnosa(standar: Standar) -> None:
    """Mode diagnosa: tanya beberapa praktik manajemen dan beri analisis."""
    log_event("diagnosa: mulai")

    # Pertanyaan inti sesuai spesifikasi
    pakai_litter = ask_yes_no("Apakah menggunakan litter (sekam padi)")
    vaksinasi = ask_yes_no("Apakah melakukan vaksinasi")
    kepadatan = ask_float("Kepadatan kandang (ekor per m²) [contoh: 10] :", min_value=0.1)

    warnings: list[str] = []
    analisis: list[str] = []
    dampak: list[str] = []
    rekom: list[str] = []

    # Rule 1: litter
    if not pakai_litter:
        warnings.append("Tidak menggunakan litter")
        analisis.append("Tanpa litter, kelembapan lantai lebih sulit dikontrol dan amonia cenderung meningkat.")
        dampak.append("Stress pernapasan meningkat, konsumsi pakan turun, risiko penyakit naik.")
        rekom.append("Gunakan litter (sekam padi) yang kering dan rutin dibolak-balik.")

    # Rule 2: vaksinasi
    if not vaksinasi:
        warnings.append("Program vaksinasi tidak dilakukan")
        analisis.append("Tanpa vaksin, risiko penyakit meningkat terutama pada fase starter.")
        dampak.append("Mortalitas dapat meningkat dan performa (FCR/bobot) menurun.")
        rekom.append("Lakukan vaksin hari ke-4 dan ke-7 (sesuaikan wilayah & saran dokter hewan).")

    # Rule 3: kepadatan kandang
    if kepadatan < standar.kepadatan_min:
        warnings.append("Kepadatan terlalu rendah")
        analisis.append("Kepadatan terlalu rendah bisa membuat pemanfaatan ruang kurang optimal.")
        dampak.append("Biaya per ekor bisa meningkat (efisiensi kandang turun).")
        rekom.append(f"Optimalkan kepadatan ke {standar.kepadatan_min}–{standar.kepadatan_max} ekor/m².")
    elif kepadatan > standar.kepadatan_max:
        warnings.append("Kepadatan terlalu tinggi")
        analisis.append("Overcrowding meningkatkan kompetisi pakan/minum dan memperburuk kualitas udara.")
        dampak.append("FCR memburuk, bobot tertahan, dan mortalitas berpotensi naik.")
        rekom.append(f"Kurangi kepadatan ke {standar.kepadatan_min}–{standar.kepadatan_max} ekor/m².")

    if not warnings:
        console.print(Markdown("## Status NORMAL\nManajemen dasar terlihat baik. Pertahankan praktik yang sudah berjalan."))
        log_event("diagnosa: normal")
        return

    warning(
        "Ditemukan potensi masalah manajemen.\n\n"
        "Peringatan:\n- "
        + "\n- ".join(warnings)
        + "\n\nAnalisis:\n- "
        + "\n- ".join(analisis)
        + "\n\nDampak terhadap produksi:\n- "
        + "\n- ".join(dampak)
        + "\n\nRekomendasi otomatis:\n- "
        + "\n- ".join(rekom)
    )

    log_event("diagnosa: selesai")
