---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ARE_ALL_WINGS_OF_PLANE_INTACT

```c
// 0x203C27638DCA7EED
BOOL _ARE_ALL_WINGS_OF_PLANE_INTACT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7EB90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_ARE_ALL_WINGS_OF_PLANE_INTACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: plane only; 143827c70 all-intact test on part array +0x70/+0x78; called after ARE_ANY_VEHICLE_WHEELS_DESTROYED in the sweep; must sort after ARE_ALL_VEHICLE_WINDOWS_INTACT (itself a plane +0x30 test, so that name is doubtful) and before ARE_ANY_VEHICLE_SEATS_FREE"
}
```
