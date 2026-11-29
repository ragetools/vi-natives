---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _HAS_ROUTE_IN_GPS_SLOT

```c
// 0xA62271C0366ECBA9
BOOL _HAS_ROUTE_IN_GPS_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0D490",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(slot) -> bool: GPS manager 140936f40 (DAT_147bc7e88) -> 140936f20(mgr+0x30, slot) route, returns point count > 0; callers test slot 1 then call _STOP_ROUTE_IN_GPS_SLOT(1) or read 0x8831(slot) as a float length; noun from _STOP_ROUTE_IN_GPS_SLOT; sorts after _HAS_ENTITY_TAG, before IS_ENTITY_A_MISSION_ENTITY"
}
```
