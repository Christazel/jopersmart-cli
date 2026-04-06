from __future__ import annotations

import re

from rich.markdown import Markdown

from utils.helper import Standar, console, info, log_event, warning


def _jawab_umur(text: str, standar: Standar) -> str:
    """Jawaban berbasis umur (hari)."""
    match = re.search(r"\b(umur)\s*(\d{1,3})\b", text.lower())
    if not match:
        return "Format umur tidak dikenali. Contoh: 'umur 10'."

    umur = int(match.group(2))
    suhu = standar.pedoman.get("suhu", {})

    if umur <= 7:
        s = suhu.get("starter_0_7", "0-7 hari: jaga suhu hangat dan stabil.")
        return (
            f"Rekomendasi umur {umur} hari (starter):\n\n"
            f"- Suhu: {s}\n"
            "- Pastikan brooder aman, pakan & air selalu tersedia, litter kering."
        )
    if umur <= 21:
        s = suhu.get("grower_8_21", "8-21 hari: turunkan suhu bertahap.")
        return (
            f"Rekomendasi umur {umur} hari (grower):\n\n"
            f"- Suhu: {s}\n"
            "- Fokus ventilasi dan kebersihan tempat pakan/minum."
        )

    s = suhu.get("finisher_22_60", "22-60 hari: ventilasi baik, amonia rendah.")
    return (
        f"Rekomendasi umur {umur} hari (finisher):\n\n"
        f"- Suhu: {s}\n"
        "- Pantau bobot, konsumsi pakan, dan kepadatan agar tidak over."
    )


def konsultasi(standar: Standar) -> None:
    """Mode konsultasi: user mengetik pertanyaan sederhana berbasis keyword."""
    info(
        "Mode konsultasi (tanya cepat).\n\n"
        "Contoh input yang bisa Anda ketik:\n"
        "- umur 10\n"
        "- pakan\n"
        "- suhu\n"
        "- vaksin\n\n"
        "Ketik 'kembali' untuk kembali ke menu utama."
    )

    while True:
        q = console.input("\n[bold]Anda[/bold] (ketik pertanyaan/keyword)> ").strip()
        if not q:
            warning("Masukkan pertanyaan/keyword.")
            continue

        if q.lower() in {"kembali", "back", "menu"}:
            log_event("konsultasi: kembali")
            return

        log_event(f"konsultasi: {q}")

        # Rule-based routing: cocokkan keyword/format input
        ql = q.lower()
        if "umur" in ql:
            answer = _jawab_umur(q, standar)
            console.print(Markdown(answer))
            continue

        if any(k in ql for k in ["pakan", "feed"]):
            pakan = standar.pedoman.get("pakan", {})
            answer = (
                "Panduan pakan:\n\n"
                f"- {pakan.get('umum', 'Pastikan pakan berkualitas dan tidak putus.')}\n"
                f"- Catatan: {pakan.get('catatan_fcr', 'FCR lebih kecil umumnya lebih baik.')}"
            )
            console.print(Markdown(answer))
            continue

        if "suhu" in ql or "temperatur" in ql:
            suhu = standar.pedoman.get("suhu", {})
            answer = (
                "Panduan suhu pemeliharaan (ringkas):\n\n"
                f"- {suhu.get('starter_0_7', '0-7 hari: hangat stabil.')}\n"
                f"- {suhu.get('grower_8_21', '8-21 hari: turunkan bertahap.')}\n"
                f"- {suhu.get('finisher_22_60', '22-60 hari: ventilasi baik.')}"
            )
            console.print(Markdown(answer))
            continue

        if "vaksin" in ql or "vaksinasi" in ql:
            vaksin = standar.pedoman.get("vaksin", {})
            answer = (
                "Panduan vaksinasi (umum):\n\n"
                f"- {vaksin.get('hari_4', 'Vaksin hari ke-4.')}\n"
                f"- {vaksin.get('hari_7', 'Vaksin hari ke-7.')}\n\n"
                "Catatan: program vaksin bisa berbeda tiap daerah; ikuti saran dokter hewan."
            )
            console.print(Markdown(answer))
            continue

        console.print(
            Markdown(
                "Saya belum mengenali keyword itu. Coba: `umur <hari>`, `pakan`, `suhu`, atau `vaksin`."
            )
        )
