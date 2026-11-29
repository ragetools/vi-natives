---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _IS_ROUTE_IN_GPS_SLOT_PENDING

```c
// 0x985F76BAEAD4B959
BOOL _IS_ROUTE_IN_GPS_SLOT_PENDING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0EE30",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(slot) -> bool: GPS manager 140936f40 (DAT_147bc7e88) -> 140936f20(mgr+0x30, slot) route record; 142a77f90 returns byte +0x2fa10 || byte +0x2fa14 of the slot; callers: if _HAS_ROUTE_IN_GPS_SLOT(1) done, else if this == 0 start a route (_START_SCRIPTED_GPS_ROUTE); 0x1C99 clears the +0x2fa10 request; family of _HAS_ROUTE_IN_GPS_SLOT, sorts IS_R < IS_SHOCKING"
}
```
