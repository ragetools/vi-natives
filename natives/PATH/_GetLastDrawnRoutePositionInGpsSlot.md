---
ns: PATH
confidence: rage.tools estimate low
---
## _GET_LAST_DRAWN_ROUTE_POSITION_IN_GPS_SLOT

```c
// 0x249A764B1F4692DB
void _GET_LAST_DRAWN_ROUTE_POSITION_IN_GPS_SLOT(int p0, Any* p1, Any* p2, Any* p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03C0B660",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PATH::_GET_LAST_DRAWN_ROUTE_POSITION_IN_GPS_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (gps slot, &float distance, &vec pos, &vec dir, bool) void: GPS manager 140936f40 slot record (140936f20); when it has points 142a77950 writes a position and direction along the route; callers pass slots 1/3 and distances like -30.0, then GET_HEADING_FROM_VECTOR_2D; wording forced between 0xE3ED and GET_LAST_ENTITY_TO_DAMAGE_ENTITY"
}
```
