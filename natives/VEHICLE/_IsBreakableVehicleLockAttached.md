---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _IS_BREAKABLE_VEHICLE_LOCK_ATTACHED

```c
// 0x6740619AD7787698
BOOL _IS_BREAKABLE_VEHICLE_LOCK_ATTACHED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88B30",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: 142060ad0 is true when any slot i < 145082fa0(count) has 1401c0190(veh, i), the accessor GET_BREAKABLE_VEHICLE_LOCK_OBJECT (144ab3f20) uses; scripts then loop 0xED2A's count and GET_BREAKABLE_VEHICLE_LOCK_OBJECT; between IS_BOAT_* and _IS_CURRENT_PED_WEAPON_IN_GROUP"
}
```
