---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_CAN_VEHICLE_ENGINE_START

```c
// 0x0CB72C05680C2188
BOOL _GET_CAN_VEHICLE_ENGINE_START(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82310",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_CAN_VEHICLE_ENGINE_START",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: tail-calls 143857740(vehicle); gamemodes test it beside GET_TRANSPORT_CONFIG_FLAG and SET_VEHICLE_ENGINE_ON; the model's estimate"
}
```
