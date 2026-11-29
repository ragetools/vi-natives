---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_NUM_ACTIVE_VEHICLE_COUNTER

```c
// 0x5480F51BCA4DD119
int _GET_NUM_ACTIVE_VEHICLE_COUNTER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84C90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_NUM_ACTIVE_VEHICLE_COUNTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> component 145056860 int +0xE4, 0 when none; last before _GET_NUM_AVAILABLE_VEHICLE_SEATS"
}
```
