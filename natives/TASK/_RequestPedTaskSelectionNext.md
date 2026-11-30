---
ns: TASK
aliases: ["_UPDATE_PED_SELECTOR_NEXT"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_TASK_SELECTION_NEXT

```c
// 0x6ACBD6952CABDC9E
BOOL _REQUEST_PED_TASK_SELECTION_NEXT(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C17D60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_REQUEST_PED_TASK_SELECTION_NEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "Same task 0x1CD: 14308fe60(task, 1) sets request bit 1 when list A has >= 2 entries; gamemodes calls it on input 0x6136D07B then rereads index 0x94DE; mirror of 0x024B"
}
```
