# M05 Variantenvergleich A/B

Stand: 14.12.2026 · beide Varianten **BLOCKIERT für Freigabe**.

| Kriterium | A: bestehender Entwurf | B: separater Gegenentwurf |
|---|---|---|
| Quelle | `m05-akku-powerpath-entwurf/` | `m05-vereinfachter-entwurf/` |
| KiCad-Artefakt | unverändert, 45 Bauteile/82 Netze/330 Pins, 86 ERC-Verstöße | eigener Export, gleiche Arbeitsbasis; U1/U3/U7/U8 als DNP-Integrationsmarker |
| USB | externe U1/U3/U7/U8-Gegenstellen sichtbar | MAX77787-CC/PowerPath und direkter DP/DN-Pfad als Hypothese |
| Schutz | vorhandene Schutzblöcke sichtbar, nicht freigegeben | Pack-/NTC-/UVLO-/Recovery-Blöcke bewusst beibehalten; keine Gleichwertigkeit behauptet |
| Messung | U5 USB/BAT/SYS plus U11 3V3 | dieselbe Vierstellen-Arbeitsannahme |
| Kosten | AP5-Untergrenze ca. $2,46, unvollständig | keine belastbare neue Summe; fehlende WLP-/Schutz-/Packkosten explizit offen |

B ist damit ein prüfbarer Alternativentwurf, aber keine Entscheidung für MAX77787, keine Anforderungsreduktion und keine Freigabe von Vereinfachungen. E2 OFF-Laden und E7 Suspend ohne Pack bleiben Nutzeroptionen. M1–M15 aus `SAFETY-TESTPLAN-R6.md` sind vor einer Übernahme weiterhin offen.
