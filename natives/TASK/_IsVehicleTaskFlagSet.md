---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_VEHICLE_TASK_FLAG_SET

```c
// 0x3A8E5347150E48E1
BOOL _IS_VEHICLE_TASK_FLAG_SET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0D20",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_VEHICLE_TASK_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3b00(vehicle): vehicle task 0x1ce (wave3 _TASK_VEHICLE_IS_RUNNING_TASK tests its presence) +0x2d8 bit 0; scripts test it with wanted level 0 and IS_VEHICLE_STUCK_TIMER_UP, and with 0xB574"
}
```
