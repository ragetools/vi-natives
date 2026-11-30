---
ns: VEHICLE
aliases: ["_IS_VEHICLE_TASK_FLAG_SET"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_STUCK_ON_SHORE

```c
// 0x3A8E5347150E48E1
BOOL _IS_VEHICLE_STUCK_ON_SHORE(Vehicle p0);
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
 "estimate": "VEHICLE::_IS_VEHICLE_STUCK_ON_SHORE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3b00: vehicle task 0x1CE +0x2d8 bit 0; scripts test it with wanted level 0, IS_VEHICLE_STUCK_TIMER_UP and low speed as a failure condition"
}
```
