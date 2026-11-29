---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_PLACE_PERSCHAR_AT_COORDS

```c
// 0x37CC393D1535153C
BOOL _POPULATION_PLACE_PERSCHAR_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD3870",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "POPULATION::_POPULATION_PLACE_PERSCHAR_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec3) -> bool: 144be5de0 -> 142865520(pos, zero) (same core as 0xBAC8 without the reference position); story000 calls it instead of 0xBAC8 when its flag 0x1000 is set"
}
```
