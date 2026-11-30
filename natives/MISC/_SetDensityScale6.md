---
ns: MISC
aliases: ["_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_2"]
confidence: rage.tools estimate low
---
## _SET_DENSITY_SCALE_6

```c
// 0x99493085D9FE3483
void _SET_DENSITY_SCALE_6(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6590",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DENSITY_SCALE_6",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to 0..1 into multiplier table 0x149274020 slot 2 (+0x08); worldevents sets it under event flag 0x200."
}
```
