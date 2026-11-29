---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_ENTER_NEAREST_VEHICLE

```c
// 0x9FB305D8317CB29F
BOOL _TASK_ENTER_NEAREST_VEHICLE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF9F70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "TASK::_TASK_ENTER_NEAREST_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (params struct: ped, vehicle, ...) -> bool: without a vehicle it finds one near the ped (14285d780); requires model flag +0x40a bit4 or +0x41a bit6 (as 3EFE); builds a task from pool DAT_14ab56668 and gives it with script task number 0xa5 (FUN_141a5f680), far from ENTER_ (TASK_ENTER_TRANSPORT is 0x30); sorts TASK_ENTER_COVER < x < TASK_ENTER_TRANSPORT"
}
```
