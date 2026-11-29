---
ns: WATER
confidence: rage.tools estimate low
---
## _SET_WATER_GRID_CENTRE_COORDS

```c
// 0x0FFFC09603F21411
void _SET_WATER_GRID_CENTRE_COORDS(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A952C0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "WATER::_SET_WATER_GRID_CENTRE_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vector2 in one cell) -> 144a9b290: global mode 146dc9b90 = 4 and 2D point 14a922a90; the per-update reader 140844af0 otherwise (mode 1) centres a grid on the gameplay camera director (145073c10) plus its velocity, mode 2 on an entity, and snaps the centre to a rounded step, then falls back to mode 1; discoverables passes (-2825.8, 6878.9) then calls the 0-arg 0x0FFFA; the water re"
}
```
