---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _FIND_AMBIENT_SPAWN_GROUP_AT_COORDS

```c
// 0xE8A7CD184204D724
int _FIND_AMBIENT_SPAWN_GROUP_AT_COORDS(Vector3 coords, BOOL flag);
```

## Parameters
* **coords**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x044FE800",
 "calls": 394,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(coords, bool) -> group index or -1: narrows DAT_14a951d08 records to y +-300 (FUN_1454adb30) and tests each record's volume (FUN_145206b00); result feeds 0xA3C8, 0xC049, 0x8C2C and _CLEAR/_FIND_AMBIENT_SPAWN_GROUP_ENTRY",
 "estimate": "POPULATION::_FIND_AMBIENT_SPAWN_GROUP_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec, bool ignoreZ) -> index: FUN_145206a40 narrows DAT_14a951d08 (0x130-byte records sorted by Y extent, freed by FUN_1430f7b10) to +-300 of y, tests each record's oriented box (+0x40 basis, +0x70 centre, +0xA0 extents; bool takes z from +0x78) and returns +0xB8 or -1. Second pass: the packet bounds BREAK_ENTITY_GLASS / SET_AIR_DRAG_MULTIPLIER_FOR_PLAYERS_VEHICLE break order (ENAB"
}
```
