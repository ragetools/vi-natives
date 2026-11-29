---
ns: POPULATION
confidence: rage.tools estimate low
---
## _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD

```c
// 0xFDE11307F8943145
Vector3 _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FEE30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "POPULATION::_GET_COORDS_OF_AMBIENT_SPAWN_GROUP_FORWARD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, item, entry) -> vec3: FUN_144519d20: for a valid entry FUN_140950650(entry id), else a direction built from the item quaternion +0x40 (w +0x4C), the item forward axis; same group table as 0x86E9; COORDS_OF wording forced by order (must sort between 0x86E9 and GET_CURRENT_PLAYER_ID)"
}
```
