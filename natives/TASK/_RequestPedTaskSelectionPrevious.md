---
ns: TASK
aliases: ["_UPDATE_PED_SELECTOR_PREVIOUS"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_TASK_SELECTION_PREVIOUS

```c
// 0x024B350665F335D4
BOOL _REQUEST_PED_TASK_SELECTION_PREVIOUS(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C17E40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_REQUEST_PED_TASK_SELECTION_PREVIOUS",
 "estimate_confidence": "low",
 "estimate_evidence": "Task 0x1CD: 14308fe60(task, 0) sets request bit 2 when list A has >= 2 entries; gamemodes calls it on input 0x44958A39 (the opposite of 0x6ACB's) then rereads the selection"
}
```
