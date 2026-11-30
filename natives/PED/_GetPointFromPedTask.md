---
ns: PED
aliases: ["_GET_POINT_ON_NAVMESH_NEAR_PED"]
confidence: rage.tools estimate low
---
## _GET_POINT_FROM_PED_TASK

```c
// 0xEC17EE9CC45CD0F3
BOOL _GET_POINT_FROM_PED_TASK(Ped p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCE2A0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_GET_POINT_FROM_PED_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "Runs a query of the ped's nav/task object (+0x650, slot 0x510+p2*0x80) from the ped position (+0x70), and when the result is valid writes a vector to the out pointer and returns true; scripts fall back to a default vector."
}
```
