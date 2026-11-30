---
ns: PED
aliases: ["_SET_PED_LIMB_HEALTH"]
confidence: rage.tools estimate low
---
## _SET_PED_MAX_HEALTH_SEGMENT

```c
// 0x438EF01B6A17C8D7
void _SET_PED_MAX_HEALTH_SEGMENT(Ped p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD97A0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MAX_HEALTH_SEGMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,float,type): FUN_144be0c40 finds entry type in the incapacitation component's health set (+0x20 -> +0x68, shared with SET_PED_MAX_HEALTH) and sets its value, refreshing totals and firing change callbacks; scripts pass (ped, N, 3) right before SET_PED_MAX_HEALTH(ped, N)."
}
```
