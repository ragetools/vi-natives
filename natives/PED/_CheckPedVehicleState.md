---
ns: PED
aliases: ["_CHECK_PED_RESPONDING_TO_EVENT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CHECK_PED_VEHICLE_STATE

```c
// 0x63864FBF4E83982E
BOOL _CHECK_PED_VEHICLE_STATE(Ped p0, int state);
```

## Parameters
* **p0**:
* **state**:

## Return value

## Research
```json
{
 "rva": "0x04BF2830",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Ped plus int constant (183) to bool, used in an event handler condition comparing the event ped to a PERSCHAR ped; shares callee with vehicle-entering/using ped getters. | third blind reading agrees: _CHECK_PED_VEHICLE_ACTION_STATE"
}
```
