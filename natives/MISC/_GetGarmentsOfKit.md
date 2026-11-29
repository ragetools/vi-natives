---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_GARMENTS_OF_KIT

```c
// 0xE7622B4886266059
BOOL _GET_GARMENTS_OF_KIT(Any p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85850",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_GARMENTS_OF_KIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (packed kit reference cell, &out, &outArray) -> bool: kit lookup 140065fb0 then 143e49490/142778000 fill the outputs; callers loop over the array; the noun is a guess inside GET_GAME_TIMER..GET_GROUND_Z_AND_MATERIAL_FOR_3D_COORD"
}
```
