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
 "estimate_evidence": "confidence:low: (ped, entity) -> bool: ped comp FUN_144f20050, FUN_144ffa120(comp, entity) finds the entity's entry, true when byte +0x204 == 1; called with the player and a mission entity; sorts after _DOES_THREAD_OWN_PERSCHAR, before ENABLE_CONTROL_ACTION"
}
```
