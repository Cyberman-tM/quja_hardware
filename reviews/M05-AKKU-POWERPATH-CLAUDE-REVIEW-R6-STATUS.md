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
| F1 | funktional | Geprüft; TPS25947 bleibt Arbeitskandidat, ILIM-Problem nicht gelöst | 2 |
| F2 | funktional | Geprüft; DP/DM-MUX bleibt sichtbar als TBD, Konflikt nicht entschieden | 2 |
| F3 | funktional | Geprüft; VBUS-/Suspend-Lücke dokumentiert, keine Schaltungsentscheidung | 2 |
| F4 | funktional | Geprüft; Anlaufgrenzen bleiben offen, keine Dimensionierung vorgezogen | 4 |
| F5 | funktional | Geprüft; CHG_KILL_L/THM bleiben TBD, kein Freigabepfad erfunden | 3 |
| F6 | funktional | Geprüft; Timerfrage bleibt offen | 3 |
| F7 | funktional | Dokumentkonsistenz korrigiert: RFB1/RFB2 auf 511 kΩ/91 kΩ nach TI-Arbeitswert aktualisiert | 4 |
| F8 | funktional | Bearbeitet: KiCad-Referenzen, Pinzahlen, echte Arbeitsnetze und Passivteile an NETLIST.md angeglichen | AP1 |
| F9 | funktional | Bearbeitet: THM-Richtung, NTC-Rückleiter, Packschutz- und Shuntseiten explizit markiert | AP1/3/5 |
| F10 | funktional | Geprüft; drei INA3221-Kanäle bleiben, SYS-vs.-3V3-Frage nicht entschieden | 5 |
| A1 | Ausarbeitung | Geprüft; Hardware-USB-Zustandsautomat bleibt TBD | 2 |
| A2 | Ausarbeitung | Geprüft; ON–OFF–RECOVERY bleibt unimplementiert und offen | 4 |
| A3 | Ausarbeitung | Geprüft; zweiter NTC/Hot-Komparator bleibt offen | 3 |
| A4 | Ausarbeitung | Bearbeitet: RSH1–RSH3, Arbeitsrichtungen und offene Kelvin-/Wertfragen ergänzt | 5 |
| A5 | Ausarbeitung | Bearbeitet: L1/L2 mit `I_SAT ≥ 6 A` als Qualifikationskriterium ergänzt | 4 |
| A6 | Ausarbeitung | Geprüft; IFAST bleibt DNP/TBD | 3 |
| A7 | Ausarbeitung | Geprüft; platinenseitige Packabsicherung als F1/Q2-TBD dargestellt | 3 |
| A8 | Ausarbeitung | Geprüft; Timer-Resetpfade bleiben offen | 3 |
| A9 | Ausarbeitung | Geprüft; D1 ist als USB-ESD/TVS-Interface mit TBD-MPN dokumentiert | 2 |
| N1 | Nachweis | Geprüft; TPS63802-Thermik/2-A-Nachweis bleibt offen | 5 |
| N2 | Nachweis | Geprüft; Packpfadabfall bleibt offen | 3 |
| N3 | Nachweis | Geprüft; Supplement-Übergänge bleiben Messaufgabe | 5 |
| N4 | Nachweis | Geprüft; USB-only-Leistungsgrenze bleibt offen | 2/5 |
| N5 | Nachweis | Geprüft; AICL/Begrenzer-Zusammenspiel bleibt offen | 2/5 |
| V1 | Verbesserung | Nicht umgesetzt; als Folgepaket-Option dokumentiert | 2 |
| V2 | Verbesserung | Nicht umgesetzt; kein neuer Strombegrenzer recherchiert oder ausgewählt | 2 |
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
  58 Netzen und 140 verbundenen Pins.
- `m05-akku-powerpath-entwurf/M05-ERC.json`: KiCad-ERC ohne Fehler; 27
  Warnungen wegen absichtlich einseitiger externer/TBD-/NC-Labels. Keine
  ERC-Unterdrückungen und keine pauschalen No-Connect-Marker; INA3221-NC15/
  NC16 sind als sichtbare NC-Labels dokumentiert.
- `m05-akku-powerpath-entwurf/M05-AKKU-POWERPATH-ENTWURF-R6.pdf`: zusätzliche
  Reviewansicht.
- Die Originalreviewdatei bleibt unverändert. Kein PCB-Layout, keine
  Simulation, keine Bestellung und keine Sicherheits-/Fertigungsfreigabe.
