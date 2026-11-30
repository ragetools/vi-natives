---
ns: MISC
aliases: ["_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_0"]
confidence: rage.tools estimate low
---
## _SET_DENSITY_SCALE_5

```c
// 0x68EF9B06B8871B09
void _SET_DENSITY_SCALE_5(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6540",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DENSITY_SCALE_5",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to 0..1 into multiplier table 0x149274020 slot 0 (+0x00); worldevents sets it under event flag 0x100."
}
```
