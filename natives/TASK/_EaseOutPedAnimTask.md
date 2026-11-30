---
ns: TASK
aliases: ["_EARLY_EXIT_PED_TASK"]
confidence: rage.tools estimate low
---
## _EASE_OUT_PED_ANIM_TASK

```c
// 0xBFB78EEC4A400596
void _EASE_OUT_PED_ANIM_TASK(Ped p0, BOOL p1);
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
 "estimate": "TASK::_EASE_OUT_PED_ANIM_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "finds task type 0x16e in the ped task trees +0x650/+0x660 (helper shared with STOP_ANIM_TASK) and sets end flag 1 (bool) or 0x80 at +0x2f0; scripts call (ped,1) next to TASK_CLEAR_LOOK_AT"
}
```
