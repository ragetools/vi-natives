---
ns: TASK
aliases: ["_TASK_KNOCKED_OUT_SET_TUNING"]
confidence: rage.tools estimate low
---
## _TASK_KNOCKED_OUT_SET_COOLDOWN

```c
// 0x3CE6C12574E0209C
void _TASK_KNOCKED_OUT_SET_COOLDOWN(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C6F50",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_TASK_KNOCKED_OUT_SET_COOLDOWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float) -> FUN_1444e32d0: ped component slot 0x40 (FUN_144ef6280) float +0x134; scripts call it beside 0x1E90 with 0, 2.0f or 100000.0f; must sort before 0x1E90 (_SET_DURATION), so not RDR2 _TASK_KNOCKED_OUT_SET_TUNING"
}
```
