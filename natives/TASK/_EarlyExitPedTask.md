---
ns: TASK
confidence: rage.tools estimate low
---
## _EARLY_EXIT_PED_TASK

```c
// 0xBFB78EEC4A400596
void _EARLY_EXIT_PED_TASK(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BDDA0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_EARLY_EXIT_PED_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool); 1444f6f20: ped task tree +0x650/+0x660 find task 0x16e (145203960), sets flag 1 (bool) or 0x80 at +0x2f0; called with 1 next to TASK_CLEAR_LOOK_AT; sorts after DOES_TEXT_LABEL_EXIST and before the event emitters"
}
```
