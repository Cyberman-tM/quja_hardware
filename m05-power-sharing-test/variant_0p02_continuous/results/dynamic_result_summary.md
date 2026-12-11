# M05 focused dynamic investigation – generated analysis

Profiles: constant current 0.25 → 0.75 → 1.5 → 0.75 → 0.25 A; constant power 1 → 3 → 6 → 3 → 1 W. Each segment is 50 ms. The active CP model applies the documented hypothetical limiter `I=P/max(Vbus,3.0 V)`; the original unbounded model remains in `dynamic_parameterized_reference.cir`.

`dynamic_transition_analysis.csv` contains minima/maxima per segment, last-5-ms current, and the ±1% settling result.
