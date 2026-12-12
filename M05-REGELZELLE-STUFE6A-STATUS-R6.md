# M05 – Stufe 6a: Status des ausschließlichen TPS62933-Herstellerlaufs

Stand: 12.12.2026. Der Auftrag wurde ausschließlich bis zur
Umgebungsprüfung bearbeitet. Es wurde keine Schaltung geändert und keine
Ersatzsimulation ausgeführt.

## Befund

- Lokaler Repository-Stand wurde per Fast-Forward auf `origin/main` / Commit
  `df64cc0` aktualisiert.
- PSpice for TI ist auf dem Prüfhost nicht installiert; es wurde kein
  `pspice`-/Cadence-Programm gefunden.
- Das originale TPS62933-Modell `SLUM790.ZIP` / `TPS62933_TRANS.LIB` ist
  verschlüsselt und liegt nicht als ausführbare lokale PSpice-for-TI-Umgebung
  vor. `TPS62933P` wurde ausdrücklich nicht verwendet.
- ngspice ist für diesen Auftrag nicht zulässig, weil damit der verschlüsselte
  TPS62933-Herstellerlauf nicht nachgewiesen werden kann.

## Erforderliche Nutzeraktion

1. Auf der offiziellen TI-Seite [PSpice for TI](https://www.ti.com/tool/PSPICE-FOR-TI)
   mit einem myTI-Konto den Download über **Request** anfordern.
2. Den von TI bereitgestellten Installer und gegebenenfalls den Access Key
   installieren/eingeben.
3. PSpice for TI einmal starten und danach mitteilen, dass die Installation
   abgeschlossen ist. Ein manueller Lauf des eigentlichen Testdecks ist erst
   danach erforderlich; bis dahin bleibt dieses Arbeitspaket gestoppt.

TI beschreibt PSpice for TI als Cadence-PSpice-Umgebung mit vorinstallierten
TI-Modellen; der Zugriff erfolgt über Request, Download und Installation.
Nach der Nutzeraktion wird ausschließlich das originale `TPS62933`-Modell
verwendet. Es werden weder `TPS62933P` noch Ersatzmodelle oder alternative
Regler eingesetzt.

## Ergebnis / Grenzen

Kein Herstellerlauf, keine Messwerte, keine Aussage über die Schaltung. Die
vorherigen Stufe-5-Funktionsmodell-Ergebnisse bleiben unverändert und werden
nicht als Stufe-6a-Ergebnis wiederverwendet.
