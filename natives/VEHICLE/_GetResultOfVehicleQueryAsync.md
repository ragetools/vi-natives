---
ns: VEHICLE
aliases: ["_GET_SAFE_POSITION_NEAR_VEHICLE_ASYNC"]
confidence: rage.tools estimate low
---
## _GET_RESULT_OF_VEHICLE_QUERY_ASYNC

```c
// 0xD4FDD90280068F62
Any _GET_RESULT_OF_VEHICLE_QUERY_ASYNC(Vehicle p0, int p1, BOOL p2, BOOL p3, Any p4, int p5);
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
 "estimate": "VEHICLE::_GET_RESULT_OF_VEHICLE_QUERY_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "async: cancellation token + CVehicle + index + two bools start a task (14582fbd0) from a manager entry 0x83E22DA82B9AC644; scripts await it and read a float result f_8; exact result guessed"
}
```
