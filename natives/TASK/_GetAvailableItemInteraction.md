---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_AVAILABLE_ITEM_INTERACTION

```c
// 0x3675FB4DB9B0380F
unsigned int _GET_AVAILABLE_ITEM_INTERACTION(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BE4F0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "TASK::_GET_AVAILABLE_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int, int) -> int; 1444f63c0 builds a query (handle -1, flags 1) with the two ints for the ped (14526e340) and returns an id; one call in shared; model word kept, sorts _GET_ACTIVE_WAYPOINT_COORDS < x < GET_BLIP_COORDS"
}
```
