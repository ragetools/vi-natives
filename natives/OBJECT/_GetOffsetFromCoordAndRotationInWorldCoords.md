---
ns: OBJECT
confidence: rage.tools exe-behaviour
---
## _GET_OFFSET_FROM_COORD_AND_ROTATION_IN_WORLD_COORDS

```c
// 0xFD99EB6F2171EFEA
Vector3 _GET_OFFSET_FROM_COORD_AND_ROTATION_IN_WORLD_COORDS(Vector3 p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04C13A30",
 "calls": 34,
 "arg_cells": 6,
 "return_cells": 2,
 "evidence": "(vec3 coord, vec3 rotation, vec3 offset) -> vec3: 144c1f1e0 takes sin/cos of each rotation component (range reduction by 2/pi) and adds the rotated offset to the coord; callers pass GET_ENTITY_COORDS + GET_ENTITY_ROTATION (or a bone position + _GET_HEADING_OF_ENTITY_BONE); sorts after GET_OFFSET_FROM_COORD_AND_HEADING_IN_WORLD_COORDS, before GET_PICKUP_OBJECT"
}
```
