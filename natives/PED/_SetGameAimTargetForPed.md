---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GAME_AIM_TARGET_FOR_PED

```c
// 0x6A27F4C73C40C1A5
void _SET_GAME_AIM_TARGET_FOR_PED(Entity p0, Vector3 p1);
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
 "estimate": "PED::_SET_GAME_AIM_TARGET_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vector) -> sports component 0x20043 142db04d0: vector +0xca0 (flag bit 1) and flag bit 3 = 1; story scripts call it on PLAYER_PED_ID with a stored position, and 0x1782 clears the object slot nearby; words guessed"
}
```
