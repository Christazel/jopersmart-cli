from __future__ import annotations

from rich.prompt import Prompt

from bot.diagnosa import diagnosa
from bot.evaluasi import evaluasi
from bot.konsultasi import konsultasi
from utils.helper import console, header_panel, info, load_standar, log_event, setup_logging, warning


def bantuan() -> None:
    # Ringkasan fungsi menu untuk pengguna
    info(
        "Menu bantuan:\n\n"
        "- konsultasi: tanya info pemeliharaan (umur/pakan/suhu/vaksin)\n"
        "- evaluasi: hitung FCR (estimasi) dan mortalitas, bandingkan standar\n"
        "- diagnosa: deteksi kesalahan manajemen (litter, vaksin, kepadatan)\n\n"
        "Tips:\n"
        "- Di konsultasi, ketik: 'umur 10' atau 'pakan'\n"
        "- Gunakan angka yang wajar agar hasil lebih akurat."
    )


def main() -> None:
    # Setup awal: logging + muat standar dari JSON
    setup_logging()
    standar = load_standar()

    console.clear()
    console.print(header_panel())

    while True:
        # Menu utama sesuai spesifikasi
        console.print("\n[bold]Menu Utama[/bold]")
        console.print("1) konsultasi  - tanya cepat (umur/pakan/suhu/vaksin)")
        console.print("2) evaluasi    - hitung FCR & mortalitas (banding standar)")
        console.print("3) diagnosa    - cek manajemen (litter, vaksin, kepadatan)")
        console.print("4) bantuan     - cara pakai & contoh input")
        console.print("5) exit        - keluar")

        choice = Prompt.ask("Pilih menu (1-5 atau ketik nama menu)", default="1").strip().lower()
        log_event(f"menu: {choice}")

        if choice in {"1", "konsultasi"}:
            konsultasi(standar)
            continue

        if choice in {"2", "evaluasi"}:
            evaluasi(standar)
            continue

        if choice in {"3", "diagnosa"}:
            diagnosa(standar)
            continue

        if choice in {"4", "bantuan", "help"}:
            bantuan()
            continue

        if choice in {"5", "exit", "keluar", "q", "quit"}:
            console.print("Sampai jumpa.")
            return

        warning("Pilihan tidak valid. Silakan pilih 1-5 atau ketik nama menu.")


if __name__ == "__main__":
    main()
