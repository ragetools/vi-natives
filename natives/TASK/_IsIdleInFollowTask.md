---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_IDLE_IN_FOLLOW_TASK

```c
// 0x1232269F0A2039BD
BOOL _IS_IDLE_IN_FOLLOW_TASK(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFF50",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_IDLE_IN_FOLLOW_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f46f0: ped intelligence trees +0x650/+0x660 hold task 0xDD; true when its state ((+0xd0<<7)>>25) is 10..12; scripts then measure the ped's distance to the player"
}
```
