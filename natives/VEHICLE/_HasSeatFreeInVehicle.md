---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_SEAT_FREE_IN_VEHICLE

```c
// 0x65EB595747E04F8D
BOOL _HAS_SEAT_FREE_IN_VEHICLE(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (vehicle, bool any) -> bool: seat count from the layout (144eb3780 +8, 144db6280), true when some seat passes 143847520 and (unless the bool) is not taken (1413f8170); callers check it with DOES_VEHICLE_HAVE_DOOR 1/3 before TASK_ENTER_VEHICLE; must sort between _HAS_ROUTE_LOADED and 45D0"
}
```
