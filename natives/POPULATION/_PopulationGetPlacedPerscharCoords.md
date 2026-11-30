---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_GET_PLACED_PERSCHAR_COORDS

```c
// 0xD067A1AF27B1112F
Entity _POPULATION_GET_PLACED_PERSCHAR_COORDS(Any p0);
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
 "estimate_evidence": "slot0 (+0x298) point array (+0x80->+0x50, stride 0xF0) at index +0x194: computes a position from point +0x50 and the entity matrix; zeroes the out int; story000 fallback after 0x09A6"
}
```
