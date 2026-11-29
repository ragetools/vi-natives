---
ns: PED
confidence: rage.tools estimate low
---
## _ARE_PEDS_VISIBLE_TO_EACH_OTHER

```c
// 0xEB9DFBFC193F747E
BOOL _ARE_PEDS_VISIBLE_TO_EACH_OTHER(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC6BD0",
 "calls": 17,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_ARE_PEDS_VISIBLE_TO_EACH_OTHER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity) -> bool: FUN_142145dd0: ped component FUN_144f20050, entry for the entity (FUN_144ffa120), FUN_144fd5390(entry +0x50); used beside IS_PED_IN_COMBAT; one-directional, so the name is a placeholder; after 0xAB78, before _ATTACH_VOLUME_TO_ENTITY"
}
```
