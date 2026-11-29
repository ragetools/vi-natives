---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_SPECIAL_ABILITY_PARAMS

```c
// 0xF6D6BFE6D03EA251
void _SET_PLAYER_SPECIAL_ABILITY_PARAMS(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045083B0",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_SPECIAL_ABILITY_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, slot, struct*) -> FUN_144510330: same slot array as 0x74C5 (+0x70 + slot*8), then FUN_14282fe10(obj, struct); struct {2.8, 0.125, -1.0} or {0, -1, -1} for slot 0 on PLAYER_PED_ID beside _MODIFY_INFINITE_TRAIL_VISION; field meanings unknown; sorts after 0x74C5"
}
```
