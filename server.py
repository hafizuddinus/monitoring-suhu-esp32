import sqlite3
import json
import paho.mqtt.client as mqtt
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import time

# =====================================================================
# TAHAP 1: INISIALISASI DATABASE SQLITE
# =====================================================================
def inisialisasi_db():
    kon = sqlite3.connect('database_suhu.db')
    cur = kon.cursor()
    # Membuat tabel untuk menyimpan riwayat data jika belum ada
    cur.execute('''
        CREATE TABLE IF NOT EXISTS data_suhu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            waktu TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            topik TEXT,
            nilai REAL
        )
    ''')
    kon.commit()
    kon.close()

# Jalankan inisialisasi saat server pertama kali menyala
inisialisasi_db()


# =====================================================================
# TAHAP 2: MQTT SUBSCRIBER (MENERIMA DATA DARI ESP32)
# =====================================================================
def on_connect(client, userdata, flags, rc, properties=None):
    print("Terhubung ke Mosquitto Broker!")
    # Melakukan subscribe ke topik suhu ESP32
    client.subscribe("esp32/suhu")

def on_message(client, userdata, msg):
    try:
        nilai_suhu = float(msg.payload.decode())
        topik = msg.topic
        print(f"Menerima data: {nilai_suhu} dari {topik}")
        
        # Simpan data yang masuk ke dalam file database SQLite
        kon = sqlite3.connect('database_suhu.db')
        cur = kon.cursor()
        cur.execute("INSERT INTO data_suhu (topik, nilai) VALUES (?, ?)", (topik, nilai_suhu))
        kon.commit()
        kon.close()
        print("Data berhasil disimpan ke SQLite!")
        
    except ValueError:
        print("Data yang diterima bukan angka suhu yang valid")

# Konfigurasi Client MQTT sesuai versi pustaka di laptop
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Menghubungkan ke Mosquitto Broker lokal (Port bawaan 1883)
client.connect("localhost", 1883, 60)

# Jalankan loop MQTT di thread terpisah agar tidak mengunci program
mqtt_thread = threading.Thread(target=client.loop_forever)
mqtt_thread.daemon = True
mqtt_thread.start()


# =====================================================================
# TAHAP 3: SERVER HTTP (MENYEDIAKAN API UNTUK INDEX.HTML)
# =====================================================================
class WebRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # 1. Jika web meminta halaman utama (alamat akar '/')
        if self.path == '/':
            try:
                self.send_response(200)
                self.send_header('Content-Type', 'text/html')
                self.end_headers()
                # Membuka dan mengirimkan file index.html yang ada di folder proyek
                with open('index.html', 'rb') as file:
                    self.wfile.write(file.read())
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"File index.html tidak ditemukan di folder proyek!")

        # 2. Jika web meminta data riwayat suhu lewat alamat /api/suhu
        elif self.path == '/api/suhu':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*') 
            self.end_headers()
            
            kon = sqlite3.connect('database_suhu.db')
            cur = kon.cursor()
            cur.execute("SELECT waktu, topik, nilai FROM data_suhu ORDER BY id DESC LIMIT 20")
            baris_data = cur.fetchall()
            kon.close()
            
            list_suhu = []
            for b in baris_data:
                list_suhu.append({
                    "waktu": b[0],
                    "topik": b[1],
                    "nilai": b[2]
                })
            
            self.wfile.write(json.dumps(list_suhu).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

def jalankan_server_http():
    server_address = ('', 5000) # Server HTTP berjalan di Port 5000
    httpd = HTTPServer(server_address, WebRequestHandler)
    print("Server HTTP siap melayani web di port 5000...")
    httpd.serve_forever()

# Jalankan server HTTP di thread terpisah
http_thread = threading.Thread(target=jalankan_server_http)
http_thread.daemon = True
http_thread.start()


# =====================================================================
# PENJAGA PROGRAM UTAMA
# =====================================================================
print("Server backend Python telah berjalan sepenuhnya...")
while True:
    time.sleep(1)