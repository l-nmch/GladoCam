#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>
#include <ArduinoJson.h>
#include <Servo.h>

const char* ssid = "<SSID>";
const char* password = "<PASSWORD>";

Servo servos[2];
int pins[2] = {4, 15};

ESP8266WebServer server(80);

void moveServo(int idx, int angle) {
  if (idx < 0 || idx >= 2) return;

  angle = constrain(angle, 0, 190);
  servos[idx].write(angle);
  Serial.printf("Servo %d -> %d°\n", idx, angle);
}

void handleSetPosition() {
  if (server.method() != HTTP_POST) {
    server.send(405, "application/json", "{\"error\":\"POST only\"}");
    return;
  }

  StaticJsonDocument<200> doc;
  DeserializationError error = deserializeJson(doc, server.arg("plain"));
  if (error) {
    server.send(400, "application/json", "{\"error\":\"Bad JSON\"}");
    return;
  }

  int servo = doc["servo"];
  int angle = doc["angle"];

  if (servo < 0 || servo >= 2) {
    server.send(400, "application/json", "{\"error\":\"Invalid servo index\"}");
    return;
  }

  moveServo(servo, angle);

  StaticJsonDocument<200> resDoc;
  resDoc["servo"] = servo;
  resDoc["angle"] = servos[servo].read();
  String response;
  serializeJson(resDoc, response);
  server.send(200, "application/json", response);
}

void handleGetPosition() {
  if (!server.hasArg("servo")) {
    server.send(400, "application/json", "{\"error\":\"Missing servo param\"}");
    return;
  }

  int servo = server.arg("servo").toInt();
  if (servo < 0 || servo >= 2) {
    server.send(400, "application/json", "{\"error\":\"Invalid servo index\"}");
    return;
  }

  StaticJsonDocument<200> resDoc;
  resDoc["servo"] = servo;
  resDoc["angle"] = servos[servo].read();
  String response;
  serializeJson(resDoc, response);
  server.send(200, "application/json", response);
}

void setup() {
  Serial.begin(9600);

  for (int i = 0; i < 2; i++) {
    servos[i].attach(pins[i]);
    servos[i].write(90);
  }

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");
  Serial.print("IP: ");
  Serial.println(WiFi.localIP());

  server.on("/position", HTTP_POST, handleSetPosition);
  server.on("/position", HTTP_GET, handleGetPosition);
  server.begin();
  Serial.println("HTTP server started");
}

void loop() {
  server.handleClient();
}
