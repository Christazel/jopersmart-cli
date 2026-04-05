from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from rich.console import Console
from rich.panel import Panel
from rich.text import Text


APP_NAME = "Smart Farm CLI Bot - Ayam Joper"
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
HISTORY_DIR = BASE_DIR / "history"
LOG_DIR = BASE_DIR / "logs"

console = Console()


@dataclass(frozen=True)
class Standar:
    bobot_ideal_umur_60_hari_gram: float
    fcr_min: float
    fcr_max: float
    mortalitas_persen_max: float
    kepadatan_min: float
    kepadatan_max: float
    pedoman: dict[str, Any]


def setup_logging() -> None:
    """Setup logging sederhana untuk aktivitas user (opsional)."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_file = LOG_DIR / "activity.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[logging.FileHandler(log_file, encoding="utf-8"), logging.StreamHandler()],
    )


def log_event(event: str) -> None:
    try:
        logging.info(event)
    except Exception:
        # Jangan sampai logging mematikan app
        pass


def load_standar(path: Optional[Path] = None) -> Standar:
    """Muat standar dari JSON."""
    if path is None:
        path = DATA_DIR / "standar.json"

    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    standar = raw.get("standar", {})
    pedoman = raw.get("pedoman", {})

    return Standar(
        bobot_ideal_umur_60_hari_gram=float(standar["bobot_ideal_umur_60_hari_gram"]),
        fcr_min=float(standar["fcr"]["min"]),
        fcr_max=float(standar["fcr"]["max"]),
        mortalitas_persen_max=float(standar["mortalitas_persen_max"]),
        kepadatan_min=float(standar["kepadatan_ekor_per_m2"]["min"]),
        kepadatan_max=float(standar["kepadatan_ekor_per_m2"]["max"]),
        pedoman=pedoman,
    )


def header_panel() -> Panel:
    text = Text(APP_NAME, style="bold")
    text.append("\nBot evaluasi manajemen pemeliharaan (rule-based)")
    return Panel(text, title="Smart Farm", subtitle="Ayam Joper", expand=False)


def info(msg: str) -> None:
    console.print(Panel(msg, title="INFO", border_style="cyan", expand=False))


def success(msg: str) -> None:
    console.print(Panel(msg, title="SUKSES", border_style="green", expand=False))


def warning(msg: str) -> None:
    console.print(Panel(msg, title="PERINGATAN", border_style="red", expand=False))


def ask_str(prompt: str, *, allow_empty: bool = False) -> str:
    while True:
        try:
            value = console.input(f"[bold]{prompt}[/bold] ").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\nKeluar.")
            raise SystemExit(0)

        if value or allow_empty:
            return value

        warning("Input tidak boleh kosong.")


def ask_int(prompt: str, *, min_value: Optional[int] = None, max_value: Optional[int] = None) -> int:
    while True:
        raw = ask_str(prompt)
        try:
            value = int(raw)
        except ValueError:
            warning("Masukkan angka bulat yang valid.")
            continue

        if min_value is not None and value < min_value:
            warning(f"Nilai minimal adalah {min_value}.")
            continue
        if max_value is not None and value > max_value:
            warning(f"Nilai maksimal adalah {max_value}.")
            continue

        return value


def ask_float(prompt: str, *, min_value: Optional[float] = None, max_value: Optional[float] = None) -> float:
    while True:
        raw = ask_str(prompt).replace(",", ".")
        try:
            value = float(raw)
        except ValueError:
            warning("Masukkan angka yang valid.")
            continue

        if min_value is not None and value < min_value:
            warning(f"Nilai minimal adalah {min_value}.")
            continue
        if max_value is not None and value > max_value:
            warning(f"Nilai maksimal adalah {max_value}.")
            continue

        return value


def ask_yes_no(prompt: str) -> bool:
    while True:
        raw = ask_str(f"{prompt} (y/n):").lower()
        if raw in {"y", "yes"}:
            return True
        if raw in {"n", "no"}:
            return False
        warning("Jawab dengan 'y' atau 'n'.")


def save_history(record: dict[str, Any]) -> Optional[Path]:
    """Simpan riwayat evaluasi (opsional)."""
    try:
        HISTORY_DIR.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d-%H%M%S")
        path = HISTORY_DIR / f"evaluasi-{ts}.json"
        with path.open("w", encoding="utf-8") as f:
            json.dump(record, f, ensure_ascii=False, indent=2)
        return path
    except Exception:
        return None
