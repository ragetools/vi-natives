---
ns: POPULATION
aliases: ["_GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD_VECTOR

```c
// 0xFDE11307F8943145
Vector3 _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD_VECTOR(int group, int item, int entry);
```

## Parameters
* **group**:
* **item**:
* **entry**:

## Return value

## Research
```json
{
 "rva": "0x044FEE30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "FUN_144519d20 resolves group/item/entry in DAT_14a951d08 like _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_ENTRY, returns the axis built from the item quaternion +0x40; script calls both with same args and takes atan2 of x/y as heading",
 "estimate": "POPULATION::_GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, item, entry) -> vec3: FUN_144519d20: for a valid entry FUN_140950650(entry id), else a direction built from the item quaternion +0x40 (w +0x4C), the item forward axis; same group table as 0x86E9; COORDS_OF wording forced by order (must sort between 0x86E9 and GET_CURRENT_PLAYER_ID)"
}
```
