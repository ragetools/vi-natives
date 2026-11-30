---
ns: TASK
confidence: rage.tools estimate low
---
## _CLEAR_SPECIFIC_PED_TASK

```c
// 0x8D9A217ED906DA86
void _CLEAR_SPECIFIC_PED_TASK(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD760",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_CLEAR_SPECIFIC_PED_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "if ped component flag +0x11 & 8, finds task type 0x156 in the task tree +0x650 and aborts it (140481d80); called with _CLEAR_PED_TASKS_ADVANCED, CLEAR_PED_SECONDARY_TASK and event tracker flushes"
}
```
