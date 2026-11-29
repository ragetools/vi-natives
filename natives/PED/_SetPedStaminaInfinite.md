---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_STAMINA_INFINITE

```c
// 0x220270C5B0DFC3A8
void _SET_PED_STAMINA_INFINITE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA730",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_STAMINA_INFINITE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): component FUN_144da6540 +0x1009 bit4 = !b; scripts set it beside _SET_STAMINA_RECHARGE_MULTIPLIER and SET_PED_MAX_MOVE_BLEND_RATIO; must sort after 0x98BD and before SET_PED_SWEAT; meaning guessed"
}
```
