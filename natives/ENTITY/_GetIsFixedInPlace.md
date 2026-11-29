---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_FIXED_IN_PLACE

```c
// 0x57979A4864FDF531
BOOL _GET_IS_FIXED_IN_PLACE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B370",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_FIXED_IN_PLACE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity) -> 144f662d0: entity +0x37 bit 0, or 144ef4040 (ped comp 144e59150 +0x10 bit 1, vehicle comp 144db6340 +0x6a0 bit 2, object comp 1450449c0), or object comp 1450449c0 +0x14 bit 0; the one caller returns early when true for a carry-type-1 entity; the meaning of the flags is a guess"
}
```
