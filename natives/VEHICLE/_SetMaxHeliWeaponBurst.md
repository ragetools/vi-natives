---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_MAX_HELI_WEAPON_BURST

```c
// 0x1B34698A7F7E8794
void _SET_MAX_HELI_WEAPON_BURST(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90550",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_MAX_HELI_WEAPON_BURST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int) -> only when vehicle type byte +0xFA == 1 (a heli in every caller), component 0x13 +0x22c = int; values 10/0/5/20 beside TASK_HELI_MISSION, TASK_VEHICLE_AIM_AT_PED, SET_CURRENT_PED_VEHICLE_WEAPON; meaning guessed; must sort below 0x6B5AE56CDDA2D72A"
}
```
