---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _CAN_PED_EQUIP_WEAPON_GUID

```c
// 0x080ED752EDC9FB6E
BOOL _CAN_PED_EQUIP_WEAPON_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A7F670",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, weaponGuid) -> bool: inventory item by guid (1450ab0d0, 140c59a70) -> 141f89460 (tag checks 0x17/0x61, 140a48530 equip test); scripts fall back to SET_CURRENT_PED_WEAPON(GET_BEST_PED_WEAPON) when it is false and test it beside _IS_WEAPON_A_LONGARM; bracket CAN_..CAN_USE_WEAPON_ON_PARACHUTE"
}
```
