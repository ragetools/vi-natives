---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## GET_CONVERTIBLE_ROOF_STATE

```c
// 0xB0FD0B996326BA85
unsigned int GET_CONVERTIBLE_ROOF_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82590",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int via 144ebf770(id,1) (animation state, 0x240 test, 2 fallback); every call site gates it with DOES_VEHICLE_HAVE_ROOF and compares 0/5/6; untaken GTA V name, sorts after GET_COLLISION_*/GET_CONTROL_* and before _GET_CURRENT_AMMO_TYPE_FROM_GUID"
}
```
