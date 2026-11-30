---
ns: MISC
aliases: ["_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_3"]
confidence: rage.tools estimate low
---
## _SET_DENSITY_SCALE_4

```c
// 0x2FA6155207FE6D2E
void _SET_DENSITY_SCALE_4(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD64F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DENSITY_SCALE_4",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to 0..1 into multiplier table 0x149274020 slot 3 (+0x0C); worldevents sets it with slots 4 and 5 under event flag 0x800."
}
```
