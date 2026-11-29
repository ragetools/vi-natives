---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_SET_PERSCHAR_DENSITY

```c
// 0x710D79102609B4E2
void _POPULATION_SET_PERSCHAR_DENSITY(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3910",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "POPULATION::_POPULATION_SET_PERSCHAR_DENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> 144be5db0 clamps to [0, 1.0] and writes DAT_14a4b9c50 +0x138 (14592e9b0); worldevents passes the density level for flag 0x1000 (beside SET_RANDOM_BOATS/TRAINS and the category multipliers), 0x99A94129 passes 0 for a set of event hashes; reset by 0xC5F5"
}
```
