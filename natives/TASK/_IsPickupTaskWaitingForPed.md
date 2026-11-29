---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_PICKUP_TASK_WAITING_FOR_PED

```c
// 0xE78CFDF3E21262AF
BOOL _IS_PICKUP_TASK_WAITING_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A894D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_PICKUP_TASK_WAITING_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> vehicle task component 144fe39f0 +0x78 tree, task 0x1dd (thunk 144f3ea40), its target id +0xd0 checked by 144a19da0 (entity type 0x140000 with task 0x22c in its own tree); the script starts a timer while true and after 20 s calls 0xBC9EDC58F7E8F587, which sets flag 0x100 on the same task 0x1dd; task names unresolved, words guessed"
}
```
