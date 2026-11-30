---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_STUCK

```c
// 0x0F6BB7512E461A16
int _GET_IS_VEHICLE_STUCK(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83BA0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_STUCK",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: writes 0 to the result and reads no argument. One script calls it on a vehicle before IS_PED_IN_VEHICLE checks; name from position only (last before GET_IS_WAYPOINT_RECORDING_LOADED)."
}
```
