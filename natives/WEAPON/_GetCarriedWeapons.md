---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_CARRIED_WEAPONS

```c
// 0xD809B4AB263B9F59
Any _GET_CARRIED_WEAPONS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82440",
 "calls": 49,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> script array: 144ab38e0 builds a per-thread array of the ped's carried weapon entries; scripts loop it reading [i][4] as weapon hash for _IS_WEAPON_TWO_HANDED/_ONE_HANDED after IS_PED_ARMED; bracket GET_BREAKABLE_VEHICLE_LOCK_OBJECT..GET_CLOSEST_VEHICLE (GET_CARRIED_ < GET_CARRIER_)"
}
```
