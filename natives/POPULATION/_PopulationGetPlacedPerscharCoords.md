---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_GET_PLACED_PERSCHAR_COORDS

```c
// 0xD067A1AF27B1112F
Entity _POPULATION_GET_PLACED_PERSCHAR_COORDS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD3660",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "POPULATION::_POPULATION_GET_PLACED_PERSCHAR_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&int) -> vec3: 1428662b0 reads the current slot (+0x290/+0x298 by +0x2b1) point array (+0x80 -> +0x50, stride 0xF0, position +0x50) at index word +0x194, writes an int out; story000 uses it as the second fallback position after 0x09A6 before its stored coords; same manager and lock as 0x5CC0"
}
```
