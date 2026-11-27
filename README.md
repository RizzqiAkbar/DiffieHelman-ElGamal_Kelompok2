# Implementasi Kriptografi Kunci Publik: Diffie-Hellman & ElGamal

Repositori ini berisi implementasi algoritma pertukaran kunci **Diffie-Hellman** dan kriptosistem **ElGamal** yang dibangun dari nol (*from scratch*) menggunakan Python murni tanpa pustaka kriptografi eksternal. Proyek ini dirancang sebagai simulasi edukatif untuk mendemonstrasikan cara kerja aritmetika modular, akar primitif, dan masalah logaritma diskrit (*Discrete Logarithm Problem*).

---

## Anggota
|Nama|NRP|
|---|---|
|Zaenal Mustofa|5027241018|
|Rizqi Akbar|5027241044|
|Hanif Mawla Faizi|5027241064|

---

## Daftar Isi

* [Konsep Dasar Kriptografi](#konsep-dasar-kriptografi)
  * [1. Pertukaran Kunci Diffie-Hellman](#1-pertukaran-kunci-diffie-hellman)
  * [2. Enkripsi & Dekripsi ElGamal](#2-enkripsi--dekripsi-elgamal)
* [Ringkasan Tiap Fungsi](#ringkasan-tiap-fungsi)
* [Bedah Kode Lengkap (Mayoritas Fungsi)](#bedah-kode-lengkap-mayoritas-fungsi)
  * [1. Pembangkit Bilangan Acak (`angka_acak`)](#1-pembangkit-bilangan-acak-angka_acak)
  * [2. Eksponensiasi Modular (`pangkat_modular`)](#2-eksponensiasi-modular-pangkat_modular)
  * [3. Deteksi & Pencarian Prima (`adalah_prima` & `cari_prima`)](#3-deteksi--pencarian-prima-adalah_prima--cari_prima)
  * [4. Faktorisasi & Akar Primitif (`faktor_prima` & `cari_akar_primitif`)](#4-faktorisasi--akar-primitif-faktor_prima--cari_akar_primitif)
  * [5. Invers Modular (`invers_modular`)](#5-invers-modular-invers_modular)
  * [6. Konversi Teks & Blok (`teks_ke_blok` & `blok_ke_teks`)](#6-konversi-teks--blok-teks_ke_blok--blok_ke_teks)
  * [7. Simulasi Diffie-Hellman (`diffie_hellman`)](#7-simulasi-diffie-hellman-diffie_hellman)
  * [8. Enkripsi & Dekripsi ElGamal (`elgamal`)](#8-enkripsi--dekripsi-elgamal-elgamal)
* [Keputusan Desain & Alasan Teknis](#keputusan-desain--alasan-teknis)
* [Cara Menjalankan Program](#cara-menjalankan-program)
* [Batasan Keamanan](#batasan-keamanan)

---

## Konsep Dasar Kriptografi

Kedua algoritma dalam proyek ini bertumpu pada **Masalah Logaritma Diskrit (DLP)**: menghitung $y = g^x \bmod p$ sangat mudah dilakukan secara komputasi, tetapi mencari nilai pangkat $x$ jika hanya diketahui $y$, $g$, dan $p$ membutuhkan upaya komputasi yang jauh lebih berat.

### 1. Pertukaran Kunci Diffie-Hellman

Diffie-Hellman memungkinkan dua pihak (**Alice** dan **Bob**) menyepakati sebuah kunci rahasia bersama melalui saluran komunikasi publik tanpa pernah mengirimkan kunci privat mereka.

1. **Parameter Publik:** Alice dan Bob menyepakati bilangan prima besar $p$ dan akar primitif $g$ (di mana $1 < g < p$).
2. **Pemilihan Kunci Privat:** Alice memilih bilangan acak rahasia $a$, dan Bob memilih bilangan acak rahasia $b$.
3. **Pertukaran Kunci Publik:** Alice menghitung $A = g^a \bmod p$ dan Bob menghitung $B = g^b \bmod p$, lalu keduanya saling bertukar nilai tersebut.
4. **Pembentukan Kunci Sesi Bersama ($K$):**
   * Alice menghitung $K = B^a \bmod p = (g^b)^a \bmod p$.
   * Bob menghitung $K' = A^b \bmod p = (g^a)^b \bmod p$.
   * Keduanya memperoleh nilai $K = K'$ yang identik.

### 2. Enkripsi & Dekripsi ElGamal

ElGamal memperluas konsep Diffie-Hellman menjadi sistem kriptografi asimetris untuk mengenkripsi dan mendekripsi pesan. Berbeda dengan RSA, ElGamal bersifat **probabilistik**—pesan yang sama menghasilkan *ciphertext* yang berbeda setiap kali dienkripsi karena penggunaan kunci acak sementara (*ephemeral key*) $k$.

1. **Pembangkitan Kunci (Penerima):** Memilih kunci privat $x$, lalu menghitung kunci publik $y = g^x \bmod p$. Kunci publik lengkap adalah $(p, g, y)$.
2. **Enkripsi (Pengirim):** Untuk setiap blok pesan $m$, dipilih bilangan acak sementara $k$, lalu dihitung pasangan *ciphertext* $(c_1, c_2)$:
   $$c_1 = g^k \bmod p, \qquad c_2 = (m \cdot y^k) \bmod p$$
3. **Dekripsi (Penerima):** Menggunakan kunci privat $x$ untuk menghitung faktor penyamar $s = c_1^x \bmod p$, lalu mengalikan $c_2$ dengan invers modular $s^{-1}$:
   $$m = (c_2 \cdot s^{-1}) \bmod p$$

---

## Ringkasan Tiap Fungsi

| Kelompok | Nama Fungsi | Tugas Utama |
| :--- | :--- | :--- |
| **Utilitas Dasar** | `angka_acak()` | Menghasilkan bilangan bulat acak semu berbasis algoritma LCG. |
| **Matematika Modular** | `pangkat_modular()` | Menghitung $(basis^{eksponen}) \bmod modulus$ dengan metode pemangkatan biner. |
| | `adalah_prima()` / `prima()` | Mengecek apakah suatu bilangan $n$ adalah bilangan prima. |
| | `cari_prima()` | Mencari satu bilangan prima secara acak pada rentang tertentu. |
| | `faktor_prima()` | Mengembalikan daftar faktor prima unik dari suatu bilangan $n$. |
| | `cari_akar_primitif()` | Menemukan generator $g$ terkecil untuk bilangan prima $p$. |
| | `invers_modular()` | Menghitung $a^{-1} \bmod p$ menggunakan Algoritma Euclidean Diperluas. |
| **Pengodean Pesan** | `teks_ke_blok()` | Mengonversi huruf `A–Z` menjadi blok bilangan bulat 4 digit (+ *padding* `X`). |
| | `blok_ke_teks()` | Mengembalikan blok bilangan bulat 4 digit menjadi teks huruf asli. |
| **Protokol Utama** | `demonstrasi_dasar()` | Memperlihatkan siklus akar primitif $g$ dan pencarian logaritma diskrit *brute-force*. |
| | `diffie_hellman()` | Mensimulasikan pertukaran kunci publik dan pencocokan kunci sesi $K$. |
| | `elgamal()` | Menjalankan pembangkitan kunci, enkripsi per blok, dan dekripsi pesan. |
| | `main()` | Mengatur parameter awal ($p$ dan $g$) serta menjalankan seluruh simulasi. |

---

## Bedah Kode Lengkap (Mayoritas Fungsi)

### 1. Pembangkit Bilangan Acak (`angka_acak`)

```python
SEED_AWAL = 739391
_seed_saat_ini = SEED_AWAL

def angka_acak(minimum: int, maksimum: int) -> int:
    global _seed_saat_ini
    _seed_saat_ini = (1103515245 * _seed_saat_ini + 12345) % 2147483648
    return minimum + _seed_saat_ini % (maksimum - minimum + 1)
```

**Penjelasan Mekanisme:**
* Mengimplementasikan rumus *Linear Congruential Generator* (LCG): $X_{n+1} = (aX_n + c) \bmod m$ dengan konstanta standar POSIX ($a = 1103515245$, $c = 12345$, $m = 2^{31}$).
* Nilai `_seed_saat_ini` terus diperbarui setiap kali fungsi dipanggil agar angka berikutnya berubah, lalu dipetakan ke rentang `[minimum, maksimum]` menggunakan operasi modulo.

---

### 2. Eksponensiasi Modular (`pangkat_modular`)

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
```

**Penjelasan Mekanisme:**
* Menggunakan metode **Exponentiation by Squaring** (pemangkatan biner).
* Alih-alih mengalikan `basis` sebanyak `eksponen` kali (yang lambat untuk pangkat besar), pangkat dibagi dua berulang kali (`eksponen //= 2`). Jika bit terakhir pangkat bernilai ganjil (`eksponen % 2 == 1`), nilai `basis` saat ini dikalikan ke `hasil` lalu langsung dimodulo agar angka tidak membengkak. Kompleksitas waktunya adalah $O(\log n)$.

---

### 3. Deteksi & Pencarian Prima (`adalah_prima` & `cari_prima`)

```python
def adalah_prima(n: int) -> bool:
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
    mulai = angka_acak(minimum, maksimum)
    panjang = maksimum - minimum + 1

    for i in range(panjang):
        kandidat = minimum + (mulai - minimum + i) % panjang
        if adalah_prima(kandidat):
            return kandidat
    return None
```

**Penjelasan Mekanisme:**
* **`adalah_prima(n)`** menyaring bilangan $< 2$ dan bilangan genap selain $2$, lalu menguji pembagi ganjil hanya sampai $\sqrt{n}$ (`pembagi * pembagi <= n`) karena jika $n$ memiliki faktor lebih besar dari $\sqrt{n}$, pasangannya pasti lebih kecil dari $\sqrt{n}$.
* **`cari_prima()`** memilih titik awal acak `mulai`, lalu menyapu seluruh rentang secara melingkar (`% panjang`) hingga menemukan bilangan prima pertama. Ini menjamin pencarian tidak terjebak pada angka yang sama dan pasti menemukan prima jika tersedia di rentang tersebut.

---

### 4. Faktorisasi & Akar Primitif (`faktor_prima` & `cari_akar_primitif`)

```python
def faktor_prima(n: int) -> list[int]:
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
    faktor = faktor_prima(p - 1)
    for g in range(2, p):
        if all(pangkat_modular(g, (p - 1) // q, p) != 1 for q in faktor):
            return g
    return None
```

**Penjelasan Mekanisme:**
* **`faktor_prima(n)`** mencari seluruh pembagi prima unik dari $n$ dengan membagi habis setiap faktor yang ditemukan (`while n % d == 0: n //= d`).
* **`cari_akar_primitif(p)`** menguji kandidat $g = 2, 3, \dots, p-1$. Berdasarkan teorema grup siklik, $g$ adalah akar primitif modulo $p$ jika dan hanya jika $g^{(p-1)/q} \not\equiv 1 \pmod p$ untuk semua faktor prima $q$ dari $p - 1$. Jika syarat terpenuhi, $g$ dijamin mampu membangkitkan semua angka dari $1$ sampai $p-1$.

---

### 5. Invers Modular (`invers_modular`)

```python
def invers_modular(a: int, p: int) -> int | None:
    t, t_baru = 0, 1
    r, r_baru = p, a % p

    while r_baru != 0:
        q = r // r_baru
        t, t_baru = t_baru, t - q * t_baru
        r, r_baru = r_baru, r - q * r_baru

    if r != 1:
        return None
    return t % p
```

**Penjelasan Mekanisme:**
* Menggunakan **Algoritma Euclidean Diperluas** (*Extended Euclidean Algorithm*) untuk menyelesaikan persamaan $a \cdot t \equiv 1 \pmod p$.
* Selain mencari FPB (`r`), fungsi ini melacak koefisien Bézout (`t`). Jika FPB sama dengan `1` (`r == 1`), maka `t % p` adalah invers perkalian modular dari `a`, yang sangat krusial untuk membalikkan perkalian pada tahap dekripsi ElGamal.

---

### 6. Konversi Teks & Blok (`teks_ke_blok` & `blok_ke_teks`)

```python
def teks_ke_blok(teks: str) -> tuple[list[int], str]:
    teks_bersih = "".join(c for c in teks.upper() if "A" <= c <= "Z")
    panjang_asli = len(teks_bersih)
    angka = "".join(f"{ord(c) - ord('A'):02d}" for c in teks_bersih)

    if panjang_asli % 2 == 1:
        angka += "23"  # Tambahkan padding huruf 'X'

    blok = [int(angka[i:i + 4]) for i in range(0, len(angka), 4)]
    return blok, teks_bersih

def blok_ke_teks(blok: list[int], panjang_asli: int) -> str:
    angka = "".join(f"{nilai:04d}" for nilai in blok)
    karakter = []
    for i in range(0, len(angka), 2):
        nilai = int(angka[i:i + 2])
        karakter.append(chr(ord("A") + nilai) if 0 <= nilai <= 25 else "?")
    return "".join(karakter)[:panjang_asli]
```

**Penjelasan Mekanisme:**
* **`teks_ke_blok()`** membuang karakter non-alfabet, mengubah setiap huruf menjadi 2 digit angka (`A=00` s.d. `Z=25`), lalu menggabungkan setiap 2 huruf menjadi 1 bilangan bulat 4 digit (contoh: `"HALO"` $\rightarrow$ `[700, 1114]`). Jika jumlah huruf ganjil, ditambahkan `"23"` (`X`) agar panjang digit genap.
* **`blok_ke_teks()`** memformat kembali setiap blok integer menjadi string 4 digit (`:04d` agar angka nol di depan seperti `0700` tidak hilang), memecahnya per 2 digit kembali ke huruf ASCII, lalu memotong hasilnya sesuai `panjang_asli` untuk membuang *padding* `X`.

---

### 7. Simulasi Diffie-Hellman (`diffie_hellman`)

```python
a = angka_acak(2, p - 2)
b = angka_acak(2, p - 2)

A = pangkat_modular(g, a, p)
B = pangkat_modular(g, b, p)

K_alice = pangkat_modular(B, a, p)
K_bob = pangkat_modular(A, b, p)
```

**Penjelasan Mekanisme:**
* Memilih kunci privat acak `a` (Alice) dan `b` (Bob) pada rentang $[2, p-2]$.
* Masing-masing menghitung kunci publik `A` dan `B` menggunakan `pangkat_modular`.
* Setelah pertukaran, Alice menghitung $B^a \bmod p$ dan Bob menghitung $A^b \bmod p$. Fungsi kemudian memverifikasi bahwa `K_alice == K_bob`.

---

### 8. Enkripsi & Dekripsi ElGamal (`elgamal`)

```python
# Pembangkitan kunci penerima (Alice)
x = angka_acak(2, p - 2)
y = pangkat_modular(g, x, p)

# Enkripsi per blok oleh pengirim (Bob)
for m in blok:
    k = angka_acak(2, p - 2)
    c1 = pangkat_modular(g, k, p)
    faktor_pengali = pangkat_modular(y, k, p)
    c2 = (m * faktor_pengali) % p
    cipher.append((c1, c2))

# Dekripsi per blok oleh penerima (Alice)
for c1, c2 in cipher:
    s = pangkat_modular(c1, x, p)
    s_invers = invers_modular(s, p)
    m = (c2 * s_invers) % p
    hasil_blok.append(m)
```

**Penjelasan Mekanisme:**
* **Pembangkitan Kunci:** Alice memilih kunci privat `x` dan memublikasikan `y = g^x mod p`.
* **Enkripsi:** Untuk setiap blok pesan `m`, Bob membangkitkan bilangan acak baru `k`. Nilai `c1` menyimpan jejak eksponen acak ($g^k \bmod p$), sedangkan `c2` menyamarkan pesan `m` dengan mengalikannya terhadap $y^k \bmod p$. Penggunaan `k` yang selalu baru mencegah penyerang menebak pola blok huruf yang berulang.
* **Dekripsi:** Alice merekonstruksi faktor penyamar melalui $s = c_1^x \bmod p$ (karena $c_1^x = (g^k)^x = (g^x)^k = y^k \pmod p$), mencari inversnya lewat `invers_modular(s, p)`, lalu mengalikannya dengan `c2` untuk mendapatkan kembali blok pesan asli `m`.

---

## Keputusan Desain & Alasan Teknis

1. **Mengapa Menggunakan Seed Statis (`739391`)?**
   * **Reproduksibilitas (*Determinism*):** Penggunaan *seed* tetap memastikan bilangan prima $p$, akar primitif $g$, dan kunci acak yang terbentuk selalu konsisten di setiap eksekusi. Hal ini memudahkan verifikasi hitungan manual (*tracing*) saat presentasi atau evaluasi akademik.
2. **Mengapa Bilangan Prima $p \in [3000, 5000]$?**
   * **Syarat Batas Plainteks ($m < p$):** Nilai blok 4 digit terbesar yang mungkin terbentuk adalah **`2525`** (pasangan huruf `ZZ`). Modulus prima $p$ harus lebih besar dari `2525` agar nilai blok tidak hilang atau terpotong oleh operasi modulo ($m \bmod p$).
   * **Kecepatan Komputasi:** Rentang `3000–5000` cukup besar untuk menampung seluruh kombinasi blok 2 huruf, sekaligus cukup kecil agar proses pencarian prima dan akar primitif $g$ berlangsung instan.
3. **Mengapa Menggabungkan 2 Huruf per Blok?**
   * Mengenkripsi 2 huruf sekaligus memangkas jumlah operasi perpangkatan modular hingga setengahnya dibandingkan enkripsi per satu karakter, sekaligus memperlihatkan konsep *block encoding*.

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

* **Ukuran Prima Kecil:** Bilangan prima $p < 5000$ dapat dipecahkan dengan serangan *brute-force* dalam hitungan milidetik. Sistem nyata mensyaratkan bilangan prima minimal **2048-bit** atau *Elliptic Curve Cryptography* (ECC).
* **PRNG Deterministik:** LCG dengan *seed* statis mudah ditebak; sistem nyata wajib menggunakan CSPRNG (*Cryptographically Secure PRNG*) seperti modul `secrets` di Python.
* **Mode Operasi Sederhana:** Setiap blok pesan dienkripsi secara independen tanpa skema *padding* kriptografis modern seperti OAEP.
