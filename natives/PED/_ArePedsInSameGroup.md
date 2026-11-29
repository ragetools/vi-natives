---
ns: PED
confidence: rage.tools estimate low
---
## _ARE_PEDS_IN_SAME_GROUP

```c
// 0xAB7822DC01A10F2D
BOOL _ARE_PEDS_IN_SAME_GROUP(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC6B20",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_ARE_PEDS_IN_SAME_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ped) -> bool: FUN_1452e3590: component FUN_145226dc0 of both, true when int +0x680 is equal and nonzero (FUN_1439a4d80); GET_PED_GROUP_INDEX uses another component, so the group kind is open; scripts call join helpers when it is false; after 0x6C11"
}
```
