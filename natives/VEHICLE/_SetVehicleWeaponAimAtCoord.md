---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_WEAPON_AIM_AT_COORD

```c
// 0xA7EA74E43F9AD851
void _SET_VEHICLE_WEAPON_AIM_AT_COORD(Entity p0, int p1, unsigned int p2, Vector3 p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x04A94E00",
 "calls": 24,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "(vehicle, seat -1, weapon hash 0x9F8BDBF9, Vector3, bool, bool, bool) -> FUN_144a9b810: vehicle weapon component 0x30031 (added if missing), finds the weapons of that hash for seat+1 and gives each the coord as target (FUN_1412e6d20, vfunc +0x100); a bool picks a fire path FUN_1443c0670; called after TASK_VEHICLE_AIM_AT_PED with GET_ENTITY_COORDS of the target; bracket UNDRIVEABLE.._SET_VEHICLE_WE"
}
```
