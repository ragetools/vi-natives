---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _REQUEST_POPULATE_AMBIENT_SPAWN_GROUP

```c
// 0xD19125F05C349A7D
void _REQUEST_POPULATE_AMBIENT_SPAWN_GROUP(int group);
```

## Parameters
* **group**:

## Research
```json
{
 "rva": "0x04505960",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(group index): bounds-checks against the spawn group array 0x14a951d08 and calls the populate routine with radius (range+25)^2; scripts get the group from 0xE8A7 at coords, set density 0x3EE8, then call it before INSTANTLY_FILL_VEHICLE_POPULATION",
 "estimate": "POPULATION::_REQUEST_POPULATE_AMBIENT_SPAWN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (spawn group index): FUN_1445130a0 bounds-checks the index against DAT_14a951d10 and calls FUN_1430fcef0 on DAT_14a951d08[idx] (the groups _FIND_AMBIENT_SPAWN_GROUP_AT_COORDS returns), which computes a squared radius and calls FUN_140470b80(group,0,DAT_14a951c98,DAT_14a951c9c,r2,1); scripts call it after 0x3EE8(idx, 0.1); what the update does is a guess; between _REQUEST_INTERACTIO"
}
```
