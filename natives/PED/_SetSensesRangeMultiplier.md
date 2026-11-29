---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SENSES_RANGE_MULTIPLIER

```c
// 0x44BEF7812CAA1D0E
BOOL _SET_SENSES_RANGE_MULTIPLIER(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDB6E0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SET_SENSES_RANGE_MULTIPLIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float)->bool: FUN_144bdf510: when value <= DAT_14a9b3fc8, ped component FUN_144fa1860 +0x1574 and +0x1578 = value, returns true; values 3.0 (most), 1, 0.5, 0.1 beside config flags, SET_PED_FLEE_ATTRIBUTES and _SUPPRESS_PED_EVENT_TYPE; sorts in the SET_SC..SET_ST run before _SET_STAMINA_*; noun is a guess"
}
```
