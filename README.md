# Dokumentasi Teknis, Roadmap & Workflow — Sliding Puzzle AI Solver ($3 \times 3$, $4 \times 4$, $5 \times 5$)

Dokumen ini berisi spesifikasi teknis pengembangan **Backend (Python)**, **Frontend (Single-View Dashboard)**, **Roadmap Proyek**, serta **Aturan & Workflow GitHub Kelompok** agar proses kolaborasi dan integrasi sistem berjalan lancar.

---

## 1. Roadmap Pengembangan Proyek

Status progres pengerjaan sistem saat ini:

- [x] **Tahap 1 — Penyusunan Proposal & Pemodelan AI:** Perumusan masalah, aturan permainan *Sliding Puzzle*, dan metrik evaluasi.
- [x] **Tahap 2 — Perancangan & Implementasi Frontend (UI):** Antarmuka *Single-View Dashboard* (`index.html`, `style.css`, `app.js`) dengan pilihan ukuran grid dinamis (**3x3**, **4x4**, **5x5**), mode geser manual, generator papan acak *solvable*, kontrol *playback* animasi, dan tabel komparasi.
- [x] **Tahap 3 — REST API & Integrasi Dasar:** Pembuatan endpoint `/solve` di `backend/app.py` (Flask + CORS) dan koneksi `SolverBridge` di `frontend/app.js` menggunakan `fetch()`.
- [x] **Tahap 4 — Algoritma BFS & GBFS ($3 \times 3$):** Implementasi *environment* dasar, validator *solvability*, *Manhattan Distance*, Breadth-First Search (`solve_bfs`), dan Greedy Best-First Search (`solve_gbfs`) pada `backend/solver.py`.
- [ ] **Tahap 5 — Implementasi Algoritma $A^*$ Search:** Penyelesaian fungsi `solve_astar` pada `backend/solver.py` menggunakan fungsi evaluasi $f(n) = g(n) + h(n)$.
- [ ] **Tahap 6 — Generalisasi Environment $N \times N$ & Pengaman Kompleksitas:** Penyesuaian *environment* `solver.py` agar dinamis untuk grid $4 \times 4$ dan $5 \times 5$, termasuk aturan paritas *solvability* genap/ganjil serta pembatasan *timeout* dan *max expanded nodes*.
- [ ] **Tahap 7 — Eksperimen Komparasi & Laporan Akhir:** Pengujian ketiga algoritma pada berbagai ukuran grid dan *initial state* yang identik untuk menyusun analisis dalam laporan akhir.

---

## 2. GitHub Rules & Workflow Kelompok

Agar kode antar anggota tim tidak saling menimpa (*conflict*) dan cabang utama selalu stabil untuk demo, seluruh anggota wajib mengikuti aturan berikut:

### A. Struktur Branch
* `main` $\rightarrow$ **Branch Produksi / Stabil.** Hanya berisi kode yang sudah teruji dan siap presentasi. **Dilarang `git push` langsung ke `main`.**
* `dev` $\rightarrow$ **Branch Integrasi.** Tempat menggabungkan hasil kerja fitur Frontend dan Backend sebelum masuk ke `main`.
* `feat/<nama-fitur>` $\rightarrow$ **Branch Pengerjaan Fitur Baru** (contoh: `feat/astar-solver`, `feat/dynamic-grid-backend`).
* `fix/<nama-bug>` $\rightarrow$ **Branch Perbaikan Bug** (contoh: `fix/cors-error`, `fix/solvable-parity`).

### B. Alur Kerja (*Workflow*) Harian
1. **Selalu tarik update terbaru** sebelum mulai ngoding:
   ```bash
   git checkout dev
   git pull origin dev
   ```
2. **Buat branch baru** sesuai tugas masing-masing:
   ```bash
   git checkout -b feat/nama-tugas-kamu
   ```
3. **Kerjakan & Commit secara berkala** dengan pesan yang jelas.
4. **Push branch** ke GitHub:
   ```bash
   git push origin feat/nama-tugas-kamu
   ```
5. **Buat Pull Request (PR)** di GitHub menuju branch `dev`, lalu minta minimal **1 anggota lain** untuk *review* sebelum di-*merge*.

### C. Format Pesan Commit (*Conventional Commits*)
Gunakan awalan berikut agar riwayat perubahan mudah dibaca:
* `feat:` menambah fitur baru (contoh: `feat: implementasi algoritma A* dengan manhattan distance`)
* `fix:` memperbaiki bug (contoh: `fix: perbaiki rumus solvability untuk grid 4x4`)
* `docs:` mengubah dokumentasi/README (contoh: `docs: perbarui kontrak API dan spesifikasi NxN`)
* `style:` merapikan tampilan CSS atau format kode tanpa mengubah logika
* `refactor:` merestrukturisasi kode agar lebih efisien dan dinamis

### D. Aturan Kebersihan Repositori
* **Wajib menggunakan `.gitignore`:** Jangan meng-upload folder `venv/`, `.venv/`, `__pycache__/`, atau `.vscode/`.
* **Jaga Kontrak API:** Jangan mengubah nama *key* JSON (`steps`, `metrics`, `expandedNodes`, `executionTimeMs`, `pathCost`) tanpa koordinasi dengan penanggung jawab Frontend.

---

## 3. Tech Stack & Struktur Direktori

* **Frontend:** HTML5, CSS3, Vanilla JavaScript (Mendukung Grid $3 \times 3$, $4 \times 4$, $5 \times 5$)
* **Backend:** Python 3.9+ dengan **Flask** (`flask`, `flask-cors`)
* **Library Bawaan Python:** `collections` (`deque`), `heapq`, `itertools`, `math`, `time`

```text
SlidingTilePuzzle/
├── frontend/               # Antarmuka Single-View Dashboard (3x3, 4x4, 5x5)
│   ├── index.html          # Struktur dashboard, selector ukuran papan, & tabel komparasi
│   ├── style.css           # Styling responsif untuk grid 3x3, 4x4, dan 5x5
│   └── app.js              # State controller, generator papan solvable, playback, & fetch API
├── backend/                # Server & Logika Solver AI (Python)
│   ├── app.py              # Entry point server REST API (/solve) & konfigurasi CORS
│   ├── solver.py           # Environment puzzle, Manhattan Distance, BFS, GBFS, & A*
│   └── requirements.txt    # Daftar dependensi Python (flask, flask-cors)
├── .gitignore              # Daftar file/folder yang diabaikan Git (__pycache__, .venv, dll.)
└── README.md               # Dokumen spesifikasi teknis, roadmap, & workflow
```

---

## 4. Pemodelan Environment & Aturan Permainan ($N \times N$)

| Komponen | Spesifikasi Teknis |
| :--- | :--- |
| **Ukuran Grid ($N$)** | Mendukung $3 \times 3$ (**8-Puzzle**, 9 ubin), $4 \times 4$ (**15-Puzzle**, 16 ubin), dan $5 \times 5$ (**24-Puzzle**, 25 ubin). |
| **Representasi State** | List/Tuple 1D berisi $N^2$ integer (`1` sampai $N^2 - 1$ untuk ubin angka, `0` untuk ubin kosong). |
| **Goal State** | `[1, 2, ..., N²-1, 0]` (ubin kosong `0` berada di indeks terakhir / pojok kanan bawah). |
| **Aksi Legal (*Action*)** | Ubin kosong (`0`) bertukar posisi dengan tetangga terdekat (**Atas, Bawah, Kiri, Kanan**) dalam batas grid $N \times N$. |
| **Biaya Langkah (*Step Cost*)** | Setiap 1 kali pergeseran bernilai tetap sebesar `1`. |
| **Validasi Solvability** | • **Grid Ganjil ($3 \times 3$, $5 \times 5$):** *Solvable* jika dan hanya jika jumlah *inversion* **genap**.<br>• **Grid Genap ($4 \times 4$):** *Solvable* jika `(jumlah_inversion + baris_ubin_kosong_dari_bawah)` bernilai **ganjil** (baris dihitung mulai dari `1` di baris paling bawah). |
| **Pengaman Kompleksitas** | Untuk mencegah *server hang* atau kehabisan RAM pada grid $4 \times 4$ dan $5 \times 5$ (khususnya pada BFS), pencarian dibatasi maksimal **10 detik** (*timeout*) dan **250.000 *expanded nodes***. |

---

## 5. Spesifikasi Tiga Algoritma Solver

### A. Breadth-First Search (BFS)
* **Struktur Data:** `collections.deque` (FIFO Queue) dan `set` untuk menyimpan `visited` states.
* **Fungsi Evaluasi:**
  $$f(n) = g(n)$$
* **Karakteristik:** Menjamin solusi optimal (*path cost* terpendek), namun kebutuhan memori dan waktunya tumbuh eksponensial pada kedalaman tinggi ($4 \times 4$ dan $5 \times 5$).

### B. Greedy Best-First Search (GBFS)
* **Struktur Data:** `heapq` (Priority Queue) dengan format tuple `(h_score, tie_breaker_counter, state_tuple)` dan `set` untuk `visited` states.
* **Fungsi Evaluasi:**
  $$f(n) = h(n)$$
* **Heuristik $h(n)$:** **Manhattan Distance** — total jarak horizontal ($|x_1 - x_2|$) dan vertikal ($|y_1 - y_2|$) untuk setiap ubin bernomor `1` hingga $N^2 - 1$ terhadap posisinya di *Goal State* (ubin `0` diabaikan).
* **Karakteristik:** Sangat cepat dan hemat memori, namun tidak menjamin solusi terpendek (*sub-optimal*).

### C. $A^*$ (A-Star) Search
* **Struktur Data:** `heapq` (Priority Queue) dengan format tuple `(f_score, tie_breaker_counter, g_score, state_tuple)`.
* **Fungsi Evaluasi:**
  $$f(n) = g(n) + h(n)$$
  dengan $g(n)$ sebagai jumlah langkah aktual dari *initial state* dan $h(n)$ menggunakan **Manhattan Distance**.
* **Karakteristik:** Karena *Manhattan Distance* bersifat *admissible* dan konsisten, $A^*$ menjamin solusi optimal sekaligus mengekspansi simpul jauh lebih sedikit dibandingkan BFS.

---

## 6. Standar Pengukuran Metrik Evaluasi

Untuk menjamin validitas data pada eksperimen perbandingan kinerja algoritma:
1. **`expandedNodes` (Konsumsi Memori):** Jumlah total simpul (*node*) yang dikeluarkan (*pop*) dari antrean (*queue* / *priority queue*) untuk diekspansi ke *successor*-nya.
2. **`executionTimeMs` (Waktu Eksekusi):** Durasi murni eksekusi algoritma pencarian menggunakan `time.perf_counter()`, dikonversi ke satuan milidetik (`round((end - start) * 1000, 2)`).
3. **`pathCost` (Kualitas Solusi):** Jumlah total langkah pergeseran dari *initial state* hingga *goal state*, yaitu `len(steps) - 1`.

---

## 7. Kontrak REST API (Frontend $\leftrightarrow$ Backend)

Frontend mengirimkan permintaan ke endpoint berikut saat tombol **Selesaikan** ditekan:

* **URL:** `http://127.0.0.1:5000/solve`
* **Method:** `POST`
* **Headers:** `Content-Type: application/json` (Pastikan `CORS` aktif pada `app.py`).

### Request Body (Dari Frontend)
```json
{
  "algorithm": "ASTAR",
  "board": [1, 2, 3, 5, 0, 6, 4, 7, 8],
  "size": 3
}
```
*Nilai valid untuk `"algorithm"`: `"BFS"`, `"GBFS"`, atau `"ASTAR"`. Nilai valid untuk `"size"`: `3`, `4`, atau `5`.*

### Response Body Sukses — `200 OK` (Dari Backend)
```json
{
  "steps": [
    [1, 2, 3, 5, 0, 6, 4, 7, 8],
    [1, 2, 3, 0, 5, 6, 4, 7, 8],
    [1, 2, 3, 4, 5, 6, 0, 7, 8],
    [1, 2, 3, 4, 5, 6, 7, 0, 8],
    [1, 2, 3, 4, 5, 6, 7, 8, 0]
  ],
  "metrics": {
    "expandedNodes": 12,
    "executionTimeMs": 0.45,
    "pathCost": 4
  }
}
```
> **Catatan Penting:** Array `steps` **wajib** menyertakan konfigurasi awal pada indeks ke-`0` dan konfigurasi akhir (*Goal State*) pada indeks terakhir agar fitur *playback* animasi (*Play, Pause, Next, Prev*) pada frontend dapat berjalan sesuai urutan langkah.

### Response Body Error — `400 Bad Request` / `408 Request Timeout`
```json
{
  "error": "Konfigurasi papan tidak dapat diselesaikan (unsolvable)."
}
```

---

## 8. Cara Menjalankan Aplikasi Secara Lokal

1. **Jalankan Server Backend (Terminal 1):**
   ```bash
   cd backend
   pip install -r requirements.txt
   python app.py
   ```
   Server API akan aktif di `http://127.0.0.1:5000`.

2. **Buka Antarmuka Frontend:**
   Buka file `frontend/index.html` langsung di browser (Chrome/Edge) atau gunakan ekstensi **Live Server** di VS Code.