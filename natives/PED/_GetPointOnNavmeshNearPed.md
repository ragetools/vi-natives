---
ns: PED
confidence: rage.tools estimate low
---
## _GET_POINT_ON_NAVMESH_NEAR_PED

```c
// 0xEC17EE9CC45CD0F3
BOOL _GET_POINT_ON_NAVMESH_NEAR_PED(Entity p0, Any* p1, BOOL p2);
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
 "estimate": "PED::_GET_POINT_ON_NAVMESH_NEAR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, Vector3* out, bool) -> component FUN_144f3e9a0 +0x650 query FUN_14308a050 from the ped position (+0x70), writes a vector when FUN_145311e80 says valid; noun is a guess; must sort before 0xEF631C3EEEA7FB66"
}
```
