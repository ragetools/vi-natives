---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_VEHICLE_STATE_COUNTER

```c
// 0x4DE55F6043573D55
void _CLEAR_VEHICLE_STATE_COUNTER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7FDA0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_VEHICLE_STATE_COUNTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool): component 14502b780 +0x244 = 0, and when the bool is set 141b5d690(vehicle, 1, 0, 0); after CLEAR_VEHICLE_ROUTE_HISTORY; meaning guessed"
}
```
