---
ns: VEHICLE
aliases: ["_IS_VEHICLE_TASK_BLOCKED"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_STOPPED_AND_BLOCKED

```c
// 0x684CDB00D4E6FA8F
BOOL _IS_VEHICLE_STOPPED_AND_BLOCKED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0CC0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_STOPPED_AND_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3b90: driver AI +0x1320 state check, else active vehicle task +0x334 bit 0, else its sub-object +0x298 > 2; scripts then TASK_VEHICLE_DRIVE_WANDER or abort a GPS leg"
}
```
