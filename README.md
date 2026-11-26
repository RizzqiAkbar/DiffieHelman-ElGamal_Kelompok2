# Implementasi Kriptografi Kunci Publik: Diffie-Hellman & ElGamal

Repositori ini berisi implementasi algoritma pertukaran kunci **Diffie-Hellman** dan kriptosistem **ElGamal** yang dibangun dari nol (*from scratch*) menggunakan Python murni tanpa pustaka kriptografi eksternal. Proyek ini dirancang sebagai simulasi edukatif untuk mendemonstrasikan cara kerja aritmetika modular, akar primitif, dan masalah logaritma diskrit (*Discrete Logarithm Problem*).

---

## Daftar Isi
- [Konsep Dasar Kriptografi](#konsep-dasar-kriptografi)
  - [1. Pertukaran Kunci Diffie-Hellman](#1-pertukaran-kunci-diffie-hellman)
  - [2. Enkripsi & Dekripsi ElGamal](#2-enkripsi--dekripsi-elgamal)
- [Arsitektur & Alur Implementasi Proyek](#arsitektur--alur-implementasi-proyek)
- [Keputusan Desain & Alasan Teknis](#keputusan-desain--alasan-teknis)
  - [Mengapa Menggunakan Seed Statis (`739391`)?](#mengapa-menggunakan-seed-statis-739391)
  - [Mengapa Bilangan Prima $p \in [3000, 5000]$?](#mengapa-bilangan-prima-p-in-3000-5000)
  - [Mengapa Menggunakan Skema Blok 4 Digit & Padding `X`?](#mengapa-menggunakan-skema-blok-4-digit--padding-x)
  - [Mengapa Menggunakan *Exponentiation by Squaring* & Euclidean Diperluas?](#mengapa-menggunakan-exponentiation-by-squaring--euclidean-diperluas)
- [Cara Menjalankan Program](#cara-menjalankan-program)
- [Batasan Keamanan](#batasan-keamanan)

---

## Konsep Dasar Kriptografi

Kedua algoritma dalam proyek ini bertumpu pada **Masalah Logaritma Diskrit (DLP)**: menghitung $y = g^x \bmod p$ sangat mudah dilakukan secara komputasi, tetapi mencari nilai pangkat $x$ jika hanya diketahui $y$, $g$, dan $p$ membutuhkan upaya komputasi yang jauh lebih berat.

### 1. Pertukaran Kunci Diffie-Hellman
Diffie-Hellman memungkinkan dua pihak (**Alice** dan **Bob**) menyepakati sebuah kunci rahasia bersama melalui saluran komunikasi publik yang tidak aman tanpa pernah mengirimkan kunci privat mereka.

1. **Parameter Publik:** Alice dan Bob menyepakati bilangan prima besar $p$ dan akar primitif $g$ (di mana $1 < g < p$).
2. **Pemilihan Kunci Privat:**
   - Alice memilih bilangan acak rahasia $a$.
   - Bob memilih bilangan acak rahasia $b$.
3. **Perhitungan & Pertukaran Kunci Publik:**
   - Alice menghitung $A = g^a \bmod p$ dan mengirimkannya ke Bob.
   - Bob menghitung $B = g^b \bmod p$ dan mengirimkannya ke Alice.
4. **Pembentukan Kunci Sesi Bersama ($K$):**
   - Alice menghitung $K = B^a \bmod p = (g^b)^a \bmod p$.
   - Bob menghitung $K' = A^b \bmod p = (g^a)^b \bmod p$.
   - Karena sifat komutatif eksponen modular, keduanya memperoleh nilai $K = K'$ yang identik.

---

### 2. Enkripsi & Dekripsi ElGamal
ElGamal memperluas konsep Diffie-Hellman menjadi sistem kriptografi asimetris untuk mengenkripsi dan mendekripsi pesan. Berbeda dengan RSA, ElGamal bersifat **probabilistik**—pesan yang sama akan menghasilkan *ciphertext* yang berbeda setiap kali dienkripsi karena penggunaan kunci acak sementara (*ephemeral key*) $k$.

1. **Pembangkitan Kunci (oleh Penerima / Alice):**
   - Memilih kunci privat acak $x$ dengan $1 < x < p - 1$.
   - Menghitung komponen kunci publik $y = g^x \bmod p$.
   - Kunci publik yang dipublikasikan adalah pasangan $(p, g, y)$, sedangkan $x$ disimpan sebagai kunci privat.
2. **Enkripsi (oleh Pengirim / Bob):**
   - Mengonversi blok pesan plainteks menjadi bilangan bulat $m$ (dengan syarat $0 \le m < p$).
   - Memilih bilangan acak sementara $k$ yang unik untuk setiap blok pesan.
   - Menghitung pasangan *ciphertext* $(c_1, c_2)$:
     $$c_1 = g^k \bmod p$$
     $$c_2 = (m \cdot y^k) \bmod p$$
3. **Dekripsi (oleh Penerima / Alice):**
   - Menghitung kunci bersama sementara $s = c_1^x \bmod p$ menggunakan kunci privat $x$.
   - Mencari invers modular $s^{-1} \bmod p$.
   - Memulihkan pesan asli $m$:
     $$m = (c_2 \cdot s^{-1}) \bmod p$$

---

## Arsitektur & Alur Implementasi Proyek

Program dipecah menjadi enam modul fungsional yang dieksekusi secara berurutan:

| Bagian | Nama Fungsi Utama | Tanggung Jawab |
| :--- | :--- | :--- |
| **0. PRNG** | `angka_acak()` | Membangkitkan bilangan acak semu menggunakan *Linear Congruential Generator* (LCG). |
| **1. Matematika Modular** | `pangkat_modular()`, `adalah_prima()`, `cari_prima()`, `cari_akar_primitif()`, `invers_modular()` | Menyediakan fondasi teori bilangan tanpa bergantung pada pustaka pihak ketiga. |
| **2. Demonstrasi Dasar** | `demonstrasi_dasar()` | Memvisualisasikan siklus pembangkitan elemen oleh akar primitif $g$ dan pencarian logaritma diskrit secara *brute-force*. |
| **3. Diffie-Hellman** | `diffie_hellman()` | Mensimulasikan pertukaran kunci publik dan memverifikasi kesamaan kunci sesi $K$ antara Alice dan Bob. |
| **4. Pengodean Teks** | `teks_ke_blok()`, `blok_ke_teks()` | Mengonversi string alfabet (`A-Z`) menjadi blok numerik 4 digit dan mengembalikannya setelah dekripsi. |
| **5. ElGamal** | `elgamal()` | Menjalankan pembangkitan kunci, enkripsi per blok pesan, serta dekripsi menggunakan invers modular. |

---

## Keputusan Desain & Alasan Teknis

### Mengapa Menggunakan Seed Statis (`739391`)?
Program menggunakan algoritma *Linear Congruential Generator* (LCG) dengan nilai awal `SEED_AWAL = 739391` dan parameter standar POSIX/glibc ($a = 1103515245, c = 12345, m = 2^{31}$).
- **Reproduksibilitas (*Determinism*):** Penggunaan *seed* tetap memastikan bahwa bilangan prima $p$, akar primitif $g$, dan kunci-kunci acak yang dihasilkan selalu konsisten setiap kali program dijalankan. Hal ini sangat memudahkan proses penelusuran hitungan manual (*tracing*), pengujian, dan demonstrasi akademik.
- **Kemandirian Kode:** Mengimplementasikan PRNG sendiri memperlihatkan mekanisme aritmetika modulo di balik pembangkitan bilangan acak tanpa mengimpor modul `random` bawaan Python.

### Mengapa Bilangan Prima $p \in [3000, 5000]$?
- **Syarat Batas Plainteks ($m < p$):** Dalam skema pengodean proyek ini, setiap huruf dikodekan menjadi 2 digit (`A=00` hingga `Z=25`), dan dua huruf digabungkan menjadi satu blok 4 digit. Nilai blok maksimum yang mungkin muncul adalah **`2525`** (untuk pasangan huruf `ZZ`). Oleh karena itu, modulus prima $p$ **wajib lebih besar dari `2525`** agar informasi pesan tidak hilang akibat operasi modulo ($m \bmod p$).
- **Efisiensi Komputasi Pencarian Akar Primitif:** Rentang `3000` hingga `5000` cukup besar untuk menampung seluruh kombinasi blok 4 digit, tetapi tetap cukup kecil sehingga proses pencarian bilangan prima dan faktorisasi $p - 1$ untuk menemukan akar primitif $g$ berjalan instan di terminal.

### Mengapa Menggunakan Skema Blok 4 Digit & Padding `X`?
- **Efisiensi Blok:** Menggabungkan 2 huruf menjadi 1 bilangan bulat 4 digit mengurangi jumlah operasi enkripsi hingga setengahnya dibandingkan mengenkripsi huruf satu per satu.
- **Penanganan Panjang Ganjil:** Karena setiap blok membutuhkan tepat 2 huruf (4 digit), pesan dengan jumlah karakter ganjil diberi tambahan karakter *padding* `X` (`23`) di akhir sebelum dienkripsi. Panjang asli pesan dicatat agar karakter *padding* tersebut otomatis dipangkas kembali saat proses dekripsi selesai.

### Mengapa Menggunakan *Exponentiation by Squaring* & Euclidean Diperluas?
- **`pangkat_modular()` (*Exponentiation by Squaring*):** Menghitung $g^x \bmod p$ secara naif akan memakan waktu dan memori besar saat pangkat membesar. Metode pemangkatan biner menekan kompleksitas waktu menjadi $O(\log x)$.
- **`invers_modular()` (*Extended Euclidean Algorithm*):** Operasi pembagian biasa tidak berlaku dalam aritmetika modular. Algoritma Euclidean Diperluas digunakan untuk menemukan invers perkalian $s^{-1} \bmod p$ dalam waktu $O(\log p)$ secara deterministik.

---

## Cara Menjalankan Program

1. Pastikan **Python 3.10+** sudah terpasang di sistem Anda.
2. Kloning repositori ini dan masuk ke direktori proyek:
   ```bash
   git clone <url-repositori-anda>
   cd <nama-folder-repositori>