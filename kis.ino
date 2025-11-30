#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <Keypad.h>
#include <LiquidCrystal_I2C.h>
#include <SPI.h>
#include <MFRC522.h>

// CONFIG
#define AP_SSID       "ESP32_PARQUE"
#define AP_PASSWORD   "12345678"

#define API_URL       "http://192.168.4.2:8000"  

#define RST_PIN       16
#define SS_PIN        17

//OBJETOS 
MFRC522 mfrc522(SS_PIN, RST_PIN);
LiquidCrystal_I2C lcd(0x27, 16, 2);

// Keypad
const byte ROWS = 4;
const byte COLS = 4;
char keys[ROWS][COLS] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};

byte rowPins[ROWS] = {25, 26, 27, 14};       
byte colPins[COLS] = {32, 33, 13, 12};    

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);

// VARIABLES 
bool modoVincular = false;


//INICIAR AP
void iniciarAP() {
  WiFi.softAP(AP_SSID, AP_PASSWORD);
  delay(1000);
}


// LEER UID RFID
String leerUID() {
  if (!mfrc522.PICC_IsNewCardPresent()) return "";
  if (!mfrc522.PICC_ReadCardSerial()) return "";

  String uid = "";
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    uid += String(mfrc522.uid.uidByte[i], HEX);
  }
  uid.toUpperCase();
  return uid;
}

// PEDIR PIN
String pedirPIN() {
  lcd.clear();
  lcd.print("Ingrese PIN:");
  lcd.setCursor(0, 1);

  String pin = "";
  while (pin.length() < 6) {
    char key = keypad.getKey();
    if (key >= '0' && key <= '9') {
      pin += key;
      lcd.print("*");
    }
  }

  return pin;
}

// ENVIAR POST
bool enviarPOST(String endpoint, String jsonPayload) {
  HTTPClient http;
  String url = String(API_URL) + endpoint;

  http.begin(url);
  http.addHeader("Content-Type", "application/json");

  int httpCode = http.POST(jsonPayload);

  Serial.println("POST -> " + url);
  Serial.println("JSON: " + jsonPayload);
  Serial.println("CODE: " + String(httpCode));

  bool ok = httpCode == 200 || httpCode == 201;

  http.end();
  return ok;
}

// VINCULAR TARJETA
void vincularTarjeta(String uid) {
  String pin = pedirPIN();

  String json = "{\"uid_rfid\":\"" + uid + "\",\"pin\":\"" + pin + "\"}";

  if (enviarPOST("/tarjetas/vincular", json)) {
    lcd.clear();
    lcd.print("Vinculada!");
  } else {
    lcd.clear();
    lcd.print("Error");
  }

  delay(1500);
}

// SCAN GENERAL (entrada/salida)
void procesarScan(String uid) {

  String pin = pedirPIN();

  String json = "{\"uid_rfid\":\"" + uid + "\",\"pin\":\"" + pin + "\"}";

  if (enviarPOST("/turnos/scan", json)) {
    lcd.clear();
    lcd.print("OK!");
  } else {
    lcd.clear();
    lcd.print("PIN incorrecto");
    delay(1500);
  }

  delay(1500);
}

//SETUP
void setup() {
  Serial.begin(115200);

  lcd.init();
  lcd.backlight();

  lcd.print("Iniciando...");

  iniciarAP();

  SPI.begin();
  mfrc522.PCD_Init();

  lcd.clear();
  lcd.print("Listo!");
}


//LOOP

void loop() {

  // detectar tecla A para vincular
  char key = keypad.getKey();
  if (key == 'A') {
    modoVincular = true;
    lcd.clear();
    lcd.print("Modo Vincular");
    lcd.setCursor(0, 1);
    lcd.print("Acerque tarjeta");
    delay(500);
  }

  // leer tarjeta
  String uid = leerUID();
  if (uid == "") return;

  lcd.clear();
  lcd.print("UID:");
  lcd.setCursor(0, 1);
  lcd.print(uid);
  delay(500);

  if (modoVincular) {
    modoVincular = false;
    vincularTarjeta(uid);
    return;
  }

  // entrada/salida
  procesarScan(uid);
}
