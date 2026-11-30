---
ns: MISC
aliases: ["_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_THIS_FRAME"]
confidence: rage.tools estimate low
---
## _SET_DENSITY_SCALE_2

```c
// 0x4B7555797DC86C67
void _SET_DENSITY_SCALE_2(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6450",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DENSITY_SCALE_2",
 "estimate_confidence": "low",
 "estimate_evidence": "Clamps the float to 0..1 into multiplier table 0x149274020 slot 6 (+0x18); clubheli/clubvideo/moneyescort set 0 during an activity and 1.0 on cleanup. Category meaning unknown."
}
```
