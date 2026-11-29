---
ns: PED
confidence: rage.tools estimate low
---
## _SET_AI_PED_TASK_MODE

```c
// 0x2B88CDD863B13AF6
void _SET_AI_PED_TASK_MODE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8DD60",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_AI_PED_TASK_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,int 0..4): 14282f270(ped) object +0x1c8 = value (142aa4240), +0x58 |= 4 when 144da28f0; scripts set 4 while GET_SCRIPT_TASK_STATUS(ped,199) is 0/1 and 3 elsewhere; task 199 sorts just after USE_SCENARIO_POINT (0xc3) in the task enum"
}
```
