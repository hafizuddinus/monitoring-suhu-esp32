#include <WiFi.h>
#include <PubSubClient.h>

// 1. Identitas Jaringan & Server (Sesuaikan dengan Wifi dan IP Laptopmu)
const char* ssid = "d"; 
const char* password = "00001111";
const char* mqtt_server = "10.30.57.46";

WiFiClient espClient;
PubSubClient client(espClient);

void setup() {
  Serial.begin(115200);
  setup_wifi();
  client.setServer(mqtt_server, 1883);
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  // Timer menggunakan millis() setiap 2 detik
  static unsigned long lastMsg = 0;
  if (millis() - lastMsg > 2000) { 
    lastMsg = millis();
    
    // Membaca suhu internal ESP32
    float suhuInternal = temperatureRead(); 
    
    // Mengirim data suhu ke topik "esp32/suhu"
    client.publish("esp32/suhu", String(suhuInternal).c_str());
    
    Serial.print("Suhu Chip Terkirim: ");
    Serial.println(suhuInternal);
  }
}

void setup_wifi() {
  delay(10);
  Serial.println();
  Serial.print("Connecting to ");
  Serial.println(ssid);
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");
}

void reconnect() {
  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    // Menggunakan Client ID yang unik
    if (client.connect("ESP32_Suhu_Internal")) { 
      Serial.println("connected");
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again in 5 seconds");
      delay(5000);
    }
  }
}