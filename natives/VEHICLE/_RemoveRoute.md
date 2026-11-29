---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REMOVE_ROUTE

```c
// 0x8FED2AE3D1F94C3E
void _REMOVE_ROUTE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D060",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_REMOVE_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (route hash) -> 142e0f7e0: drops the hash from the request lists 14a4bbfb4 and 14a4bbfc4 of the route system; scripts pass the route hash they gave 0xCB8C91AA3CBCB939(vehicle, hash, 19, ...) when cleaning up; between REMOVE_PICK_UP_ROPE and REMOVE_VEHICLE_ASSET"
}
```
