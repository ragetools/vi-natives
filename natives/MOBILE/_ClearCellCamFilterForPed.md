---
ns: MOBILE
aliases: ["_CELL_CAM_DEACTIVATE_FOR_PED"]
confidence: rage.tools estimate low
---
## _CLEAR_CELL_CAM_FILTER_FOR_PED

```c
// 0x9969DAA0EF7B46F3
void _CLEAR_CELL_CAM_FILTER_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C12780",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MOBILE::_CLEAR_CELL_CAM_FILTER_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> 144c22c20: writes 0 into the ped blackboard (144e6ea40+0x40) under key DAT_1476139b8 beside the phone filter array 1476139c0; gamemodes calls it when the selected list entry is 0, else 0x7657(ped, entry.f_4)."
}
```
