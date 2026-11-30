---
ns: POPULATION
aliases: ["_SET_AMBIENT_SPAWN_GROUP_ENABLED"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_AMBIENT_SPAWN_GROUP_ACTIVE

```c
// 0xC049EED3DA515380
void _SET_AMBIENT_SPAWN_GROUP_ACTIVE(int group, BOOL toggle);
```

## Parameters
* **group**:
* **toggle**:

## Research
```json
{
 "rva": "0x045060B0",
 "calls": 248,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(group, bool): toggles +0xED of spawn group 0x14a951d08[group]; off despawns every entry and clears the current-group pointers, on repopulates; tracks changed groups; scripts get the group from 0xE8A7 at coords",
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group index, bool): FUN_1411207d0 toggles +0xED of DAT_14a951d08[index]; disabling despawns every child's entries (FUN_140470d50 -> FUN_140572990) and clears the current-record pointers DAT_147f0ad28/30; renamed from SET_MAP_* to keep the family's noun and to sort before SET_DRIVE_ARTICULATED_JOINT (0x40BA); noun unsettled"
}
```
