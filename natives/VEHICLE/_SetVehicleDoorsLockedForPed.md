---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_DOORS_LOCKED_FOR_PED

```c
// 0x88EA2F09E464074E
void _SET_VEHICLE_DOORS_LOCKED_FOR_PED(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A92F30",
 "calls": 69,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(vehicle, ped, bool) -> vehicle component slot 0x77 (1400f7490), 145b35630 adds (up to 8, via 1458547d0) or removes the ped in list +0xf50/+0xf54; bracket SET_VEHICLE_DOORS_LOCKED_FOR_ALL_PLAYERS..SET_VEHICLE_DOORS_LOCKED_FOR_PLAYER leaves only ..._FOR_[ALL_Q..PL] and the GTA V names there take no ped"
}
```
