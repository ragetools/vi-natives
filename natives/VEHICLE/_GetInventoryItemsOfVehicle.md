---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_INVENTORY_ITEMS_OF_VEHICLE

```c
// 0x1AAE56AB524CF015
void _GET_INVENTORY_ITEMS_OF_VEHICLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A83780",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_INVENTORY_ITEMS_OF_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CVehicle, &int[]) void: 145301d10 check, vehicle inventory component 0x1E (144e68150), resizes the script array to +0x304 and pushes each item key (+0x308 list ->+0x10->+0x10 via 140019da0); after _GET_INTERIOR_DIRT_LEVEL, before GET_IS_BOAT_CAPSIZED"
}
```
