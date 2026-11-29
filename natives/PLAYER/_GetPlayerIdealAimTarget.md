---
ns: PLAYER
aliases: ["_GET_PLAYER_FREE_AIM_CLOSEST_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_IDEAL_AIM_TARGET

```c
// 0x13EB5E998516C3BA
BOOL _GET_PLAYER_IDEAL_AIM_TARGET(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045012C0",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_IDEAL_AIM_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, &entity) -> bool: local player ped component +0x10B0 weapon object +0xF80 of type 2..4 -> FUN_1402a6520(weapon, out, 2) = FUN_14512aea0 weapon target entity (fallback FUN_140445690), true; old guess _GET_PLAYER_FREE_AIM_CLOSEST_ENTITY breaks order, so this must sort after 0x0CDE's name and below GET_PLAYER_INDEX"
}
```
