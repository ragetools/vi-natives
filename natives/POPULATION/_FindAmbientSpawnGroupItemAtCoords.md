---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _FIND_AMBIENT_SPAWN_GROUP_ITEM_AT_COORDS

```c
// 0xA3C873D702F76FFD
int _FIND_AMBIENT_SPAWN_GROUP_ITEM_AT_COORDS(Vector3 coords, int group);
```

## Parameters
* **coords**:
* **group**:

## Return value

## Research
```json
{
 "rva": "0x044FE8E0",
 "calls": 286,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(coords, group) -> item index or -1: DAT_14a951d08[group] children tested by vfunc +0x58 (FUN_14126ceb0); always fed 0xE8A7's group; result goes to _FIND_AMBIENT_SPAWN_GROUP_ENTRY_AT_COORDS, 0x9A55 and 0xD4FA",
 "estimate": "POPULATION::_FIND_AMBIENT_SPAWN_GROUP_ITEM_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec, group index) -> child index or -1 (FUN_145e53fe0 on DAT_14a951d08[group]); always fed 0xE8A7's result; same bracket ENABLE_AMBIENT_ROAD_POPULATION..GET_CGOFFSET; noun kept from 0xE8A7, unsettled"
}
```
