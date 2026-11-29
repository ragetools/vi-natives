---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _MODIFY_VOLUME_LOCK_LOCATION

```c
// 0x48F1C0CF13BC3D00
void _MODIFY_VOLUME_LOCK_LOCATION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8BEE0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(lock request id, vector) -> 14266c040(volume lock manager DAT_14a4bbff8, id, &vec, 0); fits the packet bracket MODIFY_VEHICLE_TOP_SPEED..SET_PED_DROPS_INVENTORY_WEAPON, but the handler before it, REMOVE_ALL_PED_WEAPONS (0xB6BD, model-verified-medium), then sorts out of place"
}
```
