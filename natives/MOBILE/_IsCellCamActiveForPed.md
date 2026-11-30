---
ns: MOBILE
confidence: rage.tools estimate low
---
## _IS_CELL_CAM_ACTIVE_FOR_PED

```c
// 0xE2EB7E2EB1B8BA6C
BOOL _IS_CELL_CAM_ACTIVE_FOR_PED(Ped p0);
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
 "estimate_evidence": "Ped -> task tree +0x650 lookup of engine task 0x1cd (144f3ea40) != 0; gamemodes calls 0x63F2 (quit that task) on PLAYER_PED_ID when true; noun is a guess."
}
```
