# Pomodoro CLI

Timer fokus sederhana di terminal dengan teknik Pomodoro: kerja fokus
25 menit, istirahat 5 menit, lalu ulangi. Hitung mundur tampil langsung
di terminal dan bel terminal berbunyi saat sesi selesai.

## Cara pakai

```bash
# Pengaturan bawaan: fokus 25 menit, istirahat 5 menit, 4 sesi
python3 pomodoro.py

# Atur sendiri lama fokus, istirahat, dan jumlah sesi
python3 pomodoro.py --fokus 50 --istirahat 10 --sesi 4

# Mode uji cepat (satu sesi selama 10 detik)
python3 pomodoro.py --detik 10
```

Tekan `Ctrl+C` kapan saja untuk berhenti.

## Pilihan

| Pilihan | Keterangan | Bawaan |
|---|---|---|
| `--fokus` | Lama sesi fokus (menit) | 25 |
| `--istirahat` | Lama istirahat (menit) | 5 |
| `--sesi` | Jumlah sesi fokus | 4 |
| `--detik` | Mode uji: satu sesi selama N detik | — |

## Kebutuhan

Python 3, tanpa library tambahan.
