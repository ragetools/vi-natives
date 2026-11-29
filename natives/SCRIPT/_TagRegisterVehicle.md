---
ns: SCRIPT
aliases: ["VI_SET_SCRIPT_VEHICLE_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_REGISTER_VEHICLE

```c
// 0x926D3FF8C25A2A61
BOOL _TAG_REGISTER_VEHICLE(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468160",
 "calls": 180,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(nameHash, Vehicle) -> bool via FUN_144470890; call sites pass a vehicle got from 0xEB4FCC8E8A932C82 under a new name, then SET_ENTITY_AS_MISSION_ENTITY",
 "scripthook_vi_guess": "VI_SET_SCRIPT_VEHICLE_BY_NAME",
 "scripthook_vi_confidence": "inferred-high"
}
```
