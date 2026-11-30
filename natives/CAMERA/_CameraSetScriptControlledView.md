---
ns: CAMERA
aliases: ["_CAP_PED_POPULATION_BUDGET"]
confidence: rage.tools estimate low
---
## _CAMERA_SET_SCRIPT_CONTROLLED_VIEW

```c
// 0x4A6B5CCCEFA7811A
void _CAMERA_SET_SCRIPT_CONTROLLED_VIEW(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCDCE0",
 "calls": 62,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_CAMERA_SET_SCRIPT_CONTROLLED_VIEW",
 "estimate_confidence": "low",
 "estimate_evidence": "143ceab60: true sets +0xa8 = 0 and +0xec = 1 on the 0x2b95ea5e system (also used by SET_FAR_DRAW_VEHICLES); false restores +0xa8 = -1 and clears +0xec. Scripts set it on first-person or cutscene camera starts and clear it after."
}
```
