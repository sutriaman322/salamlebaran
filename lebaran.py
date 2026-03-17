import time
import sys

def cetak_ucapan():
    pesan = [
        "==========================================================",
        "                                                          ",
        "              🌙 SELAMAT HARI RAYA IDUL FITRI 🌙          ",
        "                                                          ",
        "      تَقَبَّلَ اللَّهُ مِنَّا وَمِنْكُمْ صِيَامَنَا وَصِيَامَكُمْ      ",
        "                                                          ",
        "              Taqabbalallahu minna wa minkum              ",
        "                  Minal Aidin Wal Faizin                  ",
        "                Mohon Maaf Lahir dan Batin                ",
        "                                                          ",
        "          Semoga keberkahan, kebahagiaan, dan             ",
        "          kedamaian selalu menyertai langkah kita.        ",
        "                                                          ",
        "                  Salam hangat dari:                      ",
        "                 ✨ KELUARGA SUTRIAMAN ✨                 ",
        "                                                          ",
        "=========================================================="
    ]

    print("\n")
    for baris in pesan:
        print(baris)
        # Efek jeda (delay) agar teks muncul satu persatu secara dramatis
        time.sleep(0.3) 
    print("\n")

if __name__ == "__main__":
    cetak_ucapan()
