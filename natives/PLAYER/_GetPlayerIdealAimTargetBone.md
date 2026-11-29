---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_IDEAL_AIM_TARGET_BONE

```c
// 0x71A21D7AE3FF7F6C
BOOL _GET_PLAYER_IDEAL_AIM_TARGET_BONE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501260",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_IDEAL_AIM_TARGET_BONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, &int) -> bool: FUN_144516d00 local player info (FUN_144da6540) +0x10b0 weapon object +0xf80, targeting data +0x1038 through FUN_1440f73f0 gives a non-zero id; scripts compare it with -2 and switch on bone-tag-like values (0, 2656, 6884, 10710, 43312) next to GET_PED_BONE_COORDS; the sibling 0x13EB returns the entity, so the suffix sorts just before it"
}
```
