#!/usr/bin/env python3
"""
Pomodoro CLI — timer fokus sederhana di terminal.

Teknik Pomodoro: kerja fokus 25 menit, istirahat 5 menit, ulangi.
Program ini menampilkan hitung mundur langsung di terminal dan
membunyikan bel terminal saat sesi selesai.

Contoh pakai:
    python3 pomodoro.py                 # fokus 25 menit, istirahat 5 menit
    python3 pomodoro.py --fokus 50 --istirahat 10 --sesi 4
    python3 pomodoro.py --detik 10      # mode uji cepat 10 detik
"""

import argparse
import sys
import time


def format_waktu(detik: int) -> str:
    """Ubah jumlah detik menjadi format MM:DD."""
    menit, sisa = divmod(max(detik, 0), 60)
    return f"{menit:02d}:{sisa:02d}"


def hitung_mundur(label: str, total_detik: int) -> None:
    """Tampilkan hitung mundur untuk satu sesi."""
    print(f"\n{label} — {format_waktu(total_detik)}")
    akhir = time.monotonic() + total_detik
    try:
        while True:
            sisa = int(round(akhir - time.monotonic()))
            if sisa <= 0:
                break
            print(f"\r  Sisa waktu: {format_waktu(sisa)}  ", end="", flush=True)
            time.sleep(min(1.0, max(0.05, akhir - time.monotonic())))
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")
        raise SystemExit(0)
    print(f"\r  Sisa waktu: 00:00  ")
    # Bel terminal sebagai tanda sesi selesai.
    print("\aSelesai!", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Timer Pomodoro sederhana untuk fokus kerja/belajar."
    )
    parser.add_argument("--fokus", type=int, default=25,
                        help="lama sesi fokus dalam menit (default: 25)")
    parser.add_argument("--istirahat", type=int, default=5,
                        help="lama istirahat dalam menit (default: 5)")
    parser.add_argument("--sesi", type=int, default=4,
                        help="jumlah sesi fokus (default: 4)")
    parser.add_argument("--detik", type=int, default=None,
                        help="mode uji: satu sesi fokus selama N detik")
    args = parser.parse_args()

    if args.detik is not None:
        if args.detik <= 0:
            parser.error("--detik harus lebih dari 0")
        hitung_mundur("Sesi uji", args.detik)
        return 0

    if args.fokus <= 0 or args.istirahat < 0 or args.sesi <= 0:
        parser.error("--fokus dan --sesi harus lebih dari 0, --istirahat tidak boleh negatif")

    print("Pomodoro CLI")
    print(f"Fokus {args.fokus} menit, istirahat {args.istirahat} menit, {args.sesi} sesi.")
    print("Tekan Ctrl+C untuk berhenti.")

    for sesi in range(1, args.sesi + 1):
        hitung_mundur(f"Sesi fokus {sesi}/{args.sesi}", args.fokus * 60)
        if sesi < args.sesi and args.istirahat > 0:
            hitung_mundur("Istirahat", args.istirahat * 60)

    print("\nSemua sesi selesai. Kerja bagus!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
