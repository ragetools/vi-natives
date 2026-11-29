---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_PLACE_PERSCHAR_AT_COORDS_FACING

```c
// 0xBAC8226ED3D4F272
BOOL _POPULATION_PLACE_PERSCHAR_AT_COORDS_FACING(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD3810",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "POPULATION::_POPULATION_PLACE_PERSCHAR_AT_COORDS_FACING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&{vec3 pos, vec3 ref}) -> bool: 144be5e10 -> 142865520(pos, ref): looks up the nearest point cell (142865640, hash buckets +0x2d0/+0x2d8, point vec +0x50 / float +0x60) for the slot and stores it, ref picks the second slot; story000 passes {stored coords, player coords}; X_SUFFIX sorts before 0x37CC"
}
```
