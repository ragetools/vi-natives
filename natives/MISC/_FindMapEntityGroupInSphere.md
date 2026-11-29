---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_MAP_ENTITY_GROUP_IN_SPHERE

```c
// 0x521CC3260FDCB250
int _FIND_MAP_ENTITY_GROUP_IN_SPHERE(Vector3 p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FE9B0",
 "calls": 19,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_FIND_MAP_ENTITY_GROUP_IN_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec3, radius, bool) -> int: FUN_141de9010 spatial query over the global group table DAT_14a951d08 (count DAT_14a951d10) returning an index; the index goes to 0x8C2CE1A84EECE381 (FUN_1430f70c0: 1417e2bb0 on every member) and 0xC049EED3DA515380; inputs are GET_VOLUME_COORDS/_GET_SCRIPT_AREA_POSITION with 50.0; what the groups are is unknown; sorts in ENABLE_AMBIENT_ROAD_POPULATION.."
}
```
