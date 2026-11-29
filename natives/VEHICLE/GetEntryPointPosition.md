---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## GET_ENTRY_POINT_POSITION

```c
// 0xBB2C8FCDBC316DF1
Entity GET_ENTRY_POINT_POSITION(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF41B0",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 2,
 "estimate": "VEHICLE::GET_ENTRY_POINT_POSITION",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: 144c08610: (ped, transport via 1407ba630, seat >= -1): seat+1 -> entry point index (140566f90) -> entry point (1450e1790) -> position (1416a25d0) returned as a Vector3 (2 cells); the GTA V name (vehicle, door) with GTA VI's extra ped, sorts after GET_ENTITY_*"
}
```
