---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_USING_VEHICLE

```c
// 0x98D2B14C164B654D
BOOL _IS_PED_USING_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF6570",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_USING_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 142146410: (ped, bool) true -> 145283050, false -> 145282ed0: vehicle the ped is in (144de6230, type 2) with model flag +0x40a bit 4 (144fc6490); purpose unclear"
}
```
