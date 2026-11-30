---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_TRACKED_TARGET_MATCH_ENTITY

```c
// 0xE69C8C59E50E965F
BOOL _DOES_TRACKED_TARGET_MATCH_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC9910",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_DOES_TRACKED_TARGET_MATCH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "ped targeting comp FUN_144f20050, finds entity's entry via the function CAN_PED_SEE_PED_CACHED uses, true when entry byte +0x204 == 1; scripts call with ped/player pairs beside CAN_PED_SEE_PED_CACHED"
}
```
