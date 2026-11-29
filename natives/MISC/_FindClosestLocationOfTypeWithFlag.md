---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAG

```c
// 0xD55CEF67E43D72EB
int _FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAG(Vector3 p0, float p1, int p2, BOOL p3);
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
 "rva": "0x03CD0660",
 "calls": 16,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, radius, type hash, bool) -> location id: FUN_143ce38f0 -> FUN_142f6a2b0 with the bool and a fixed mode 1; calls like (GET_ENTITY_COORDS(PLAYER_PED_ID), inf, 0xA69609A4, 1); between the filtered and the plain search in handler order"
}
```
