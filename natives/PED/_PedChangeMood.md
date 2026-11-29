---
ns: PED
confidence: rage.tools estimate low
---
## _PED_CHANGE_MOOD

```c
// 0x302FF9A2AA99315B
void _PED_CHANGE_MOOD(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD2EC0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PED_CHANGE_MOOD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> when FUN_144e52860(ped) is true, FUN_140dd3320(ped, value, 0); scripts pass 15, 23, 55, 69 near _ADD_FLEE_TARGET_COORDS and _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET; noun is a guess"
}
```
