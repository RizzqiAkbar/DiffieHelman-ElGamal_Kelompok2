# ============================================================
# 0. GENERATOR BILANGAN ACAK SEMU (LCG)
# ============================================================

SEED_AWAL = 739391
_seed_saat_ini = SEED_AWAL


def angka_acak(minimum: int, maksimum: int) -> int:
    """Menghasilkan bilangan bulat acak dalam rentang [minimum, maksimum]."""
    global _seed_saat_ini
    _seed_saat_ini = (1103515245 * _seed_saat_ini + 12345) % 2147483648
    return minimum + _seed_saat_ini % (maksimum - minimum + 1)


# ============================================================
# 1. OPERASI MATEMATIKA DASAR & TEORI BILANGAN
# ============================================================

def pangkat_modular(basis: int, eksponen: int, modulus: int) -> int:
    """Menghitung (basis^eksponen) mod modulus dengan exponentiation by squaring."""
    hasil = 1
    basis %= modulus

    while eksponen > 0:
        if eksponen % 2 == 1:
            hasil = (hasil * basis) % modulus
        basis = (basis * basis) % modulus
        eksponen //= 2

    return hasil


def adalah_prima(n: int) -> bool:
    """Memeriksa apakah n adalah bilangan prima."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2

    pembagi = 3
    while pembagi * pembagi <= n:
        if n % pembagi == 0:
            return False
        pembagi += 2

    return True


def cari_prima(minimum: int, maksimum: int) -> int | None:
    """Mencari satu bilangan prima secara acak pada rentang [minimum, maksimum]."""
    mulai = angka_acak(minimum, maksimum)
    panjang = maksimum - minimum + 1

    for i in range(panjang):
        kandidat = minimum + (mulai - minimum + i) % panjang
        if adalah_prima(kandidat):
            return kandidat

    return None


def faktor_prima(n: int) -> list[int]:
    """Mengembalikan daftar faktor prima unik dari n."""
    faktor = []
    d = 2

    while d * d <= n:
        if n % d == 0:
            faktor.append(d)
            while n % d == 0:
                n //= d
        d += 1

    if n > 1:
        faktor.append(n)

    return faktor


def cari_akar_primitif(p: int) -> int | None:
    """Mencari akar primitif terkecil untuk bilangan prima p."""
    faktor = faktor_prima(p - 1)

    for g in range(2, p):
        if all(pangkat_modular(g, (p - 1) // q, p) != 1 for q in faktor):
            return g

    return None


def invers_modular(a: int, p: int) -> int | None:
    """Menghitung invers modular a^(-1) mod p menggunakan Euclidean diperluas."""
    t, t_baru = 0, 1
    r, r_baru = p, a % p

    while r_baru != 0:
        q = r // r_baru
        t, t_baru = t_baru, t - q * t_baru
        r, r_baru = r_baru, r - q * r_baru

    if r != 1:
        return None

    return t % p


# ============================================================
# 2. DEMONSTRASI AKAR PRIMITIF DAN LOGARITMA DISKRIT
# ============================================================

def demonstrasi_dasar(p: int, g: int) -> None:
    print("\n" + "=" * 60)
    print("DASAR: AKAR PRIMITIF DAN LOGARITMA DISKRIT")
    print("=" * 60)
    print(f"Bilangan prima p = {p}")
    print(f"Akar primitif g  = {g}")

    print("\nPerpangkatan g^x mod p:")
    for x in range(1, min(p, 12)):
        hasil = pangkat_modular(g, x, p)
        print(f"g^{x} mod {p} = {hasil}")

    print("\nSetiap pangkat menghasilkan nilai unik modulo p dalam satu siklus penuh.")

    # Contoh pencarian logaritma diskrit (brute-force)
    target_x = 5
    y = pangkat_modular(g, target_x, p)
    print("\nContoh logaritma diskrit:")
    print(f"Diketahui g = {g}, p = {p}, y = {y}")

    for x in range(p - 1):
        if pangkat_modular(g, x, p) == y:
            print(f"Ditemukan x = {x} (karena {g}^{x} mod {p} = {y})")
            break


# ============================================================
# 3. PERTUKARAN KUNCI DIFFIE-HELLMAN
# ============================================================

def diffie_hellman(p: int, g: int) -> None:
    print("\n" + "=" * 60)
    print("DIFFIE-HELLMAN: PERTUKARAN KUNCI")
    print("=" * 60)

    # Tahap 1 & 2: Parameter publik dan kunci privat masing-masing pihak
    a = angka_acak(2, p - 2)
    b = angka_acak(2, p - 2)

    # Tahap 3: Pembangkitan kunci publik
    A = pangkat_modular(g, a, p)
    B = pangkat_modular(g, b, p)

    print(f"\nTahap 1: Parameter publik  -> p = {p}, g = {g}")
    print(f"Tahap 2: Kunci privat      -> Alice (a) = {a}, Bob (b) = {b}")
    print(f"Tahap 3: Kunci publik      -> Alice (A) = {A}, Bob (B) = {B}")
    print("Tahap 4: Pertukaran kunci  -> Alice mengirim A ke Bob; Bob mengirim B ke Alice.")

    # Tahap 5: Perhitungan kunci sesi bersama
    K_alice = pangkat_modular(B, a, p)
    K_bob = pangkat_modular(A, b, p)

    print("\nTahap 5: Menghitung kunci sesi")
    print(f"Alice: K  = B^a mod p = {K_alice}")
    print(f"Bob  : K' = A^b mod p = {K_bob}")

    if K_alice == K_bob:
        print(f"\nBERHASIL: K = K' = {K_alice} (Kunci sesi bersama identik).")
    else:
        print("\nGAGAL: Kunci sesi berbeda.")


# ============================================================
# 4. KONVERSI PESAN (ENCODING A=00 .. Z=25 KE BLOK 4 DIGIT)
# ============================================================

def teks_ke_blok(teks: str) -> tuple[list[int], str]:
    """Mengonversi huruf A-Z menjadi daftar blok integer 4 digit (2 huruf/blok)."""
    teks_bersih = "".join(c for c in teks.upper() if "A" <= c <= "Z")
    if not teks_bersih:
        return [], ""

    panjang_asli = len(teks_bersih)
    angka = "".join(f"{ord(c) - ord('A'):02d}" for c in teks_bersih)

    # Tambahkan padding 'X' (23) jika jumlah huruf ganjil
    if panjang_asli % 2 == 1:
        angka += "23"

    blok = [int(angka[i:i + 4]) for i in range(0, len(angka), 4)]
    return blok, teks_bersih


def blok_ke_teks(blok: list[int], panjang_asli: int) -> str:
    """Mengembalikan daftar blok integer 4 digit menjadi teks A-Z."""
    angka = "".join(f"{nilai:04d}" for nilai in blok)
    karakter = []

    for i in range(0, len(angka), 2):
        nilai = int(angka[i:i + 2])
        if 0 <= nilai <= 25:
            karakter.append(chr(ord("A") + nilai))
        else:
            karakter.append("?")  # Penanda jika terjadi kesalahan dekripsi

    return "".join(karakter)[:panjang_asli]


# ============================================================
# 5. KRIPTOSISTEM ELGAMAL (KEYGEN, ENKRIPSI, DEKRIPSI)
# ============================================================

def elgamal(p: int, g: int) -> None:
    print("\n" + "=" * 60)
    print("ELGAMAL: ENKRIPSI DAN DEKRIPSI")
    print("=" * 60)

    teks = input("\nMasukkan pesan huruf (contoh HALO): ")
    blok, teks_asli = teks_ke_blok(teks)

    if not blok:
        print("Pesan harus berisi setidaknya satu huruf A-Z.")
        return

    if any(m >= p for m in blok):
        print(f"Error: Terdapat blok pesan >= p ({p}). Gunakan prima yang lebih besar.")
        return

    # Tahap 1 & 2: Pembangkitan kunci Alice (Penerima)
    x = angka_acak(2, p - 2)
    y = pangkat_modular(g, x, p)

    print(f"\nTahap 1: Parameter publik  -> p = {p}, g = {g}")
    print(f"Tahap 2: Kunci Alice       -> Privat (x) = {x}, Publik (y) = {y}")
    print(f"Tahap 3: Konversi pesan    -> '{teks_asli}' -> Blok: {blok}")

    # Tahap 4: Enkripsi oleh Bob (Pengirim)
    cipher: list[tuple[int, int]] = []
    print("\nTahap 4: Enkripsi oleh Bob")

    for m in blok:
        k = angka_acak(2, p - 2)
        c1 = pangkat_modular(g, k, p)
        faktor_pengali = pangkat_modular(y, k, p)
        c2 = (m * faktor_pengali) % p
        cipher.append((c1, c2))

        print(f"  Blok m={m:04d} | k={k} -> c1={c1}, y^k={faktor_pengali}, c2={c2} -> Cipher: {(c1, c2)}")

    print(f"\nCiphertext lengkap: {cipher}")

    # Tahap 5: Dekripsi oleh Alice (Penerima)
    hasil_blok: list[int] = []
    print("\nTahap 5: Dekripsi oleh Alice")

    for c1, c2 in cipher:
        s = pangkat_modular(c1, x, p)
        s_invers = invers_modular(s, p)
        if s_invers is None:
            print("Gagal menghitung invers modular.")
            return

        m = (c2 * s_invers) % p
        hasil_blok.append(m)
        print(f"  Cipher {(c1, c2)} -> c1^x={s}, invers={s_invers} -> m={m:04d}")

    teks_hasil = blok_ke_teks(hasil_blok, len(teks_asli))

    print("\nHasil Akhir:")
    print(f"  Blok hasil dekripsi : {hasil_blok}")
    print(f"  Pesan asli          : {teks_asli}")
    print(f"  Pesan hasil dekripsi: {teks_hasil}")

    if teks_hasil == teks_asli:
        print("BERHASIL: Pesan berhasil dipulihkan sepenuhnya.")
    else:
        print("GAGAL: Pesan hasil dekripsi tidak cocok.")


# ============================================================
# 6. PROGRAM UTAMA
# ============================================================

def main() -> None:
    print("=" * 60)
    print(" PROGRAM DIFFIE-HELLMAN DAN ELGAMAL")
    print("=" * 60)

    # p > 2525 wajib dipenuhi agar semua kombinasi 2 huruf ('ZZ' = 2525) < p
    p = cari_prima(3000, 5000)
    if p is None:
        print("Bilangan prima tidak ditemukan.")
        return

    g = cari_akar_primitif(p)
    if g is None:
        print("Akar primitif tidak ditemukan.")
        return

    print(f"\nParameter Sistem Terpilih -> Prima (p) = {p}, Akar Primitif (g) = {g}")

    demonstrasi_dasar(p, g)
    diffie_hellman(p, g)
    elgamal(p, g)

    print("\n" + "=" * 60)
    print("SELURUH PROSES SELESAI")
    print("=" * 60)


if __name__ == "__main__":
    main()