# Implementasi Kriptografi Kunci Publik: Diffie-Hellman & ElGamal

Repositori ini berisi implementasi algoritma pertukaran kunci **Diffie-Hellman** dan kriptosistem **ElGamal** yang dibangun dari nol (*from scratch*) menggunakan Python murni tanpa pustaka kriptografi eksternal. Proyek ini dirancang sebagai simulasi edukatif untuk mendemonstrasikan cara kerja aritmetika modular, akar primitif, dan masalah logaritma diskrit (*Discrete Logarithm Problem*).

---

## Daftar Isi
- [Konsep Dasar Kriptografi](#konsep-dasar-kriptografi)
  - [1. Pertukaran Kunci Diffie-Hellman](#1-pertukaran-kunci-diffie-hellman)
  - [2. Enkripsi & Dekripsi ElGamal](#2-enkripsi--dekripsi-elgamal)
- [Bedah Kode & Implementasi Proyek](#bedah-kode--implementasi-proyek)
  - [1. Pembangkit Bilangan Acak Semu (LCG)](#1-pembangkit-bilangan-acak-semu-lcg)
  - [2. Aritmetika Modular & Pencarian Akar Primitif](#2-aritmetika-modular--pencarian-akar-primitif)
  - [3. Implementasi Diffie-Hellman](#3-implementasi-diffie-hellman)
  - [4. Pengodean Teks ke Blok Numerik](#4-pengodean-teks-ke-blok-numerik)
  - [5. Implementasi Enkripsi & Dekripsi ElGamal](#5-implementasi-enkripsi--dekripsi-elgamal)
- [Keputusan Desain & Alasan Teknis](#keputusan-desain--alasan-teknis)
- [Cara Menjalankan Program](#cara-menjalankan-program)
- [Batasan Keamanan](#batasan-keamanan)

---

## Konsep Dasar Kriptografi

Kedua algoritma dalam proyek ini bertumpu pada **Masalah Logaritma Diskrit (DLP)**: menghitung $y = g^x \bmod p$ sangat mudah dilakukan secara komputasi, tetapi mencari nilai pangkat $x$ jika hanya diketahui $y$, $g$, dan $p$ membutuhkan upaya komputasi yang jauh lebih berat.

### 1. Pertukaran Kunci Diffie-Hellman
Diffie-Hellman memungkinkan dua pihak (**Alice** dan **Bob**) menyepakati sebuah kunci rahasia bersama melalui saluran komunikasi publik tanpa pernah mengirimkan kunci privat mereka.

1. **Parameter Publik:** Alice dan Bob menyepakati bilangan prima besar $p$ dan akar primitif $g$ (di mana $1 < g < p$).
2. **Pemilihan Kunci Privat:** Alice memilih bilangan acak rahasia $a$, dan Bob memilih bilangan acak rahasia $b$.
3. **Pertukaran Kunci Publik:** Alice menghitung $A = g^a \bmod p$ dan Bob menghitung $B = g^b \bmod p$, lalu keduanya saling bertukar nilai tersebut.
4. **Pembentukan Kunci Sesi Bersama ($K$):**
   - Alice menghitung $K = B^a \bmod p = (g^b)^a \bmod p$.
   - Bob menghitung $K' = A^b \bmod p = (g^a)^b \bmod p$.
   - Keduanya memperoleh nilai $K = K'$ yang identik.

### 2. Enkripsi & Dekripsi ElGamal
ElGamal memperluas konsep Diffie-Hellman menjadi sistem kriptografi asimetris untuk mengenkripsi dan mendekripsi pesan. Berbeda dengan RSA, ElGamal bersifat **probabilistik**—pesan yang sama menghasilkan *ciphertext* yang berbeda setiap kali dienkripsi karena penggunaan kunci acak sementara (*ephemeral key*) $k$.

1. **Pembangkitan Kunci (Penerima):** Memilih kunci privat $x$, lalu menghitung kunci publik $y = g^x \bmod p$. Kunci publik lengkap adalah $(p, g, y)$.
2. **Enkripsi (Pengirim):** Untuk setiap blok pesan $m$, dipilih bilangan acak sementara $k$, lalu dihitung pasangan *ciphertext* $(c_1, c_2)$:
   $$c_1 = g^k \bmod p, \qquad c_2 = (m \cdot y^k) \bmod p$$
3. **Dekripsi (Penerima):** Menggunakan kunci privat $x$ untuk menghitung faktor penyamar $s = c_1^x \bmod p$, lalu mengalikan $c_2$ dengan invers modular $s^{-1}$:
   $$m = (c_2 \cdot s^{-1}) \bmod p$$

---

## Bedah Kode & Implementasi Proyek

Berikut adalah rincian setiap bagian kode beserta penjelasan cara kerjanya:

### 1. Pembangkit Bilangan Acak Semu (LCG)

```python
SEED_AWAL = 739391
_seed_saat_ini = SEED_AWAL

def angka_acak(minimum: int, maksimum: int) -> int:
    global _seed_saat_ini
    _seed_saat_ini = (1103515245 * _seed_saat_ini + 12345) % 2147483648
    return minimum + _seed_saat_ini % (maksimum - minimum + 1)
```

**Maksud Kode:**
Fungsi ini menerapkan rumus *Linear Congruential Generator* ($X_{n+1} = (aX_n + c) \bmod m$) untuk membangkitkan bilangan bulat acak dalam rentang `[minimum, maksimum]`. Dengan membangun PRNG sendiri tanpa mengimpor modul `random`, seluruh alur pembangkitan parameter dapat ditelusuri secara matematis.

---

### 2. Aritmetika Modular & Pencarian Akar Primitif

```python
def pangkat_modular(basis: int, eksponen: int, modulus: int) -> int:
    hasil = 1
    basis %= modulus
    while eksponen > 0:
        if eksponen % 2 == 1:
            hasil = (hasil * basis) % modulus
        basis = (basis * basis) % modulus
        eksponen //= 2
    return hasil

def cari_akar_primitif(p: int) -> int | None:
    faktor = faktor_prima(p - 1)
    for g in range(2, p):
        if all(pangkat_modular(g, (p - 1) // q, p) != 1 for q in faktor):
            return g
    return None
```

**Maksud Kode:**
- **`pangkat_modular()`** menggunakan algoritma *Exponentiation by Squaring* (pemangkatan biner). Alih-alih mengalikan `basis` sebanyak `eksponen` kali, pangkat dibagi dua berulang kali (`eksponen //= 2`) sehingga perhitungan tetap cepat dan tidak memakan memori besar.
- **`cari_akar_primitif()`** mencari nilai generator $g$ terkecil yang mampu menghasilkan seluruh elemen grup $\{1, 2, \dots, p-1\}$ saat dipangkatkan. Kandidat $g$ dinyatakan valid jika $g^{(p-1)/q} \not\equiv 1 \pmod p$ untuk setiap faktor prima $q$ dari $p - 1$.

---

### 3. Implementasi Diffie-Hellman

```python
# Pembangkitan kunci privat & publik
a = angka_acak(2, p - 2)
b = angka_acak(2, p - 2)
A = pangkat_modular(g, a, p)
B = pangkat_modular(g, b, p)

# Perhitungan kunci sesi bersama
K_alice = pangkat_modular(B, a, p)
K_bob = pangkat_modular(A, b, p)
```

**Maksud Kode:**
Kode di atas mensimulasikan dua entitas terpisah. Variabel `a` dan `b` merepresentasikan rahasia lokal yang tidak pernah dikirimkan, sedangkan `A` dan `B` dipertukarkan. Pada baris akhir, Alice memangkatkan `B` dengan `a`, sementara Bob memangkatkan `A` dengan `b`, menghasilkan nilai `K_alice == K_bob`.

---

### 4. Pengodean Teks ke Blok Numerik

```python
def teks_ke_blok(teks: str) -> tuple[list[int], str]:
    teks_bersih = "".join(c for c in teks.upper() if "A" <= c <= "Z")
    panjang_asli = len(teks_bersih)
    angka = "".join(f"{ord(c) - ord('A'):02d}" for c in teks_bersih)

    if panjang_asli % 2 == 1:
        angka += "23"  # Tambahkan padding huruf 'X'

    blok = [int(angka[i:i + 4]) for i in range(0, len(angka), 4)]
    return blok, teks_bersih
```

**Maksud Kode:**
Operasi matematika ElGamal hanya bekerja pada bilangan bulat, bukan teks. Fungsi ini menyaring huruf `A-Z`, mengonversi tiap huruf menjadi dua digit (`A=00` hingga `Z=25`), lalu menggabungkan setiap dua huruf menjadi satu blok angka 4 digit (misalnya `"HALO"` menjadi `["0700", "1114"]` $\rightarrow$ `[700, 1114]`). Jika panjang huruf ganjil, ditambahkan angka `"23"` (`X`) sebagai penggenap (*padding*) yang nantinya akan dipangkas kembali saat dekripsi berdasarkan `panjang_asli`.

---

### 5. Implementasi Enkripsi & Dekripsi ElGamal

```python
# Enkripsi per blok oleh Bob
for m in blok:
    k = angka_acak(2, p - 2)
    c1 = pangkat_modular(g, k, p)
    faktor_pengali = pangkat_modular(y, k, p)
    c2 = (m * faktor_pengali) % p
    cipher.append((c1, c2))

# Dekripsi per blok oleh Alice
for c1, c2 in cipher:
    s = pangkat_modular(c1, x, p)
    s_invers = invers_modular(s, p)
    m = (c2 * s_invers) % p
    hasil_blok.append(m)
```

**Maksud Kode:**
- **Saat Enkripsi:** Setiap blok `m` dikalikan dengan faktor penyamar $y^k \bmod p$ untuk membentuk `c2`, sementara `c1` menyimpan petunjuk nilai $g^k \bmod p$. Karena `k` selalu dibangkitkan ulang di dalam loop, dua blok huruf yang sama dalam satu pesan akan menghasilkan pasangan `(c1, c2)` yang berbeda.
- **Saat Dekripsi:** Karena dalam aritmetika modular tidak ada operasi pembagian langsung, Alice menghitung $s = c_1^x \bmod p$ (yang secara matematis bernilai sama dengan $y^k \bmod p$), lalu mencari invers perkaliannya menggunakan `invers_modular()` (Algoritma Euclidean Diperluas) untuk menghilangkan faktor penyamar dan memulihkan `m`.

---

## Keputusan Desain & Alasan Teknis

1. **Mengapa Menggunakan Seed Statis (`739391`)?**
   - **Reproduksibilitas (*Determinism*):** Penggunaan *seed* tetap memastikan bilangan prima $p$, akar primitif $g$, dan kunci acak yang terbentuk selalu konsisten di setiap eksekusi. Hal ini memudahkan proses verifikasi hitungan manual (*tracing*) saat presentasi atau evaluasi akademik.
2. **Mengapa Bilangan Prima $p \in [3000, 5000]$?**
   - **Syarat Batas Plainteks ($m < p$):** Nilai blok 4 digit terbesar yang mungkin terbentuk adalah **`2525`** (pasangan huruf `ZZ`). Oleh karena itu, modulus prima $p$ harus lebih besar dari `2525` agar nilai blok tidak terpotong oleh operasi modulo ($m \bmod p$).
   - **Kecepatan Komputasi:** Rentang `3000–5000` cukup besar untuk menampung seluruh kombinasi dua huruf, sekaligus cukup kecil agar pencarian akar primitif $g$ berlangsung instan tanpa jeda.
3. **Mengapa Menggabungkan 2 Huruf per Blok?**
   - Mengenkripsi 2 huruf sekaligus (4 digit) memangkas jumlah operasi perpangkatan modular hingga setengahnya dibandingkan enkripsi per satu karakter, sekaligus memperlihatkan konsep dasar *block encoding*.

---

## Cara Menjalankan Program

1. Pastikan **Python 3.10+** sudah terpasang di sistem Anda.
2. Kloning repositori ini dan masuk ke direktori proyek:
   ```bash
   git clone <url-repositori-anda>
   cd <nama-folder-repositori>
   ```
3. Jalankan skrip utama:
   ```bash
   python nama_file_program.py
   ```
4. Masukkan pesan teks (contoh: `HALO` atau `KRIPTOGRAFI`) saat diminta pada tahap simulasi ElGamal.

---

## Batasan Keamanan

> **Catatan Penting:**

- **Ukuran Prima Kecil:** Bilangan prima $p < 5000$ dapat dipecahkan dengan serangan *brute-force* dalam hitungan milidetik. Sistem nyata mensyaratkan bilangan prima minimal **2048-bit** atau menggunakan *Elliptic Curve Cryptography* (ECC).
- **PRNG Deterministik:** LCG dengan *seed* statis mudah ditebak; implementasi nyata wajib menggunakan CSPRNG (*Cryptographically Secure PRNG*) seperti modul `secrets` di Python.
- **Mode Operasi Sederhana:** Setiap blok pesan dienkripsi secara independen tanpa skema *padding* kriptografis modern seperti OAEP.