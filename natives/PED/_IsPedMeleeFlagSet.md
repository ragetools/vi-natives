---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_MELEE_FLAG_SET

```c
// 0x103436A0113B31BA
BOOL _IS_PED_MELEE_FLAG_SET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD1120",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_MELEE_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, index) -> component FUN_144eda700 bitset +0x628, bit index; script passes 18 in a grapple fight; sorts between IS_PED_MALE and IS_PED_MODEL"
}
```
