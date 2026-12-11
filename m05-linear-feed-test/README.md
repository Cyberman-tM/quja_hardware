# M05 – diskreter linearer USB-CV/CC-Einspeisepfad

Stand: 11.12.2026. Eigenständiges Untersuchungsprojekt; keine Integration in
M14, keine Fertigungsfreigabe und keine Bauteilentscheidung für R6.

## Untersuchungsziel

Ein einzelner 5-V-USB-Einspeisepfad wird als linearer CV/CC-Regler mit
separater Rückstromsperre untersucht. Die zwei USB-Pfade dürfen später dieselbe
Schaltung verwenden; Batterie- und Zentralwandler bleiben außerhalb dieses
Projekts.

## Schaltungskonzept

`docs/schematic.md` beschreibt den vollständigen Testaufbau. Der Pfad besteht
aus zwei back-to-back-P-Kanal-MOSFETs, einem 20-mΩ-Kelvin-Shunt, einem
High-Side-Strommessverstärker, zwei endlichen CV/CC-Regelschleifen, einer
Dioden-Zusammenführung zum Gate und einer unabhängigen Rückstrom-/Enable-
Abschaltung. Die Rückstromsperre ist nicht als ideale Diode modelliert.

Die Stromsollwerte werden in der Simulation zunächst über eine definierte
Referenzquelle vorgegeben. Die reale Auswahl zwischen Widerstandsnetz,
Analogmultiplexer oder externem DAC bleibt offen; ein undefinierter Reset muss
hardwareseitig auf `DISABLE` fallen.

## Ausführung

`spice/m05_linear_feed.cir` ist eine ngspice-47-kompatible Netlist mit
endlicher Opamp-Bandbreite, common-drain-PMOS-Leistungspfad, serieller
Kelvin-Shuntmessung, getrennten Gate-Treibern und Rückstrom-Komparator.
Hersteller-Makromodelle sind als Austauschpunkte markiert; die drei ersten
Funktionsprüfungen wurden mit dem dokumentierten Ersatzmodell ausgeführt.

`scripts/run_sweeps.ps1` verwendet standardmäßig den vorhandenen Pfad
`C:\Tools\ngspice\bin\ngspice_con.exe` und führt ausschließlich die drei
ersten Funktionsprüfungen aus. Logs, Rohzeitreihen und die zusammengefassten
Messwerte liegen in `results/`.

Die ursprünglichen drei Läufe sind nach K1/W2 wegen unphysikalischer
Ersatzmodellströme ungültig als Funktionsnachweis. Originalnetlist, Rohdaten
und Logs bleiben unverändert. Eine separat versionierte, bilanzierte
Funktionsmodell-Variante mit CV-, CC- und Reverse-Plausibilitätschecks liegt in
`corrected-function-model/`; auch sie ist kein Hersteller- oder Hardware-
Nachweis.

## Übergabe

Die technische Übergabe wird als `M05-LINEAR-FEED-CHATGPT-UEBERGABE.zip`
aus diesem Verzeichnis erzeugt. Kosten- und Bauteilannahmen stehen in
`docs/bom.csv`, offene Punkte und Modellgrenzen in `docs/assessment.md`.

## Quellen

- TI TLV9062: https://www.ti.com/lit/ds/symlink/tlv9062.pdf
- TI INA181: https://www.ti.com/lit/ds/symlink/ina181.pdf
- ADI LT3033 Referenz: https://www.analog.com/media/en/technical-documentation/data-sheets/lt3033.pdf

