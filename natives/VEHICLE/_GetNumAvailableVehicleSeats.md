---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_NUM_AVAILABLE_VEHICLE_SEATS

```c
// 0xD592797508A108A0
int _GET_NUM_AVAILABLE_VEHICLE_SEATS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84CF0",
 "calls": 107,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicle,bool) -> int: FUN_141b99ff0 -> FUN_141b9a050 loops seat indices, skips seats flagged unusable (+0x31&8, +0x1F&2), counts every usable seat when bool, only unoccupied ones (+0x40 occupant null) when false; sits before GET_NUM_CARS_FROM_TRAIN_CONFIG"
}
```
