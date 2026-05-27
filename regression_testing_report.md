# 📊 Laporan Regression Testing - AutomationExercise.com

## 1. Penjelasan Regression Testing

### Definisi

**Regression Testing** adalah jenis pengujian perangkat lunak yang dilakukan untuk memastikan bahwa perubahan kode (baik berupa bug fix, penambahan fitur baru, atau refactoring) tidak merusak fungsi-fungsi yang sebelumnya sudah bekerja dengan baik.

> *"Regression testing checks existing functionality after code changes to ensure nothing breaks. It safeguards stability, reliability, and user trust in software."*  
> — **DataCamp Tutorial on Regression Testing**

> *"Regression Testing involves re-executing a previously created test suite to verify that recent code changes haven't caused new issues."*  
> — **GeeksForGeeks - Software Engineering Regression Testing**

---

### Kapan Regression Testing Dilakukan?

Menurut GeeksForGeeks, regression testing diperlukan dalam beberapa skenario berikut:

| Skenario | Penjelasan |
|----------|-----------|
| **Bug Fix** | Setelah bug diperbaiki, pastikan perbaikan tidak merusak fitur lain |
| **Penambahan Fitur Baru** | Fitur baru tidak boleh mengganggu fitur yang sudah ada |
| **Perubahan Konfigurasi** | Perubahan environment atau konfigurasi bisa mempengaruhi perilaku sistem |
| **Perubahan Performa** | Optimasi kode tidak boleh mempengaruhi fungsionalitas |
| **Integrasi Komponen** | Ketika modul baru diintegrasikan dengan sistem yang sudah ada |

---

### Tipe-Tipe Regression Testing

Berdasarkan DataCamp dan GeeksForGeeks:

```
┌─────────────────────────────────────────────────────────┐
│                 TIPE REGRESSION TESTING                  │
├──────────────────────┬──────────────────────────────────┤
│ Unit Regression      │ Menguji unit/modul yang berubah  │
│                      │ secara terisolasi                 │
├──────────────────────┼──────────────────────────────────┤
│ Partial Regression   │ Menguji modul yang berubah dan   │
│                      │ modul yang berinteraksi dengannya │
├──────────────────────┼──────────────────────────────────┤
│ Complete Regression  │ Menguji seluruh aplikasi secara  │
│                      │ menyeluruh                        │
├──────────────────────┼──────────────────────────────────┤
│ Selective Regression │ Hanya menguji subset test yang   │
│                      │ terdampak perubahan               │
├──────────────────────┼──────────────────────────────────┤
│ Progressive Reg.     │ Menguji fitur baru yang belum    │
│                      │ ada test case-nya                 │
└──────────────────────┴──────────────────────────────────┘
```

---

### ✅ Kelebihan Regression Testing

| # | Kelebihan | Penjelasan |
|---|-----------|-----------|
| 1 | **Memastikan Stabilitas** | Mencegah bug lama muncul kembali (*bug regression*) setelah perubahan |
| 2 | **Meningkatkan Kepercayaan Tim** | Developer lebih percaya diri melakukan perubahan kode |
| 3 | **Mendukung CI/CD** | Bisa diintegrasikan ke pipeline CI/CD untuk otomasi pengujian berkelanjutan |
| 4 | **Deteksi Dini Bug** | Bug terdeteksi lebih awal, sebelum sampai ke lingkungan produksi |
| 5 | **Dokumentasi Perilaku** | Test suite berfungsi sebagai dokumentasi hidup tentang perilaku sistem yang diharapkan |
| 6 | **Efisiensi Jangka Panjang** | Setelah dibuat, test dapat dijalankan berulang kali tanpa biaya tambahan |
| 7 | **Meningkatkan Kualitas Software** | Meningkatkan overall quality dan reliability produk |

### ❌ Kekurangan Regression Testing

| # | Kekurangan | Penjelasan |
|---|-----------|-----------|
| 1 | **Membutuhkan Waktu** | Menjalankan seluruh test suite bisa memakan waktu lama (terutama sistem besar) |
| 2 | **Biaya Tinggi** | Membuat dan memperbarui test case membutuhkan sumber daya signifikan |
| 3 | **Test Kadaluarsa** | Saat kode berubah drastis, banyak test yang perlu diperbarui |
| 4 | **Sulit Menentukan Ruang Lingkup** | Sulit memutuskan test mana yang harus dijalankan setelah perubahan tertentu |
| 5 | **False Positives/Negatives** | Test yang buruk bisa menghasilkan hasil yang menyesatkan |
| 6 | **Ketergantungan Lingkungan** | Test otomatis sensitif terhadap perubahan browser, OS, resolusi layar |
| 7 | **Tidak 100% Coverage** | Tidak mungkin menguji semua kemungkinan skenario |

---

## 2. Aplikasi yang Diuji

**🌐 URL:** [https://automationexercise.com](https://automationexercise.com)

AutomationExercise.com adalah platform e-commerce berbasis web yang dirancang khusus untuk tujuan automation testing. Platform ini memiliki fitur-fitur e-commerce lengkap seperti registrasi, login, pencarian produk, keranjang belanja, dan checkout.

**Alasan dipilih:**
- Dirancang khusus untuk automation testing (tidak akan di-block)
- Memiliki fitur e-commerce lengkap
- Cocok untuk Selenium WebDriver
- Gratis dan dapat diakses publik

---

## 3. Test Cases

### 🟢 Skenario Positif (20 Test Cases)

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 1 | Register | TC_REG_01_POS | Memastikan pengguna dapat mendaftarkan akun baru dengan data yang valid | Pengguna belum memiliki akun di sistem | 1. Buka halaman Login/Register<br>2. Masukkan nama lengkap valid<br>3. Masukkan email baru yang belum terdaftar<br>4. Klik tombol "Signup"<br>5. Isi form detail akun (password, tanggal lahir, alamat)<br>6. Klik "Create Account" | Akun berhasil dibuat dan muncul pesan "Account Created!" | Akun berhasil dibuat dan muncul pesan "Account Created!" | Passed |
| 2 | Login | TC_LGN_01_POS | Memastikan pengguna dapat login menggunakan email dan password yang valid | Pengguna sudah memiliki akun terdaftar | 1. Buka halaman Login<br>2. Masukkan email yang terdaftar<br>3. Masukkan password yang benar<br>4. Klik tombol "Login" | Pengguna berhasil login dan nama tampil di navbar | Pengguna berhasil login dan nama tampil di navbar | Passed |
| 3 | Logout | TC_LGOUT_01_POS | Memastikan pengguna dapat logout dari akun dengan berhasil | Pengguna sudah dalam kondisi login | 1. Pastikan pengguna sudah login<br>2. Klik tombol "Logout" di navbar | Pengguna berhasil logout dan diarahkan ke halaman Login | Pengguna berhasil logout dan diarahkan ke halaman Login | Passed |
| 4 | Search | TC_SRCH_01_POS | Memastikan fitur pencarian menampilkan produk sesuai kata kunci yang valid | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Masukkan kata kunci "dress" pada kolom pencarian<br>3. Klik tombol "Search" | Hasil pencarian menampilkan produk yang mengandung kata "dress" | Hasil pencarian menampilkan produk yang mengandung kata "dress" | Passed |
| 5 | Cart | TC_CART_01_POS | Memastikan pengguna dapat menambahkan produk ke keranjang belanja | Pengguna berada di halaman produk | 1. Buka halaman All Products<br>2. Klik tombol "Add to Cart" pada produk pertama<br>3. Klik "Continue Shopping"<br>4. Navigasi ke halaman Cart | Produk berhasil ditambahkan dan muncul di halaman Cart | Produk berhasil ditambahkan dan muncul di halaman Cart | Passed |
| 6 | Product | TC_PRD_01_POS | Memastikan halaman detail produk menampilkan informasi produk dengan lengkap dan benar | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Klik link "View Product" pada produk pertama | Halaman detail produk ditampilkan beserta nama, harga, dan kategori produk | Halaman detail produk ditampilkan beserta nama, harga, dan kategori produk | Passed |
| 7 | Navigation | TC_NAV_01_POS | Memastikan navigasi ke halaman All Products berhasil melalui navbar | Pengguna berada di halaman utama | 1. Buka halaman utama<br>2. Klik menu "Products" di navbar | Halaman All Products berhasil dibuka dan menampilkan daftar produk | Halaman All Products berhasil dibuka dan menampilkan daftar produk | Passed |
| 8 | Navigation | TC_NAV_02_POS | Memastikan halaman utama (Homepage) dapat diakses dengan sukses | Tidak ada | 1. Buka URL https://automationexercise.com | Halaman utama berhasil dimuat, logo dan konten tampil | Halaman utama berhasil dimuat, logo dan konten tampil | Passed |
| 9 | Contact Us | TC_CONT_01_POS | Memastikan pengguna dapat mengirim pesan melalui form Contact Us dengan data yang valid | Pengguna berada di halaman Contact Us | 1. Buka halaman Contact Us<br>2. Isi field Nama<br>3. Isi field Email<br>4. Isi field Subject<br>5. Isi field Message<br>6. Klik tombol "Submit" | Pesan berhasil terkirim dan muncul notifikasi sukses | Pesan berhasil terkirim dan muncul notifikasi sukses | Passed |
| 10 | Category | TC_CAT_01_POS | Memastikan halaman kategori Women menampilkan produk yang sesuai | Pengguna berada di halaman utama | 1. Klik menu kategori "Women" di sidebar<br>2. Klik sub-kategori "Dress" | Halaman kategori Women/Dress terbuka dan menampilkan produk | Halaman kategori Women/Dress terbuka dan menampilkan produk | Passed |
| 11 | Category | TC_CAT_02_POS | Memastikan halaman kategori Men menampilkan produk yang sesuai | Pengguna berada di halaman utama | 1. Klik menu kategori "Men" di sidebar<br>2. Klik sub-kategori "T-Shirts" | Halaman kategori Men/T-Shirts terbuka dan menampilkan produk | Halaman kategori Men/T-Shirts terbuka dan menampilkan produk | Passed |
| 12 | Navigation | TC_NAV_03_POS | Memastikan halaman Test Cases dapat diakses melalui navbar | Pengguna berada di halaman utama | 1. Buka halaman utama<br>2. Klik menu "Test Cases" di navbar | Halaman Test Cases berhasil dibuka | Halaman Test Cases berhasil dibuka | Passed |
| 13 | Newsletter | TC_NEWS_01_POS | Memastikan pengguna dapat subscribe newsletter dengan email valid dari footer | Pengguna berada di halaman utama | 1. Scroll ke bagian footer halaman<br>2. Masukkan email valid pada kolom subscribe<br>3. Klik tombol "Subscribe" | Muncul pesan sukses "You have been successfully subscribed!" | Muncul pesan sukses "You have been successfully subscribed!" | Passed |
| 14 | Cart | TC_CART_02_POS | Memastikan pengguna dapat menghapus produk dari keranjang belanja | Terdapat minimal 1 produk di dalam Cart | 1. Buka halaman Cart<br>2. Klik tombol "X" (delete) pada produk pertama | Produk berhasil dihapus dan jumlah item di Cart berkurang | Produk berhasil dihapus dan jumlah item di Cart berkurang | Passed |
| 15 | Cart | TC_CART_03_POS | Memastikan jumlah item di cart bertambah saat menambahkan lebih dari satu produk | Pengguna berada di halaman All Products | 1. Tambahkan produk pertama ke Cart<br>2. Tutup modal, kembali ke halaman produk<br>3. Tambahkan produk kedua ke Cart<br>4. Buka halaman Cart | Cart menampilkan 2 item yang berbeda | Cart menampilkan 2 item yang berbeda | Passed |
| 16 | Checkout | TC_CHCK_01_POS | Memastikan pengguna dapat mengakses proses Checkout setelah produk ada di Cart | Terdapat minimal 1 produk di dalam Cart | 1. Buka halaman Cart<br>2. Klik tombol "Proceed To Checkout" | Modal login/register atau halaman Checkout berhasil ditampilkan | Modal login/register atau halaman Checkout berhasil ditampilkan | Passed |
| 17 | Navigation | TC_NAV_04_POS | Memastikan title halaman utama sesuai dengan yang diharapkan | Tidak ada | 1. Buka URL https://automationexercise.com | Title halaman mengandung teks "Automation Exercise" | Title halaman mengandung teks "Automation Exercise" | Passed |
| 18 | Contact Us | TC_CONT_02_POS | Memastikan halaman Contact Us dapat diakses dan form tersedia | Pengguna berada di halaman utama | 1. Klik menu "Contact Us" di navbar | Halaman Contact Us terbuka dan form pengisian tampil dengan lengkap | Halaman Contact Us terbuka dan form pengisian tampil dengan lengkap | Passed |
| 19 | Newsletter | TC_NEWS_02_POS | Memastikan subscribe newsletter dapat dilakukan dari halaman Products | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Scroll ke bagian footer<br>3. Masukkan email valid<br>4. Klik tombol "Subscribe" | Muncul pesan sukses subscribe newsletter | Muncul pesan sukses subscribe newsletter | Passed |
| 20 | Navigation | TC_NAV_05_POS | Memastikan semua link utama di navbar berfungsi dengan benar | Pengguna berada di halaman utama | 1. Klik "Products" → verifikasi URL<br>2. Kembali ke home, klik "Cart" → verifikasi URL<br>3. Kembali ke home, klik "Signup/Login" → verifikasi URL | Setiap link navbar mengarahkan ke halaman yang sesuai | Setiap link navbar mengarahkan ke halaman yang sesuai | Passed |

### 🔴 Skenario Negatif (20 Test Cases)

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 1 | Login | TC_LGN_01_NEG | Memastikan sistem menolak login dengan email yang tidak terdaftar | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email yang belum terdaftar<br>3. Masukkan password sembarang<br>4. Klik tombol "Login" | Muncul pesan error, pengguna tidak dapat masuk | Muncul pesan error, pengguna tidak dapat masuk | Passed |
| 2 | Login | TC_LGN_02_NEG | Memastikan sistem menolak login dengan password yang salah | Pengguna memiliki akun terdaftar | 1. Buka halaman Login<br>2. Masukkan email yang terdaftar<br>3. Masukkan password yang salah<br>4. Klik tombol "Login" | Muncul pesan error "Your email or password is incorrect!", login gagal | Muncul pesan error, login gagal | Passed |
| 3 | Register | TC_REG_01_NEG | Memastikan sistem menolak registrasi dengan email yang sudah terdaftar | Terdapat akun dengan email yang sama di sistem | 1. Buka halaman Login/Register<br>2. Masukkan nama<br>3. Masukkan email yang sudah terdaftar<br>4. Klik tombol "Signup" | Muncul pesan error "Email Address already exist!", registrasi gagal | Muncul pesan error, registrasi gagal | Passed |
| 4 | Register | TC_REG_02_NEG | Memastikan sistem menolak registrasi saat semua field dikosongkan | Tidak ada | 1. Buka halaman Login/Register<br>2. Kosongkan semua field nama dan email<br>3. Klik tombol "Signup" | Form tidak tersubmit, muncul validasi HTML5 pada field yang kosong | Form tidak tersubmit, muncul validasi | Passed |
| 5 | Search | TC_SRCH_01_NEG | Memastikan sistem menampilkan hasil kosong saat kata kunci tidak ditemukan | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Masukkan kata kunci yang tidak ada (contoh: "xyzproductnotexist")<br>3. Klik tombol "Search" | Tidak ada produk yang ditampilkan | Tidak ada produk yang ditampilkan | Passed |
| 6 | Contact Us | TC_CONT_01_NEG | Memastikan form Contact Us tidak dapat disubmit saat field wajib dikosongkan | Pengguna berada di halaman Contact Us | 1. Buka halaman Contact Us<br>2. Biarkan semua field kosong<br>3. Klik tombol "Submit" | Form tidak tersubmit, muncul validasi pada field wajib, tidak ada pesan sukses | Form tidak tersubmit, muncul validasi | Passed |
| 7 | Login | TC_LGN_03_NEG | Memastikan sistem menolak login dengan format email yang tidak valid | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email tanpa format valid (tanpa "@")<br>3. Masukkan password<br>4. Klik tombol "Login" | Browser menampilkan validasi format email, login tidak diproses | Validasi format email ditampilkan, login gagal | Passed |
| 8 | Login | TC_LGN_04_NEG | Memastikan sistem menolak login saat semua field dikosongkan | Tidak ada | 1. Buka halaman Login<br>2. Kosongkan field Email dan Password<br>3. Klik tombol "Login" | Form tidak tersubmit, muncul validasi HTML5, pengguna tidak dapat login | Validasi HTML5 muncul, login tidak terjadi | Passed |
| 9 | Newsletter | TC_NEWS_01_NEG | Memastikan sistem menolak subscribe newsletter dengan format email tidak valid | Pengguna berada di halaman utama | 1. Scroll ke bagian footer<br>2. Masukkan teks bukan email (contoh: "bukan-email")<br>3. Klik tombol "Subscribe" | Browser menampilkan validasi format email, subscribe gagal | Validasi format email muncul, subscribe tidak berhasil | Passed |
| 10 | Login | TC_LGN_05_NEG | Memastikan sistem menolak login saat field password dikosongkan | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email valid<br>3. Kosongkan field Password<br>4. Klik tombol "Login" | Muncul validasi HTML5 pada field password, login tidak diproses | Validasi password muncul, login tidak terjadi | Passed |
| 11 | Register | TC_REG_03_NEG | Memastikan sistem menolak registrasi saat field nama dikosongkan | Tidak ada | 1. Buka halaman Login/Register<br>2. Kosongkan field Nama<br>3. Isi field Email dengan email valid baru<br>4. Klik tombol "Signup" | Muncul validasi HTML5 pada field nama, registrasi tidak diproses | Validasi nama muncul, registrasi tidak terjadi | Passed |
| 12 | Cart | TC_CART_01_NEG | Memastikan halaman Cart menampilkan kondisi kosong saat tidak ada produk | Cart dalam kondisi kosong | 1. Langsung buka halaman Cart (/view_cart)<br>2. Amati kondisi halaman | Halaman Cart menampilkan pesan cart kosong, tombol Checkout tidak berfungsi | Halaman Cart menampilkan kondisi kosong | Passed |
| 13 | Search | TC_SRCH_02_NEG | Memastikan sistem menangani pencarian dengan input kosong tanpa error | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Kosongkan field pencarian<br>3. Klik tombol "Search" | Sistem tidak mengalami error atau crash, halaman tetap berjalan normal | Sistem tidak error, halaman tetap normal | Passed |
| 14 | Newsletter | TC_NEWS_02_NEG | Memastikan sistem menolak subscribe newsletter saat email dikosongkan | Pengguna berada di halaman utama | 1. Scroll ke bagian footer<br>2. Kosongkan field email subscribe<br>3. Klik tombol "Subscribe" | Muncul validasi HTML5, subscribe tidak diproses | Validasi muncul, subscribe tidak berhasil | Passed |
| 15 | Navigation | TC_NAV_01_NEG | Memastikan sistem mengarahkan ulang pengguna saat mengakses halaman yang memerlukan login | Pengguna tidak sedang login | 1. Langsung akses URL /my_account tanpa login | Pengguna diarahkan ke halaman Login atau halaman lain yang sesuai | Pengguna diarahkan ke halaman yang sesuai | Passed |
| 16 | Register | TC_REG_04_NEG | Memastikan sistem menolak registrasi dengan format email tanpa domain yang valid | Tidak ada | 1. Buka halaman Login/Register<br>2. Masukkan nama valid<br>3. Masukkan email tanpa domain (contoh: "user@")<br>4. Klik tombol "Signup" | Browser menampilkan validasi format email, registrasi tidak diproses | Validasi format email muncul, registrasi gagal | Passed |
| 17 | Login | TC_LGN_06_NEG | Memastikan sistem menolak login dengan email yang mengandung spasi | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email dengan spasi (contoh: "  test @mail.com  ")<br>3. Masukkan password<br>4. Klik tombol "Login" | Login gagal karena format email mengandung spasi tidak valid | Login gagal, pengguna tidak masuk ke sistem | Passed |
| 18 | Contact Us | TC_CONT_02_NEG | Memastikan form Contact Us tidak tersubmit saat field Subject dikosongkan | Pengguna berada di halaman Contact Us | 1. Buka halaman Contact Us<br>2. Isi field Nama, Email, dan Message<br>3. Kosongkan field Subject<br>4. Klik tombol "Submit" | Muncul validasi pada field Subject, pesan tidak terkirim | Validasi Subject muncul, form tidak tersubmit | Passed |
| 19 | Login | TC_LGN_07_NEG | Memastikan sistem aman dari serangan SQL Injection pada field login | Tidak ada | 1. Buka halaman Login<br>2. Masukkan SQL injection pada field email (contoh: "'; DROP TABLE users;--")<br>3. Masukkan password sembarang<br>4. Klik tombol "Login" | Sistem menolak input, login gagal, aplikasi tetap berjalan normal tanpa crash | Login gagal, aplikasi tetap aman dan berjalan normal | Passed |
| 20 | Navigation | TC_NAV_02_NEG | Memastikan sistem menangani akses ke URL yang tidak valid dengan benar | Tidak ada | 1. Akses URL yang tidak ada (contoh: /halaman_tidak_ada_12345) | Sistem menampilkan halaman error yang sesuai atau redirect, tidak blank/crash | Sistem menampilkan halaman yang sesuai, tidak crash | Passed |

---

## 4. Teknologi yang Digunakan

```
Python 3.8+          → Bahasa pemrograman utama
Selenium 4.18.1      → Framework automation testing  
pytest 8.1.1         → Test runner dan framework
pytest-html 4.1.1    → Generate laporan HTML
webdriver-manager    → Manajemen ChromeDriver otomatis
Page Object Model    → Design pattern untuk test
```

---

## 5. Cara Menjalankan

```bash
# Install dependencies
pip install -r requirements.txt

# Jalankan semua test
python -m pytest tests/ -v

# Jalankan dengan laporan HTML
python -m pytest tests/ -v --html=reports/report.html

# Jalankan hanya test positif
python -m pytest tests/test_positive_scenarios.py -v

# Jalankan hanya test negatif  
python -m pytest tests/test_negative_scenarios.py -v
```

---

*Laporan ini dibuat berdasarkan sumber:*
- *[DataCamp - Regression Testing Guide](https://www.datacamp.com/tutorial/regression-testing)*
- *[GeeksForGeeks - Software Engineering Regression Testing](https://www.geeksforgeeks.org/software-engineering/software-engineering-regression-testing/)*
