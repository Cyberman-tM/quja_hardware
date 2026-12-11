# Idealisiertes Modell der 0,02-Ω-Variante

Für Quelle k gilt:

`I_k(V) = clamp((Vset_k - V) / 0,02 Ω, 0, Ilimit_k)`

mit `Vset = [4,6; 4,3; 4,0] V`. Die Stromlimits sind unabhängig und können
je Quelle geändert werden. Die Strombegrenzung ist kontinuierlich und wird
nicht als harter Prioritätsmultiplexer modelliert. Durch den kleinen Droop
bleibt die Quelle mit höherem Sollwert bei variablen Limits bevorzugt, solange
die angeforderte Last unter ihrem eigenen Limit liegt.

Das Modell beweist keine reale Reglercharakteristik, Stromaufteilung,
Stabilität, Thermik oder Rückstromfestigkeit.

