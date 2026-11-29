---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_AMBIENT_SPAWN_GROUP_ENABLED

```c
// 0xC049EED3DA515380
void _SET_AMBIENT_SPAWN_GROUP_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045060B0",
 "calls": 248,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group index, bool): FUN_1411207d0 toggles +0xED of DAT_14a951d08[index]; disabling despawns every child's entries (FUN_140470d50 -> FUN_140572990) and clears the current-record pointers DAT_147f0ad28/30; renamed from SET_MAP_* to keep the family's noun and to sort before SET_DRIVE_ARTICULATED_JOINT (0x40BA); noun unsettled"
}
```
