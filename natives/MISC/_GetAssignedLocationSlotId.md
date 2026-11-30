---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ASSIGNED_LOCATION_SLOT_ID

```c
// 0x8292BC7DDD7DFB5C
int _GET_ASSIGNED_LOCATION_SLOT_ID(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD0AB0",
 "calls": 117,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ASSIGNED_LOCATION_SLOT_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "Reads a slot id from the location record (table 0x149e25070) slot array; sorted between _FORCE_GAMEPLAY_CAM_HEADING_LIMITS and GET_CAM_COORD; 117 calls."
}
```
