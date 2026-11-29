---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _FIND_CLOSEST_POINT_ON_ROAD

```c
// 0x3C43E9F6C5800962
BOOL _FIND_CLOSEST_POINT_ON_ROAD(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445D6D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(&search struct) -> bool: 144486e30 copies coords +0/radius +0x10/flag sets +0x14,+0x18 (same struct as _FIND_CLOSEST_VEHICLE_NODE), searches nodes (1411d4d00), takes the link from path region [0x14a9e88c0]+0xc30 (0x2c stride) and writes node id +0x20, the clamped closest point on the link segment +0x30, link data +0x40/+0x50; sorts just before _FIND_CLOSEST_VEHICLE_NODE"
}
```
