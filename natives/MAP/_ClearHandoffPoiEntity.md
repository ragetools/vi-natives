---
ns: MAP
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_POI_ENTITY

```c
// 0x96C24F740576EE02
BOOL _CLEAR_HANDOFF_POI_ENTITY(int p0, Entity p1, BOOL p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0445CD60",
 "calls": 7,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MAP::_CLEAR_HANDOFF_POI_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the entity; id 0 runs a generic pass, else finds the POI record (142b219d0) and for a ped-type entity calls 142b21d30(id, bool, ...); writes 0/1 to the out byte; callers check decorators first"
}
```
