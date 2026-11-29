---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_IDLE_IN_FOLLOW_TASK

```c
// 0x1232269F0A2039BD
BOOL _IS_IDLE_IN_FOLLOW_TASK(Entity p0);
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
 "estimate_evidence": "confidence:low: FUN_1444f46f0(ped): FUN_145203960(tree +0x650, +0x660, task 0xDD, 1) (the follow-and-converse task wave3 saw at 0x7615), state ((+0xd0 << 7) >> 25) - 10 < 3, i.e. state 10..12; scripts then test the ped within 16 m of the player; the state's meaning is guessed"
}
```
