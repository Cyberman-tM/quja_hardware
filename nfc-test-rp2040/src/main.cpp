#include <Arduino.h>
#include <SPI.h>
#include <MFRC522.h>

namespace {
constexpr uint8_t SS_PIN = 17;
constexpr uint8_t SCK_PIN = 18;
constexpr uint8_t MOSI_PIN = 19;
constexpr uint8_t MISO_PIN = 16;
constexpr uint8_t RST_PIN = 20;
constexpr uint8_t IRQ_PIN = 21;
constexpr size_t MAX_DUMP_BYTES = 256;

MFRC522 reader(SS_PIN, RST_PIN);
MFRC522::MIFARE_Key defaultKey;
bool cardSelected = false;

void printHex(const byte *data, size_t length) {
  for (size_t i = 0; i < length; ++i) {
    if (data[i] < 0x10) Serial.print('0');
    Serial.print(data[i], HEX);
    if (i + 1 < length) Serial.print(' ');
  }
}

void printVersion(byte version) {
  Serial.print(F("VersionReg=0x"));
  if (version < 0x10) Serial.print('0');
  Serial.println(version, HEX);
  switch (version) {
    case 0x88: Serial.println(F("  clone or FM version; not conclusive")); break;
    case 0x90: Serial.println(F("  MFRC522 v0.0")); break;
    case 0x91: Serial.println(F("  MFRC522 v1.0")); break;
    case 0x92: Serial.println(F("  MFRC522 v2.0")); break;
    case 0x12: Serial.println(F("  MFRC522 v2.0 (reported by some boards)")); break;
    case 0x00: Serial.println(F("  no response / wiring / power problem")); break;
    case 0xFF: Serial.println(F("  no response / SPI or clone problem")); break;
    default: Serial.println(F("  unknown or clone value")); break;
  }
}

void printCard() {
  Serial.print(F("UID (")); Serial.print(reader.uid.size); Serial.print(F(" bytes): "));
  printHex(reader.uid.uidByte, reader.uid.size); Serial.println();
  Serial.print(F("SAK=0x"));
  if (reader.uid.sak < 0x10) Serial.print('0');
  Serial.println(reader.uid.sak, HEX);
  Serial.println(F("ATS: not requested; ISO-DEP activation/chaining is not implemented here."));
  Serial.print(F("Library SAK classification: "));
  Serial.println(MFRC522::PICC_GetTypeName(MFRC522::PICC_GetType(reader.uid.sak)));
  Serial.println(F("Type-4A/B is not proven by UID/SAK alone."));
}

bool selectCard() {
  byte atqa[2] = {};
  byte atqaSize = sizeof(atqa);
  MFRC522::StatusCode atqaStatus = reader.PICC_RequestA(atqa, &atqaSize);
  if (atqaStatus != MFRC522::STATUS_OK) {
    Serial.println(F("No NFC-A card selected."));
    cardSelected = false;
    return false;
  }
  Serial.print(F("ATQA: ")); printHex(atqa, atqaSize); Serial.println();
  reader.uid.size = 0;
  if (reader.PICC_Select(&reader.uid) != MFRC522::STATUS_OK) {
    Serial.println(F("No NFC-A card selected."));
    cardSelected = false;
    return false;
  }
  cardSelected = true;
  printCard();
  return true;
}

void haltCard() {
  reader.PICC_HaltA();
  reader.PCD_StopCrypto1();
  cardSelected = false;
}

void selfTest() {
  Serial.println(F("Running MFRC522 digital self-test; RF/tag test is separate."));
  bool ok = reader.PCD_PerformSelfTest();
  Serial.println(ok ? F("SELFTEST: PASS") : F("SELFTEST: FAIL"));
  reader.PCD_Init();
}

void dumpBlocks() {
  if (!selectCard()) return;
  byte buffer[18];
  byte size = sizeof(buffer);
  constexpr byte firstBlock = 0;
  constexpr byte blockCount = 16; // bounded diagnostic window; no writes
  for (byte block = firstBlock; block < blockCount; ++block) {
    size = sizeof(buffer);
    MFRC522::StatusCode status = reader.MIFARE_Read(block, buffer, &size);
    Serial.print(F("block ")); Serial.print(block); Serial.print(F(": "));
    if (status == MFRC522::STATUS_OK) printHex(buffer, 16);
    else Serial.print(reader.GetStatusCodeName(status));
    Serial.println();
  }
  Serial.println(F("Dump is limited to 16-byte NFC-A reads; no capacity is inferred from this window."));
  haltCard();
}

void readNdef() {
  if (!selectCard()) return;
  byte buffer[18];
  byte size = sizeof(buffer);
  byte bytes[MAX_DUMP_BYTES] = {};
  size_t used = 0;
  for (byte block = 1; block < 17 && used < sizeof(bytes); ++block) {
    size = sizeof(buffer);
    if (reader.MIFARE_Read(block, buffer, &size) != MFRC522::STATUS_OK) break;
    size_t take = min<size_t>(16, sizeof(bytes) - used);
    memcpy(bytes + used, buffer, take); used += take;
  }
  Serial.print(F("NDEF/TLV window (")); Serial.print(used); Serial.println(F(" bytes):"));
  printHex(bytes, used); Serial.println();
  Serial.println(F("TLV parser: scanning for NDEF Message TLV (0x03); extended TLV and chunked records are reported, not rewritten."));
  for (size_t i = 0; i + 1 < used; ++i) {
    if (bytes[i] != 0x03) continue;
    size_t length = bytes[i + 1];
    size_t header = 2;
    if (length == 0xFF && i + 3 < used) { length = (bytes[i + 2] << 8) | bytes[i + 3]; header = 4; }
    if (i + header + length > used) { Serial.println(F("NDEF TLV is truncated in bounded window.")); break; }
    Serial.print(F("NDEF payload length=")); Serial.println(length);
    Serial.print(F("NDEF payload hex: ")); printHex(bytes + i + header, length); Serial.println();
    break;
  }
  haltCard();
}

void writeNdef() {
  Serial.println(F("DANGER: this writes an NTAG/MIFARE Ultralight data area and may overwrite existing NDEF."));
  Serial.println(F("Only use a disposable test NTAG216. No lock bits, passwords, or format commands are sent."));
  Serial.println(F("Type exactly: WRITE NTAG216"));
  while (!Serial.available()) delay(10);
  String confirmation = Serial.readStringUntil('\n'); confirmation.trim();
  if (confirmation != F("WRITE NTAG216")) { Serial.println(F("Write cancelled.")); return; }
  if (!selectCard()) return;
  const char text[] = "quja M08 test";
  const uint8_t textLen = sizeof(text) - 1;
  const uint8_t payloadLen = textLen + 2; // language code length + text
  const uint8_t ndefLen = payloadLen + 3; // type-length + payload-length + type 'T'
  const byte encoded[] = {0x03, ndefLen, 0xD1, 0x01, payloadLen, 'T', 0x02, 'e', 'n',
                         text[0], text[1], text[2], text[3], text[4], text[5], text[6],
                         text[7], text[8], text[9], text[10], text[11], text[12], 0xFE};
  byte page4[4] = {encoded[0], encoded[1], encoded[2], encoded[3]};
  byte page5[4] = {encoded[4], encoded[5], encoded[6], encoded[7]};
  byte page6[4] = {encoded[8], encoded[9], encoded[10], encoded[11]};
  byte page7[4] = {encoded[12], encoded[13], encoded[14], encoded[15]};
  byte page8[4] = {encoded[16], encoded[17], encoded[18], encoded[19]};
  byte page9[4] = {encoded[20], encoded[21], encoded[22], 0x00};
  byte *pages[] = {page4, page5, page6, page7, page8, page9};
  bool ok = true;
  for (byte i = 0; i < 6; ++i) {
    MFRC522::StatusCode status = reader.MIFARE_Ultralight_Write(4 + i, pages[i], 4);
    Serial.print(F("write page ")); Serial.print(4 + i); Serial.print(F(": "));
    Serial.println(status == MFRC522::STATUS_OK ? F("OK") : reader.GetStatusCodeName(status));
    if (status != MFRC522::STATUS_OK) { ok = false; break; }
  }
  Serial.println(ok ? F("Write command completed; run ndef to verify readback.") : F("Write failed; no retry or format was attempted."));
  haltCard();
}

void apdu() {
  Serial.println(F("APDU passthrough is not implemented by the stock MFRC522 library."));
  Serial.println(F("ISO-DEP requires an explicit RATS/ATS activation layer, chaining, timing and response validation."));
  Serial.println(F("This project therefore reports APDU as unsupported instead of pretending Type-4 support."));
}

void printMenu() {
  Serial.println(F("\nM08 RP2040/RC522 test menu"));
  Serial.println(F("  i  initialize + version"));
  Serial.println(F("  s  MFRC522 digital self-test"));
  Serial.println(F("  d  detect NFC-A; print UID/SAK"));
  Serial.println(F("  r  bounded raw NFC-A block dump"));
  Serial.println(F("  n  bounded NDEF/TLV read attempt"));
  Serial.println(F("  a  ISO-DEP/APDU capability status"));
  Serial.println(F("  w  explicit NTAG216 NDEF write test"));
  Serial.println(F("  f  RF field on"));
  Serial.println(F("  o  RF field off"));
  Serial.println(F("  h  this help"));
}
}

void setup() {
  Serial.begin(115200);
  unsigned long start = millis();
  while (!Serial && millis() - start < 3000) delay(10);
  pinMode(IRQ_PIN, INPUT);
  // The PlatformIO Pico board maps SPI0 to GP18/GP19/GP16 by default.
  SPI.begin();
  for (byte i = 0; i < 6; ++i) defaultKey.keyByte[i] = 0xFF;
  reader.PCD_Init();
  Serial.println(F("M08 test project: hardware tests are not performed automatically."));
  printVersion(reader.PCD_ReadRegister(MFRC522::VersionReg));
  printMenu();
}

void loop() {
  if (!Serial.available()) return;
  char command = Serial.read();
  while (Serial.available()) Serial.read();
  switch (command) {
    case 'i': reader.PCD_Init(); printVersion(reader.PCD_ReadRegister(MFRC522::VersionReg)); break;
    case 's': selfTest(); break;
    case 'd': selectCard(); break;
    case 'r': dumpBlocks(); break;
    case 'n': readNdef(); break;
    case 'a': apdu(); break;
    case 'w': writeNdef(); break;
    case 'f': reader.PCD_AntennaOn(); Serial.println(F("RF field requested ON.")); break;
    case 'o': reader.PCD_AntennaOff(); Serial.println(F("RF field requested OFF.")); break;
    case 'h': printMenu(); break;
    default: Serial.println(F("Unknown command; press h for help.")); break;
  }
}
