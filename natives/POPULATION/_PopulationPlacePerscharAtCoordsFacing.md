---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_PLACE_PERSCHAR_AT_COORDS_FACING

```c
// 0xBAC8226ED3D4F272
BOOL _POPULATION_PLACE_PERSCHAR_AT_COORDS_FACING(Any p0);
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
 "estimate_evidence": "struct {vec3 pos, vec3 ref} -> 142865520(pos, ref): finds nearest point for slot 0 (142865640) and slot 1 for ref, sets +0x2b3; story000 passes target pos and player coords"
}
```
