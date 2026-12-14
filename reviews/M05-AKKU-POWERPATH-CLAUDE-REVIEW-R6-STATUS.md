# M05 Claude-Review R6 – Bearbeitungsstatus Arbeitspaket 1

Stand: 13.12.2026. Grundlage ist ausschließlich das unveränderte Original
`M05-AKKU-POWERPATH-CLAUDE-REVIEW-R6.md`. Dieser Status trennt technische
Prüfung und Umsetzung von einer Nutzerentscheidung: Kein Befund wird hier als
akzeptiert, geschlossen oder freigegeben bewertet. Alle technischen
Sicherheits- und Architekturthemen bleiben **Noch nicht bewertet** für die
gemeinsame Entscheidung.

## Paketgrenze

Arbeitspaket 1 bearbeitet nur Schaltplan-/Dokumentkonsistenz und die
Nachweisartefakte. Die technischen Folgepakete sind USB (2), Akku/Ladesicherheit
(3), Systemversorgung/Recovery (4) sowie Messung/Gesamtkosten/Nachweise (5).
Es wurden keine Review-Vorschläge V1–V7 als Architekturentscheidung umgesetzt.

## Befundmatrix

| ID | Kategorie | Technischer Bearbeitungsstand in AP1 | Folgepaket |
|---|---|---|---|
| K1 | kritisch | Geprüft; Temperaturfenster bleibt unverändert offen, keine Freigabe | 3 |
| K2 | kritisch | Geprüft; Q2-Verpolschutz als eigener TBD-Block und Netzliste ergänzt, Nachweis offen | 3 |
| K3 | kritisch | Geprüft; F1/Q2/Packpfad und Stromgrenzen explizit als TBD dokumentiert | 3 |
| K4 | kritisch | Geprüft; UVLO/Wiederanlaufsperre nicht vorweggenommen, offen | 4 |
| F1 | funktional | AP2: TPS25947 für USB-ILIM ausgeschlossen; TPS25200/TPS2553 nur Arbeitsvergleich, keine Freigabe | 2 |
| F2 | funktional | AP2: direkter D+/D−-Pfad als Arbeitsvariante; U3 Alternative, MAX77757-DP/DN offen bis EV-Kit-Test | 2 |
| F3 | funktional | AP2: R6/R7-VBUS_DET und U7/U8-Schnittstelle ergänzt; Suspend/Back-Power bleibt offen | 2 |
| F4 | funktional | Geprüft; Anlaufgrenzen bleiben offen, keine Dimensionierung vorgezogen | 4 |
| F5 | funktional | Geprüft; CHG_KILL_L/THM bleiben TBD, kein Freigabepfad erfunden | 3 |
| F6 | funktional | Geprüft; Timerfrage bleibt offen | 3 |
| F7 | funktional | Dokumentkonsistenz korrigiert: RFB1/RFB2 auf 511 kΩ/91 kΩ nach TI-Arbeitswert aktualisiert | 4 |
| F8 | funktional | Bearbeitet: KiCad-Referenzen, Pinzahlen, echte Arbeitsnetze und Passivteile an NETLIST.md angeglichen | AP1 |
| F9 | funktional | Bearbeitet: THM-Richtung, NTC-Rückleiter, Packschutz- und Shuntseiten explizit markiert | AP1/3/5 |
| F10 | funktional | Geprüft; drei INA3221-Kanäle bleiben, SYS-vs.-3V3-Frage nicht entschieden | 5 |
| A1 | Ausarbeitung | AP2: Hardware-USB-Zustandslogik als U8 markiert; MPN, Wahrheitstabelle und Nachweis offen | 2 |
| A2 | Ausarbeitung | Geprüft; ON–OFF–RECOVERY bleibt unimplementiert und offen | 4 |
| A3 | Ausarbeitung | Geprüft; zweiter NTC/Hot-Komparator bleibt offen | 3 |
| A4 | Ausarbeitung | Bearbeitet: RSH1–RSH3, Arbeitsrichtungen und offene Kelvin-/Wertfragen ergänzt | 5 |
| A5 | Ausarbeitung | Bearbeitet: L1/L2 mit `I_SAT ≥ 6 A` als Qualifikationskriterium ergänzt | 4 |
| A6 | Ausarbeitung | Geprüft; IFAST bleibt DNP/TBD | 3 |
| A7 | Ausarbeitung | Geprüft; platinenseitige Packabsicherung als F1/Q2-TBD dargestellt | 3 |
| A8 | Ausarbeitung | Geprüft; Timer-Resetpfade bleiben offen | 3 |
| A9 | Ausarbeitung | AP2: D1 bleibt USB-ESD/TVS-Interface; separate Daten-/VBUS-Auswahl und TBD-MPN offen | 2 |
| N1 | Nachweis | Geprüft; TPS63802-Thermik/2-A-Nachweis bleibt offen | 5 |
| N2 | Nachweis | Geprüft; Packpfadabfall bleibt offen | 3 |
| N3 | Nachweis | Geprüft; Supplement-Übergänge bleiben Messaufgabe | 5 |
| N4 | Nachweis | AP2: USB-only-Zustands-/Stromtabelle und VBUS_DET ergänzt; Messnachweis bleibt offen | 2/5 |
| N5 | Nachweis | AP2: TPS25200/TPS2553/TPS2554/TPS25947 verglichen; AICL/UVLO/Kabelabfall offen | 2/5 |
| V1 | Verbesserung | AP2 als Arbeitsvariante dokumentiert: direkter Host-Datenpfad; keine Architekturentscheidung | 2 |
| V2 | Verbesserung | AP2: TPS25200 bevorzugt, TPS2553 Vergleich; exaktes MPN und Freigabe offen | 2 |
| V3 | Verbesserung | Nicht umgesetzt; ENBST-Arbeitsnetz und Low-Pull bleiben erhalten | 4 |
| V4 | Verbesserung | Nicht umgesetzt; Latch/NTC-Schutz nicht ohne Gleichwertigkeitsnachweis gestrichen | 3 |
| V5 | Verbesserung | Nicht umgesetzt; TPS63802-EN/Latch bleibt offen | 4 |
| V6 | Verbesserung | Nicht umgesetzt; drei Messkanäle bleiben als bestehende Anforderung erhalten | 5 |
| V7 | Verbesserung | Als Dokumentkorrektur eingearbeitet: 511 kΩ/91 kΩ und L2-Kriterium; Bauteilfreigabe bleibt offen | 4 |

## Nachweis der AP1-Artefakte

- `m05-akku-powerpath-entwurf/M05-AKKU-POWERPATH-ENTWURF-R6.kicad_sch`:
  selbst erstellte Symbole mit 24 MAX77757-, 10 TPS63802- und 16 INA3221-
  Pins; 34 Bauteile mit Referenzen gemäß NETLIST.md.
- `m05-akku-powerpath-entwurf/M05-netlist.xml`: KiCad-10.0.8-Export mit
  38 Bauteilen, 65 Netzen und 157 verbundenen Pins im AP2-Stand.
- `m05-akku-powerpath-entwurf/M05-ERC.json`: KiCad-ERC ohne Fehler; 33
  Warnungen wegen absichtlich einseitiger externer/TBD-/NC-Labels. Keine
  ERC-Unterdrückungen und keine pauschalen No-Connect-Marker; INA3221-NC15/
  NC16 sind als sichtbare NC-Labels dokumentiert.
- `m05-akku-powerpath-entwurf/M05-AKKU-POWERPATH-ENTWURF-R6.pdf`: zusätzliche
  Reviewansicht.
- Die Originalreviewdatei bleibt unverändert. Kein PCB-Layout, keine
  Simulation, keine Bestellung und keine Sicherheits-/Fertigungsfreigabe.

## AP2 USB – technischer Bearbeitungsstand

AP2 ist technisch bearbeitet, aber nicht als Nutzerentscheidung bewertet oder
freigegeben. Der KiCad-Entwurf und die Dokumente führen die USB-Arbeitsvariante
mit TPS25200/TPS2553-Vergleich, direktem Host-Datenpfad, offenem MAX77757-DP/DN,
U7/U8 sowie R6/R7. Offen bleiben insbesondere EV-Kit-Messungen für DP/DN,
CC/BC1.2, DCD/AICL/UVLO, Kabelabfall und Suspend; außerdem die konkrete
Zustandslogik, ESP32-VIH/Back-Power, MPN/Toleranzen, Thermik und Kosten.

## AP2a USB/Ladecontroller – technischer Bearbeitungsstand

AP2a vergleicht ausschließlich zwei Integrationen und trifft keine
Nutzerentscheidung. Variante A mit MAX77757HEFG360+, TUSB320 und TPS25200
bleibt wegen der doppelten CC/Rd-Eigentümerschaft in der genannten Form
zurückgestellt. Variante B mit MAX77787HEWX+ ist als plausiblere Arbeitsbasis
dokumentiert, aber wegen 500-mA-Default/SDP, `INLIM`-Geltungsbereich,
Suspend-/AICL-/UVLO-/D+/D−-/VBUS_DET-/NTC-/Back-Power-Nachweisen blockiert.
Der bestehende KiCad-Entwurf wurde in AP2a nicht geändert.

## Claude-B1–B8 – gezielte Bearbeitung 14.12.2026

Der unabhängige Architekturvorschlag unter
`reviews/M05-ARCHITEKTUR-VEREINFACHUNG-CLAUDE-R6.md` bleibt ein
unveränderter Lösungsvorschlag und wurde nicht als Nutzerentscheidung
übernommen. B2/B7/B8 sowie belegbare Teile von B5/B6 wurden als
Arbeitsänderungen im KiCad-Entwurf und in `NETLIST.md` umgesetzt. B1, B3,
B4 und die Pack-Domäne B5 bleiben wegen fehlender Zustands-, SOA-, NTC- und
Packnachweise offen. U1/U3/U6/U7/U8 und Q2 wurden nicht ohne
Gleichwertigkeitsnachweis entfernt. Der Status bleibt **Noch nicht bewertet /
BLOCKIERT**, nicht akzeptiert und nicht freigegeben.
