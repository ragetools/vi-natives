---
ns: MISC
aliases: ["_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_5"]
confidence: rage.tools estimate low
---
## _SET_DENSITY_SCALE_1

```c
// 0xF9FD66AF8509B6C3
void _SET_DENSITY_SCALE_1(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6400",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DENSITY_SCALE_1",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to 0..1 (negative -> 0) into the 7-entry population multiplier table 0x149274020 slot 5 (+0x14); worldevents sets it with slots 3 and 4 under event flag 0x800. Category meaning unknown."
}
```
