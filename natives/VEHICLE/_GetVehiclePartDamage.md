---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## _GET_VEHICLE_PART_DAMAGE

```c
// 0x3AF90116C7183177
float _GET_VEHICLE_PART_DAMAGE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02B78F20",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PART_DAMAGE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among DISABLE_VEHICLE_PART_BREAKING < ENABLE_VEHICLE_PART_BREAKING < GET_VEHICLE_PART_GROUP_DAMAGE < GET_VEHICLE_PART_PARAMETER < GET_VEHICLE_PART_DAMAGE < REPAIR_VEHICLE_PART < SET_VEHICLE_NEEDS_TO_BE_HOTWIRED < SET_VEHICLE_PART_DAMAGE < SET_VEHICLE_PART_GROUP_DAMAGE; (veh, part hash) -> float at part entry+0x10 (damage component list +0x14c, FUN_1414498f0); script"
}
```
