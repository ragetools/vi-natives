---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_PAIRED_WITH_ENTITY

```c
// 0xBF558117C8A3D062
BOOL _IS_PED_PAIRED_WITH_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF5DB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_PAIRED_WITH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: true when FUN_145453850 finds a record in pool DAT_14aa552d8 for the ped; 9272 returns that record's entity; sorts above _IS_PED_OPERATING_VEHICLE in the same run"
}
```
