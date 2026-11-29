---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _GET_POINT_OF_ROUTE_IN_GPS_SLOT

```c
// 0xD60E129B40A3CD50
BOOL _GET_POINT_OF_ROUTE_IN_GPS_SLOT(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0C090",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(gps slot, &index, &vec) -> bool: GPS manager 140936f40 slot record, 142a778f0 bounds the index by the point count (record +0), 142a77910 copies the 16-byte point +0x90+16*i; scripts read points 0 and 1 of slots 1/2 to orient entities (_SET_ENTITY_ROTATION_PARALLEL_TO_LINE); vocabulary of _GET_ROUTE_LENGTH_IN_GPS_SLOT"
}
```
