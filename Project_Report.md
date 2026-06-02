# 📊 Laporan Proyek: Sistem Monitoring Suhu ESP32

## 1. Pendahuluan
Proyek ini mengimplementasikan sistem pemantauan suhu berbasis Internet of Things (IoT). Perangkat keras ESP32 bertindak sebagai *node* sensor yang mengukur suhu lingkungan dan mengirimkannya ke broker MQTT. Di sisi backend, sebuah server Python menerima data tersebut, menyimpannya ke database relasional SQLite, dan menyajikannya ke halaman web secara *real-time*.

## 2. Arsitektur Data (Data Flow)
Alur pertukaran data pada sistem ini dirancang dengan tahapan sebagai berikut:
1. **Perangkat Keras:** ESP32 membaca data suhu dari sensor.
2. **Protokol MQTT:** ESP32 mempublikasikan data angka tersebut ke topik `esp32/suhu`.
3. **Penyimpanan (Backend):** Skrip `server.py` yang berlangganan (*subscribe*) ke topik tersebut menangkap pesan, memformat data, dan melakukan operasi `INSERT` ke database SQLite.
4. **Visualisasi (Frontend):** Halaman `index.html` melakukan permintaan `HTTP GET` ke API lokal setiap 2 detik untuk memperbarui kartu informasi dan grafik Chart.js.

## 3. Struktur Database
Penyimpanan data menggunakan **SQLite** dengan skema tabel tunggal yang dioptimalkan untuk pencatatan data runtun waktu (*time-series*):

### Tabel: `data_suhu`
| Nama Kolom | Tipe Data | Deskripsi |
| :--- | :--- | :--- |
| `id` | INTEGER (PRIMARY KEY) | Kunci utama berperingkat otomatis |
| `waktu` | TIMESTAMP | Waktu pencatatan otomatis dari server |
| `topik` | TEXT | Nama topik MQTT (`esp32/suhu`) |
| `nilai` | REAL | Nilai angka suhu yang dikirim sensor |

## 4. Kesimpulan
Sistem berhasil mengintegrasikan perangkat keras IoT dengan penyimpanan basis data lokal yang persisten. Penggunaan SQLite memastikan data riwayat suhu tidak hilang saat server backend dimatikan, dan pustaka Chart.js memberikan visualisasi tren naik-turun suhu yang interaktif bagi pengguna.