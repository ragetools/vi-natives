---
ns: PED
aliases: ["_SET_GAME_AIM_TARGET_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_FORCED_FACING_COORDS

```c
// 0x6A27F4C73C40C1A5
void _SET_FORCED_FACING_COORDS(Ped p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F8B0",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_FORCED_FACING_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,vector): same ped component 0x20043: finite vector to +0xca0 (dirty bit 1), then clears the entity target slots +0xcd0/+0xd30; story script calls it on PLAYER_PED_ID with a stored position."
}
```
