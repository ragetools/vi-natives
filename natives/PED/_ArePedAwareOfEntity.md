---
ns: PED
aliases: ["_ARE_PEDS_VISIBLE_TO_EACH_OTHER"]
confidence: rage.tools exe-ghidra-consensus
---
## _ARE_PED_AWARE_OF_ENTITY

```c
// 0xEB9DFBFC193F747E
BOOL _ARE_PED_AWARE_OF_ENTITY(Ped p0, Entity p1);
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
 "evidence": "ped perception component 144f20050 -> target entry for the entity (as CAN_PED_SEE_PED_CACHED), true when its +0x50 timestamp is within a global threshold; used beside _CAN_PED_HEAR_TARGET_PED, _CAN_PED_SEE_TARGET_ENTITY | blind second reading: _ARE_PED_IN_SIGHT_OF_ENTITY"
}
```
