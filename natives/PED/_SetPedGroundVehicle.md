---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_GROUND_VEHICLE

```c
// 0x1CE39AED1B36A1F5
void _SET_PED_GROUND_VEHICLE(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8FC0",
 "calls": 20,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,vehicle): FUN_144be1080 resolves the CVehicle (FUN_140d35050), converts the ped position into the vehicle's frame (FUN_1400e2180) and sets the vehicle as the ped's ground physical (FUN_1412364d0), then clears +0x226 bit2 / sets +0x234 bit 0x20 for boats or flagged models; called after teleporting a ped onto a vehicle; GR.. sorts after SET_PED_GRAVITY"
}
```
