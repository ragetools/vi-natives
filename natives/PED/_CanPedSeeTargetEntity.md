---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CAN_PED_SEE_TARGET_ENTITY

```c
// 0x421D6E6469061F64
BOOL _CAN_PED_SEE_TARGET_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC7420",
 "calls": 132,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, entity) -> FUN_145225f50: vector between the two positions tested against the ped's perception component (FUN_144f20050 +0xF4/+0xF8/+0xFC, default range 9999.0), with a special case when the target is a ped; called beside CAN_PED_SEE_PED_CACHED (previous handler) and _CAN_PED_HEAR_TARGET_PED; sorts after CAN_PED_SEE_PED_CACHED"
}
```
