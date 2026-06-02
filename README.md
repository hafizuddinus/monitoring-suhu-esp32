# 🌡️ Sistem Monitoring Suhu Real-Time ESP32 (IoT)

Proyek ini adalah sistem pemantauan suhu berbasis *Internet of Things* (IoT) menggunakan ESP32 yang mengirimkan data suhu melalui protokol MQTT. Data kemudian disimpan ke dalam database SQLite oleh server backend Python dan divisualisasikan secara dinamis menggunakan Chart.js pada halaman web.

## 🛠️ Arsitektur Sistem
* **Hardware:** ESP32 & Sensor Suhu
* **Protokol Komunikasi:** MQTT (Mosquitto Broker)
* **Backend:** Python (HTTP & MQTT Client)
* **Database:** SQLite 🗄️
* **Frontend:** HTML, CSS, JavaScript (Chart.js) 📉

## 🚀 Cara Menjalankan Proyek
1. Pastikan **Mosquitto MQTT Broker** sudah aktif di sistem kamu.
2. Hubungkan perangkat **ESP32** ke sumber daya agar mulai mengirim data.
3. Jalankan server backend dengan perintah:
   ```bash
   python server.py

## 📊 Dokumentasi Sistem
### 🖥️ Dasbor Pemantauan Real-Time
![Dasbor Suhu](plot%20png/tampilan_dasbor.png)
