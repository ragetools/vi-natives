---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MIN_ENGAGE_DISTANCE

```c
// 0x3C237D14184A9CF6
void _SET_PED_MIN_ENGAGE_DISTANCE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9E90",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MIN_ENGAGE_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): melee component 0x2002a (get-or-create) +0x10d9c = float, dirty bit 0xb; values 10..50; after 0x6891 and before SET_PED_MIN_MOVE_BLEND_RATIO; the earlier estimate is kept, the distance meaning is not shown"
}
```
