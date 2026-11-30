---
ns: PED
confidence: rage.tools estimate low
---
## _SET_MAX_GAME_POWER_FOR_PED

```c
// 0x13F607AA1635F0E1
void _SET_MAX_GAME_POWER_FOR_PED(Ped p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A904F0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_MAX_GAME_POWER_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, float) -> ped sports component (14282f270, shared with _SET_SPORTS_PED_FLAG) +0xcb8 = value; called with 0.1 when the ped is the player; quantity guessed"
}
```
