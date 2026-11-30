---
ns: MISC
aliases: ["_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_4"]
confidence: rage.tools estimate low
---
## _SET_DENSITY_SCALE_3

```c
// 0x281F2AEA2300C516
void _SET_DENSITY_SCALE_3(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD64A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DENSITY_SCALE_3",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to 0..1 into multiplier table 0x149274020 slot 4 (+0x10); worldevents sets it with slots 3 and 5 under event flag 0x800."
}
```
