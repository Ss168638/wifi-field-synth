#include <ESP8266WiFi.h>

extern "C" {
#include "user_interface.h"
}

void ICACHE_RAM_ATTR snifferCallback(uint8_t *buf, uint16_t len);

// Lock to Wi-Fi router's channel (usually 1, 6, or 11) for clear movement tracking.
// Set ENABLE_CHANNEL_HOP to True incase if want to scan whole room.
const int TARGET_CHANNEL = 6;
const bool ENABLE_CHANNEL_HOP = false;

const unsigned long SAMPLE_INTERVAL_MS = 20; // 20 UPDATED PER SECOND

// Shared with the Wi-Fi interrupt callback.
volatile uint32_t packetCount = 0;
volatile int32_t rssiSum = 0;
volatile int8_t rssiMin = 0;
volatile int8_t rssiMax = -127;

int currentChannel = TARGET_CHANNEL;
unsigned long lastSampleTime = 0;
unsigned long lastHOPTime = 0;

void ICACHE_RAM_ATTR snifferCallback(uint8_t *buf, uint16_t len) {

  if (len < 12) return; // Ignore packets that are too short

  // On ESP8266, buff[0] is the signed 8-bit RSSI from RxCount.
  int8_t rssi = (int8_t)buf[0];

  packetCount++;
  rssiSum += rssi;
  if (packetCount == 1 || rssi < rssiMin) rssiMin = rssi;
  if (packetCount == 1 || rssi > rssiMax) rssiMax = rssi;
}

void setup() {
  Serial.begin(115200);
  delay(500);

  wifi_set_opmode(STATION_MODE);
  wifi_promiscuous_enable(0); // Disable promiscuous mode before setting the channel
  wifi_set_promiscuous_rx_cb(snifferCallback);
  wifi_set_channel(currentChannel);
  wifi_promiscuous_enable(1); // Enable promiscuous mode

  // Header Line for the PC visualizer
  Serial.println("ts,ch,pkts,avg_rssi,spread");
}

void loop() {
  unsigned long now = millis();

  if(now - lastSampleTime >= SAMPLE_INTERVAL_MS) {

      // Safely snapshot and reset counters
      noInterrupts();
      uint32_t pkts = packetCount;
      int32_t sum = rssiSum;
      int8_t minR = rssiMin;
      int8_t maxR = rssiMax;
      packetCount = 0;
      rssiSum = 0;
      rssiMin = 0;
      rssiMax = -127;
      interrupts();

      int avgRssi = (pkts > 0) ? (sum / pkts) : -100;
      int spread = (pkts > 0) ? (maxR - minR) : 0;

      // Send one compact CSV line over serial
      Serial.printf("%lu,%d,%u,%d,%d\n", now, currentChannel, pkts, avgRssi, spread);

  }

  if (ENABLE_CHANNEL_HOP && (now - lastHOPTime >= 1000)) {

    lastHOPTime = now;
    currentChannel = (currentChannel % 13) + 1; // Cycle through channels 1-13
    wifi_set_channel(currentChannel);
  }
}

