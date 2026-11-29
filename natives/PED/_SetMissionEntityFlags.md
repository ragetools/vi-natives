---
ns: PED
aliases: ["_SET_PED_LAW_BEHAVIOUR"]
confidence: rage.tools estimate low
---
## _SET_MISSION_ENTITY_FLAGS

```c
// 0x0E8BD0B87E6522A1
void _SET_MISSION_ENTITY_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90CC0",
 "calls": 33,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_MISSION_ENTITY_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flags): FUN_143e95f80 -> FUN_145812650 ORs the flags into +0x3c of component FUN_140bb8540(+0x9c) (bit 0 also updates via FUN_144edb7b0), then FUN_1407a9710(component FUN_144e59150, 0x80, ...); scripts pass 2 beside SET_PED_RELATIONSHIP_GROUP_HASH and combat / flee attributes; before SET_MISSION_FLAG"
}
```
