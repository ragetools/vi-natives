---
ns: VEHICLE
aliases: ["GET_VEHICLE_DOORS_LOCKED_FOR_PLAYER"]
confidence: rage.tools exe-behaviour
---
## _GET_VEHICLE_DOORS_LOCKED_FOR_PED

```c
// 0xBE533EC3A71E2B6E
BOOL _GET_VEHICLE_DOORS_LOCKED_FOR_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A864E0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(vehicle, ped) -> bool: component 144eb3780 list count +0xf54 / array +0xf58 searched for the CPed by 140c1e6a0; _SET_VEHICLE_DOORS_LOCKED_FOR_PED (0x88EA, 145b35630) edits the same +0xf50 list; sorts DOOR_LOCK_STATUS < DOORS_LOCKED < ENGINE_HEALTH",
 "scripthook_vi_guess": "GET_VEHICLE_DOORS_LOCKED_FOR_PLAYER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
