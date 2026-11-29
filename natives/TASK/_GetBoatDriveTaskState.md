---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_BOAT_DRIVE_TASK_STATE

```c
// 0xC6FC12853E50A12C
int _GET_BOAT_DRIVE_TASK_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BE5C0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_BOAT_DRIVE_TASK_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6330(vehicle): CVehicle, vehicle intelligence FUN_144fe39f0 +0x78, task 0x1e2 (the vehicle-only goto task wave3 saw in _TASK_VEHICLE_AUTOPILOT_TO_COORD), returns task+0x250 int, 0 when none; scripts call it on the vehicle a ped is using next to IS_THIS_MODEL_A_BOAT (bridgejumpers, story); sorts GET_BLIP_COORDS..GET_COLOR_FROM_NAME; the word BOAT rests on the call sites"
}
```
