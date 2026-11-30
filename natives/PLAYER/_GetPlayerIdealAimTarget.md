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
 "estimate_evidence": "local player weapon object +0xF80 of type 2..4 -> FUN_1402a6520(weapon,out,2) writes the weapon's target entity (FUN_14512aea0); scripts compare it to a tagged ped while aiming, next to GET_ENTITY_PLAYER_IS_FREE_AIMING_AT"
}
```
