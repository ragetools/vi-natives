---
ns: POPULATION
confidence: rage.tools estimate low
---
## _FIND_AMBIENT_SPAWN_GROUP_ITEM_AT_COORDS

```c
// 0xA3C873D702F76FFD
int _FIND_AMBIENT_SPAWN_GROUP_ITEM_AT_COORDS(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FE8E0",
 "calls": 286,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "POPULATION::_FIND_AMBIENT_SPAWN_GROUP_ITEM_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec, group index) -> child index or -1 (FUN_145e53fe0 on DAT_14a951d08[group]); always fed 0xE8A7's result; same bracket ENABLE_AMBIENT_ROAD_POPULATION..GET_CGOFFSET; noun kept from 0xE8A7, unsettled"
}
```
