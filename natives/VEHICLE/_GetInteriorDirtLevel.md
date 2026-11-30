---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_INTERIOR_DIRT_LEVEL

```c
// 0x5F025CB9FDEB6D7D
float _GET_INTERIOR_DIRT_LEVEL(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83710",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> dirt component slot 0x16 (144ec8c40) float +0xAC, 0 when none; GET_VEHICLE_DIRT_LEVEL reads +0xA4 of the same component and the setter 0x5575CDEB38C8B5A0 writes layer index 2 (= +0xAC) through 140967b90; the script lowers both below 0.4; getter bracket GET_I.. (before GET_IS_BOAT_CAPSIZED) and setter bracket SET_HELI_RESIST_TO_EXPLOSION..SET_MISSION_TRAIN both fit INTERIOR"
}
```
