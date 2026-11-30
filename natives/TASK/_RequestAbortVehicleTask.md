---
ns: TASK
aliases: ["_REQUEST_TASK_COMPLETION_FOR_VEHICLE"]
confidence: rage.tools estimate low
---
## _REQUEST_ABORT_VEHICLE_TASK

```c
// 0xBC9EDC58F7E8F587
void _REQUEST_ABORT_VEHICLE_TASK(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D570",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_REQUEST_ABORT_VEHICLE_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle) vehicle task component 144fe39f0 +0x78, finds task 0x1dd and sets bit 0x100 of its +0x320 flags once; story000 calls it after a 7 s / 20 s timer has run out"
}
```
