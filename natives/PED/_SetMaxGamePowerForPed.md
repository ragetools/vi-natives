---
ns: PED
confidence: rage.tools estimate low
---
## _SET_MAX_GAME_POWER_FOR_PED

```c
// 0x13F607AA1635F0E1
void _SET_MAX_GAME_POWER_FOR_PED(Entity p0, float p1);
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
 "estimate_evidence": "confidence:low: (ped, float) -> sports component 0x20043 (14282f270) +0xcb8 = value (next to 0x2190's +0xcb0); calls with 0.1 and 0; between 0x8534 and _SET_MAX_HELI_WEAPON_BURST; quantity guessed"
}
```
