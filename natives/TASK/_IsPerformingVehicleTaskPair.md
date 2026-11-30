---
ns: TASK
aliases: ["_IS_PICKUP_TASK_WAITING_FOR_PED"]
confidence: rage.tools estimate low
---
## _IS_PERFORMING_VEHICLE_TASK_PAIR

```c
// 0xE78CFDF3E21262AF
BOOL _IS_PERFORMING_VEHICLE_TASK_PAIR(Vehicle p0);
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
 "estimate": "TASK::_IS_PERFORMING_VEHICLE_TASK_PAIR",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle task component 144fe39f0 +0x78 tree: finds task 0x1dd, reads its target id +0xd0 and requires entity type 0x140000 whose own tree holds task 0x22c. One story call site; only the task/target shape is known."
}
```
