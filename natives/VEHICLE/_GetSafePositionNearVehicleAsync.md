---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_SAFE_POSITION_NEAR_VEHICLE_ASYNC

```c
// 0xD4FDD90280068F62
Any _GET_SAFE_POSITION_NEAR_VEHICLE_ASYNC(Entity p0, int p1, BOOL p2, BOOL p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x04A85B50",
 "calls": 14,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_SAFE_POSITION_NEAR_VEHICLE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, int index, two bools, cancellation token, int (caller line number, e.g. 44026) -> System.Threading.Tasks.Task whose result is a Vector3; same async shape as GIVE_LOADOUT_TO_PED; what the position is rests on a guess"
}
```
