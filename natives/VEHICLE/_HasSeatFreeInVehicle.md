---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_SEAT_FREE_IN_VEHICLE

```c
// 0x65EB595747E04F8D
BOOL _HAS_SEAT_FREE_IN_VEHICLE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A882A0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_HAS_SEAT_FREE_IN_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "seat count from layout (144eb3780, 144db6280), true when a seat passes 143847520 and (unless the bool) 1413f8170; scripts fall back to another seat before TASK_ENTER_VEHICLE when false"
}
```
