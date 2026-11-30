---
ns: VEHICLE
aliases: ["_PLAY_VEHICLE_HORN_FOR_DURATION"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_VEHICLE_HORN_FOR_DURATION

```c
// 0x73018455AC002583
void _SET_VEHICLE_HORN_FOR_DURATION(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C540",
 "calls": 41,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144aa58d0(veh,0,ms): stops the horn then sounds it for ms*0.001 s (-1 = forever); literals 1500/2500/1000 ms; PLAY_ sorts outside SET_PED_DROPS_INVENTORY_WEAPON..SET_VEHICLE_LIVERY"
}
```
