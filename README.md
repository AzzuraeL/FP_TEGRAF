
| No | Nama                      | NRP         |
|----|---------------------------|-------------|
| 1  | Farrel Aqilla Novianto    | 5025241015  |
| 2  | Very Ardiansyah           | 5025241026  |
| 3  | Uwais Achmad              | 5025241103  |

# Knight's Tour Problem - Warnsdorff's Algorithm

Program Python untuk menyelesaikan masalah Knight's Tour menggunakan algoritma heuristik Warnsdorff dengan visualisasi grafis.

## Persyaratan Sistem

### Dependencies
```
python >= 3.6
matplotlib >= 3.0. 0
```

### Instalasi Dependencies
```bash
pip install matplotlib
```

## Cara Penggunaan

### Menjalankan Program
```bash
python knight.py
```

### Output Program

1. **Output Konsol**: 
   - Menampilkan grid 8x8 dengan nomor urutan langkah
   - Informasi tour yang ditemukan (closed/open)

2. **Output File**:
   - `knights_tour_closed.png` - Visualisasi closed tour
   - `knights_tour_open.png` - Visualisasi open tour

## Contoh Output Konsol

```
==================================================
Knight's Tour - Closed Tour
==================================================
Closed Tour Found:
0   59  38  33  30  17  8   63
37  34  31  60  9   62  29  16
58  1   36  39  32  27  18  7
35  48  41  26  61  10  15  28
42  57  2   49  40  23  6   19
47  50  45  54  25  20  11  14
56  43  52  3   50  13  24  5
51  46  55  44  53  4   21  12
```

## Visualisasi

Program menghasilkan visualisasi dengan elemen berikut:

- **Papan Catur**: Kotak putih dan abu-abu bergantian
- **Nomor Langkah**: Ditampilkan di setiap kotak (1-64)
- **Jalur Pergerakan**: Garis biru dengan panah menunjukkan urutan langkah
- **Posisi Awal**: Lingkaran hijau
- **Posisi Akhir**: Lingkaran merah
- **Garis Penutup** (untuk closed tour): Garis merah putus-putus dari akhir ke awal

CONTOH :

<img width="2897" height="2973" alt="image" src="https://github.com/user-attachments/assets/0c98832e-1b75-4cba-a72f-9e847827e94c" />

## Algoritma Warnsdorff

Algoritma heuristik Warnsdorff bekerja dengan prinsip:

1. Mulai dari posisi awal (default: x=3, y=2)
2.  Dari posisi saat ini, pilih langkah berikutnya ke kotak yang memiliki **degree paling rendah**
3. Degree adalah jumlah kotak kosong yang dapat dijangkau dari suatu posisi
4. Jika ada beberapa kotak dengan degree sama, pilih secara acak
5.  Ulangi sampai semua kotak dikunjungi

**Keuntungan**: Algoritma ini sangat efisien dan biasanya menemukan solusi dengan cepat tanpa backtracking.

## Struktur Kode

### Class dan Fungsi Utama

#### `Cell`
```python
class Cell:
    def __init__(self, x, y):
        self. x = x
        self.y = y
```
Menyimpan koordinat posisi kuda. 

#### `limits(x, y)`
Memeriksa apakah koordinat masih dalam batas papan 8x8. 

#### `isempty(a, x, y)`
Memeriksa apakah kotak pada koordinat (x, y) masih kosong dan valid. 

#### `getDegree(a, x, y)`
Menghitung jumlah kotak kosong yang dapat dijangkau dari posisi (x, y).

#### `nextMove(a, cell)`
Memilih langkah berikutnya menggunakan heuristik Warnsdorff.

#### `printA(a)`
Menampilkan papan catur ke konsol. 

#### `neighbour(x, y, xx, yy)`
Memeriksa apakah dua posisi adalah tetangga (satu langkah kuda).

#### `visualizeTour(a, sx, sy, ex, ey, is_closed)`
Membuat visualisasi grafis dari tour yang ditemukan. 

#### `findClosedTour()`
Mencari closed tour (kuda bisa kembali ke posisi awal).

#### `findOpenTour()`
Mencari open tour (kuda tidak perlu kembali ke posisi awal).

## Pola Pergerakan Kuda

Kuda bergerak dalam bentuk "L": 2 kotak dalam satu arah dan 1 kotak tegak lurus.

```python
cx = [1, 1, 2, 2, -1, -1, -2, -2]
cy = [2, -2, 1, -1, 2, -2, 1, -1]
```

Total: 8 kemungkinan pergerakan dari setiap posisi.

## Konfigurasi

### Mengubah Ukuran Papan
```python
N = 8  # Ubah nilai ini untuk papan dengan ukuran berbeda
```

### Mengubah Posisi Awal
```python
sx = 3  # koordinat x awal (0-7)
sy = 2  # koordinat y awal (0-7)
```

## Input dan Output

### Input
Program tidak memerlukan input dari user.  Semua parameter dikonfigurasi dalam kode:
- Ukuran papan: 8x8 (variabel `N`)
- Posisi awal: (3, 2) (variabel `sx`, `sy`)
- Pola pergerakan kuda sudah ditentukan

### Output

#### 1. Output Konsol
```
==================================================
Knight's Tour - Closed Tour
==================================================
Closed Tour Found:
[Grid 8x8 dengan nomor langkah]

Visualizing Closed Tour... 

==================================================
Knight's Tour - Open Tour
==================================================
Open Tour Found:
[Grid 8x8 dengan nomor langkah]

Visualizing Open Tour... 

Done! Check the generated PNG files.
```

#### 2.  Output File
- `knights_tour_closed.png` - Gambar visualisasi closed tour (resolusi 300 DPI)
- `knights_tour_open. png` - Gambar visualisasi open tour (resolusi 300 DPI)

## Contoh Penggunaan Kode

### Memodifikasi untuk Posisi Awal Berbeda
```python
def findClosedTour():
    a = [-1] * N * N
    
    # Ubah posisi awal di sini
    sx = 0  # Mulai dari sudut kiri atas
    sy = 0
    
    cell = Cell(sx, sy)
```

# Longest Increasing Subsequence (LIS)

Bagian ini menjelaskan algoritma **Longest Increasing Subsequence (LIS)** yang digunakan untuk:

* Menghitung **panjang LIS**
* Menghasilkan **subsequence LIS yang sebenarnya**

Terdapat dua pendekatan umum yang digunakan:

---

## 1. LIS Length

Pendekatan ini menggunakan struktur list bernama **piles** (tumpukan), mirip dengan teknik “Patience Sorting”.

### Cara Kerja Singkat

1. Siapkan list kosong `piles`.
2. Untuk setiap elemen `x` dalam array:

   * Cari posisi `pos` dengan **binary search** (bisect_left) sehingga `piles[pos]` adalah elemen pertama ≥ `x`.
   * Jika `pos` = panjang `piles`, tambahkan elemen baru.
   * Jika tidak, **replace** elemen `piles[pos]` dengan `x`.
3. **Jumlah tumpukan** pada akhir proses = panjang LIS.

### HOW

* Setiap pile mewakili **akhir subsequence** dengan panjang tertentu.
* Replace menjaga nilai paling kecil di setiap level pile.
* Dengan memiliki “akhir subsequence” sekecil mungkin, kita membuka kesempatan subsequence panjang berikutnya.

### Output

* **Hanya panjang LIS**, bukan sequencenya.

---

## 2. Rekonstruksi Full LIS Subsequence

Pendekatan kedua menghitung **subsequence LIS sebenarnya**, bukan hanya panjangnya.

### Konsep Utama

Gunakan array:

* `dp[i]` → panjang LIS yang berakhir di indeks `i`
* `parent[i]` → indeks sebelumnya yang membentuk LIS (untuk rekonstruksi)

### HOW

1. Inisialisasi:

   ```
   dp[i] = 1
   parent[i] = -1
   ```
2. Untuk setiap pasangan `(j < i)`:

   * Jika `arr[j] < arr[i]`
   * dan `dp[j] + 1 > dp[i]`
     → perbarui:

     ```
     dp[i] = dp[j] + 1
     parent[i] = j
     ```
3. Setelah DP selesai:

   * Cari indeks `idx` dengan `dp[idx] = max(dp)`
4. Rekonstruksi LIS mundur dari `idx` menggunakan `parent[]`
5. Reverse hasilnya → didapat LIS lengkap.


---

## 3. Contoh Input dan Output

### Input

Ubah bagian ini

```
[4, 1, 13, 7, 0, 2, 8, 11, 3]
```

### Output

* **LIS Length** → `4`
* **LIS Subsequence** → `[4,7,8,11]`
  *(atau subsequence valid lainnya tergantung arah DP)*


### Cara Menjalankan
```bash
python lism.py
```
