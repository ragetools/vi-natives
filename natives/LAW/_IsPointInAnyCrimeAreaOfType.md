---
ns: LAW
aliases: ["_IS_POINT_IN_ANY_ZONE_OF_TYPE"]
confidence: rage.tools estimate low
---
## _IS_POINT_IN_ANY_CRIME_AREA_OF_TYPE

```c
// 0xB1753F84B3925BEB
BOOL _IS_POINT_IN_ANY_CRIME_AREA_OF_TYPE(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1B160",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_POINT_IN_ANY_CRIME_AREA_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "140b1ff20(pos, type) -> 145475f90(type, &pos, 0x1ffff) over the manager at 0x1499ab288, the position twin of 0xDF23's entity test; scripts pass ground-snapped script area positions and test it beside IS_LAW_INCIDENT_ACTIVE."
}
```
