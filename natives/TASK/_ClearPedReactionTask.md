---
ns: TASK
confidence: rage.tools estimate low
---
## _CLEAR_PED_REACTION_TASK

```c
// 0xE4F44DDCE5829C34
void _CLEAR_PED_REACTION_TASK(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD470",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_CLEAR_PED_REACTION_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "ped task manager +0x650: if the event-response slot holds task type 0x192, aborts it with priority 3 (141121d40, shared with CLEAR_PED_SECONDARY_TASK); scripts call it around decision maker overrides and before TASK_REACT"
}
```
