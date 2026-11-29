---
ns: PED
confidence: rage.tools estimate low
---
## _IS_TARGET_PERCEIVED_BY_PED

```c
// 0x36BEC24606253710
BOOL _IS_TARGET_PERCEIVED_BY_PED(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BD2490",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_TARGET_PERCEIVED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int, mode mask) -> component FUN_144fc0590 (as 0xD9B76CBFB7A7D4EB) queries FUN_1401141c0 for modes 0/1/2 by mask bits; true if any returns 0; script passes 7"
}
```
