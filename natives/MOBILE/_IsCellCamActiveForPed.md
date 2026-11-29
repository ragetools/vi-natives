---
ns: MOBILE
confidence: rage.tools estimate low
---
## _IS_CELL_CAM_ACTIVE_FOR_PED

```c
// 0xE2EB7E2EB1B8BA6C
BOOL _IS_CELL_CAM_ACTIVE_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C14130",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MOBILE::_IS_CELL_CAM_ACTIVE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c1ea20: engine task 0x1cd in the task tree +0x650 (1411bc470); gamemodes calls 0x63F2 (quit that task) when true; the task the 0x19A0 counters read; before IS_COMMERCE_DATA_FETCH_IN_PROGRESS"
}
```
