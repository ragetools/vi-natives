---
ns: VEHICLE
aliases: ["_GET_COMPONENT_INDEX_BY_NAME"]
confidence: rage.tools estimate low
---
## _GET_CURRENT_EQUIPMENT_ID_FOR_VEHICLE

```c
// 0x5F92584040AFFA8B
int _GET_CURRENT_EQUIPMENT_ID_FOR_VEHICLE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A82780",
 "calls": 176,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_CURRENT_EQUIPMENT_ID_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Walks the list +0x304/+0x308 of a vehicle component (shared with DOES_VEHICLE_HAVE_WEAPONS) for the entry whose name hash matches and returns entry+0x20, -1 without a vehicle. Scripts pass tracker, cargo, alarm and feed the result to a setter."
}
```
