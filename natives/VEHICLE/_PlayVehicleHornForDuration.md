---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _PLAY_VEHICLE_HORN_FOR_DURATION

```c
// 0x73018455AC002583
void _PLAY_VEHICLE_HORN_FOR_DURATION(Entity p0, int p1);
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
 "evidence": "(veh,int ms): 144aa58d0(veh,0,ms): stops the horn (14158b360) then sounds it for ms*0.001 s (1456c7140, -1 = 1e8 s); literals 1500/2500/1000 ms; START_VEHICLE_HORN would sort after the S natives, so this run wants a name below REFILL_"
}
```
